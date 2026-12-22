"""Appeals on the website: the same cases as the app's Appeals tab, owned by a browser instead of a phone.

A browser gets a random key in a cookie. The case's owner is a keyed hash of it, so the database alone can't be used to
open a case, and the key never leaves the browser. Names and full IDs are never stored: they ride in an encrypted
cookie for a day so the letter form can be filled in, and the person can type them again after that.
"""

import base64
import hashlib
import hmac
import json
import logging
import re
import secrets
from datetime import date, timedelta
from html import escape

import appeal_outcomes
import config
import device_appeals
import email_service
import mail_orders
from db import get_db

log = logging.getLogger(__name__)

PLANS = {
    "letter": {"name": "Your appeal letter", "cents": lambda: config.WEB_APPEAL_LETTER_CENTS},
    "all_in": {"name": "Your appeal, done for you", "cents": lambda: config.WEB_APPEAL_ALL_IN_CENTS},
}
PAYMENT_PURPOSE = "web_appeal"
PRIVATE_KEYS = ("patient_name", "member_id", "group_number", "claim_number")


# ── Who owns a case ──

def new_browser_key() -> str:
    return secrets.token_urlsafe(32)


def owner_for(browser_key: str | None) -> str | None:
    """The owner id a case is stored under. None for a missing or malformed key."""
    if not browser_key or not 30 <= len(browser_key) <= 64:
        return None
    digest = hmac.new(config.SECRET_KEY.encode(), f"web-appeal:{browser_key}".encode(), hashlib.sha256).hexdigest()
    return "web_" + digest[:40]


def is_web_owner(device_id: str | None) -> bool:
    return bool(device_id) and device_id.startswith("web_")


# ── The name and IDs, for one day ──

def _fernet():
    from cryptography.fernet import Fernet
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(f"web-appeal-private:{config.SECRET_KEY}".encode()).digest()))


def seal_private(appeal_id: int, found: dict) -> str:
    details = {key: " ".join(str(found.get(key) or "").split())[:80] for key in PRIVATE_KEYS}
    return _fernet().encrypt(json.dumps({"appeal_id": appeal_id, **details}).encode()).decode()


def open_private(cookie: str | None, appeal_id: int) -> dict:
    if not cookie:
        return {}
    try:
        details = json.loads(_fernet().decrypt(cookie.encode(), ttl=86400))
    except Exception:  # expired, tampered with, or the secret key changed
        return {}
    return details if details.get("appeal_id") == appeal_id else {}


# ── Paying ──

def price(plan: str) -> int:
    return PLANS[plan]["cents"]()


def checkout(case: dict, plan: str, success_url: str, cancel_url: str, email: str = "") -> dict:
    import payment
    session = payment.create_payment_checkout(
        product_name=PLANS[plan]["name"], amount_cents=price(plan), email=email or None,
        metadata={"payment_purpose": PAYMENT_PURPOSE, "appeal_id": case["id"], "plan": plan},
        success_url=success_url, cancel_url=cancel_url)
    return session


def record_payment(session: dict) -> int | None:
    """A paid checkout unlocks its appeal with the plan bought. Safe to repeat: the webhook, Stripe's retries of it and the
    return page all call this, and only the first records anything. Returns the appeal id when this payment unlocked it.

    A second payment for an appeal that is already bought (two tabs, or the letter and then the done-for-you plan) is never
    kept for nothing: done-for-you over the letter becomes the plan and the letter payment is refunded; anything else is refunded."""
    metadata = session.get("metadata") or {}
    plan = metadata.get("plan")
    try:
        appeal_id = int(metadata.get("appeal_id") or 0)
    except ValueError:
        return None
    if session.get("payment_status") != "paid" or plan not in PLANS or not appeal_id:
        return None
    if int(session.get("amount_total") or 0) < price(plan) or session.get("currency", "usd") != "usd":
        log.error("Web appeal %s paid %s for %s, less than its price; not unlocked", appeal_id, session.get("amount_total"), plan)
        return None
    key = f"stripe:{session.get('id')}"
    email = ((session.get("customer_details") or {}).get("email") or session.get("customer_email") or "").strip()[:200]
    with get_db() as db:
        row = db.execute("SELECT id, device_id, unlocked_at, unlock_key, web_plan, web_session_id, sent_on FROM device_appeals "
                         "WHERE id = ?", (appeal_id,)).fetchone()
    if not row or not is_web_owner(row["device_id"]):
        return None
    if row["unlock_key"] == key:
        return None  # this payment was already recorded
    upgrade = bool(row["unlocked_at"]) and row["web_plan"] == "letter" and plan == "all_in" and not row["sent_on"]
    if row["unlocked_at"] and not upgrade:
        _refund_extra(appeal_id, session.get("id"), "already bought")
        return None
    with get_db() as db:
        # Only one caller wins: the row must still be as it was read.
        changed = db.execute(
            "UPDATE device_appeals SET unlock_key = ?, unlocked_at = COALESCE(unlocked_at, CURRENT_TIMESTAMP), web_plan = ?, "
            "web_session_id = ?, web_payment_intent = ?, web_email = COALESCE(web_email, ?), "
            "web_email_token = COALESCE(web_email_token, ?), updated_at = CURRENT_TIMESTAMP WHERE id = ? AND unlock_key IS ?",
            (key, plan, session.get("id"), session.get("payment_intent"), email or None, secrets.token_urlsafe(16), appeal_id,
             row["unlock_key"])).rowcount
    if not changed:
        return None
    device_appeals.add_event(appeal_id, "unlocked", plan=plan, channel="web")
    if upgrade:
        _refund_extra(appeal_id, row["web_session_id"], "upgraded to done for you")
    email_link(appeal_id)
    return appeal_id


def _refund_extra(appeal_id: int, session_id: str | None, why: str) -> None:
    import payment
    log.warning("Web appeal %s: refunding a payment (%s)", appeal_id, why)
    try:
        payment.issue_refund_for_checkout_session(session_id)
    except (RuntimeError, OSError) as exc:
        log.error("Web appeal %s: refund failed (%s); refund session %s by hand", appeal_id, type(exc).__name__, session_id)


def revoke_refunded(charge: dict) -> None:
    """A full refund or chargeback on a web appeal locks it again."""
    intent = charge.get("payment_intent")
    if intent and charge.get("refunded"):
        with get_db() as db:
            db.execute("UPDATE device_appeals SET unlocked_at = NULL, web_plan = NULL WHERE web_payment_intent = ?", (intent,))


def includes_sending(case: dict) -> bool:
    return case.get("web_plan") == "all_in"


def prepaid_order(case: dict) -> dict | None:
    """The mailing or fax the all-in plan paid for, once it has been used."""
    with get_db() as db:
        row = db.execute("SELECT * FROM mail_orders WHERE appeal_id = ? AND prepaid = 1 ORDER BY id DESC LIMIT 1", (case["id"],)).fetchone()
    return dict(row) if row else None


def send_included(case: dict, text: str, sender: dict, recipient: dict, attachments: list[int], pages: int, channel: str) -> int:
    """Mail or fax the letter with the all-in plan's payment. One use; a failure refunds that part of the payment."""
    if not includes_sending(case):
        raise PermissionError("not included")
    existing = prepaid_order(case)
    if existing and existing["status"] not in ("refunded", "expired", "failed"):
        raise FileExistsError("already sent")
    with get_db() as db:
        refunds = db.execute("SELECT COUNT(*) FROM mail_orders WHERE appeal_id = ? AND prepaid = 1 AND status IN ('refund_pending', 'refunded')",
                             (case["id"],)).fetchone()[0]
    if refunds >= config.WEB_INCLUDED_SENDS_MAX_REFUNDS:  # each failure gives money back, so the free retries have to end
        raise FileExistsError("refunded")
    value = config.FAX_PRICE_CENTS if channel == "fax" else (
        config.APPEAL_MAIL_LARGE_PRICE_CENTS if pages >= config.APPEAL_MAIL_LARGE_FROM_PAGES else config.MAIL_LETTER_PRICE_CENTS)
    return mail_orders.create_prepaid(case["device_id"], case["id"], text, sender, recipient, case.get("amount_denied"),
                                      attachments=attachments, pages=pages, amount_cents=value, channel=channel,
                                      session_id=case["web_session_id"], payment_intent=case.get("web_payment_intent"))


# ── A link back from any device ──
# The browser key is what opens a case, and it lives only in the cookie. A person who pays and later loses the cookie
# (a new phone, cleared cookies, an app's in-app browser) gets it back from a link in their email: the key, encrypted,
# that sets the cookie again. The link stops working after WEB_APPEAL_LINK_DAYS.

def _link_fernet():
    from cryptography.fernet import Fernet
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(f"web-appeal-link:{config.SECRET_KEY}".encode()).digest()))


def link_token(appeal_id: int, browser_key: str) -> str:
    return _link_fernet().encrypt(json.dumps({"appeal_id": appeal_id, "key": browser_key}).encode()).decode()


def open_link(token: str) -> tuple[int, str] | None:
    """(appeal_id, browser key) for a link that is ours, not expired, and still names the owner of a case."""
    try:
        details = json.loads(_link_fernet().decrypt(token.encode(), ttl=config.WEB_APPEAL_LINK_DAYS * 86400))
        appeal_id, key = int(details["appeal_id"]), str(details["key"])
    except Exception:  # expired, tampered with, or the secret key changed
        return None
    owner = owner_for(key)
    return (appeal_id, key) if owner and device_appeals.get(owner, appeal_id) else None


def remember_link(appeal_id: int, browser_key: str) -> None:
    """At checkout, the browser's key (encrypted) is kept until the payment's email goes out with it."""
    with get_db() as db:
        db.execute("UPDATE device_appeals SET web_link = ? WHERE id = ?", (link_token(appeal_id, browser_key), appeal_id))


def email_link(appeal_id: int, token: str | None = None) -> bool:
    """The email after buying: the link back to this appeal from any device. The kept key is forgotten once sent."""
    with get_db() as db:
        row = db.execute("SELECT web_email, web_email_token, web_link FROM device_appeals WHERE id = ?", (appeal_id,)).fetchone()
    token = token or (row["web_link"] if row else None)
    if not row or not row["web_email"] or not token:
        return False
    link = f"{config.APP_URL.rstrip('/')}/appeals/open/{token}"
    stop = f"{config.APP_URL.rstrip('/')}/appeals/unsubscribe/{row['web_email_token']}"
    lines = ["Thanks for buying your appeal from BillKarma.",
             "Use this link to open your appeal on any phone or computer, for example if you change browsers or clear "
             f"your cookies. It works for {config.WEB_APPEAL_LINK_DAYS} days. Anyone with the link can open your appeal, "
             "so keep this email to yourself."]
    html = ("".join(f"<p>{escape(line)}</p>" for line in lines)
            + f"<p><a href=\"{link}\" style=\"background:#111;color:#fff;padding:12px 18px;border-radius:8px;"
              f"text-decoration:none\">Open my appeal</a></p>"
            + f"<p style=\"color:#666;font-size:12px\">Questions? Write to support@billkarma.app. "
              f"<a href=\"{stop}\">Stop reminder emails</a>.</p>")
    text = "\n\n".join(lines) + f"\n\nOpen my appeal: {link}\n\nStop reminder emails: {stop}"
    try:
        sent = email_service.send_email(row["web_email"], "Your BillKarma appeal", html, text)
    except Exception as exc:  # the payment went through; a failed email must never undo or hide that
        log.error("Could not email the link for web appeal %s: %s", appeal_id, type(exc).__name__)
        return False
    if sent:
        with get_db() as db:
            db.execute("UPDATE device_appeals SET web_link = NULL WHERE id = ?", (appeal_id,))
    return bool(sent)


# ── Email: the deadline, and one reminder for someone who looked but didn't buy ──

EMAIL = re.compile(r"[^@\s<>\"'(),;:\[\]\\]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+")


def save_email(appeal_id: int, email: str) -> bool:
    email = email.strip()[:200]
    if not EMAIL.fullmatch(email):
        return False
    with get_db() as db:
        db.execute("UPDATE device_appeals SET web_email = ?, web_email_token = COALESCE(web_email_token, ?) WHERE id = ?",
                   (email, secrets.token_urlsafe(16), appeal_id))
    return True


def unsubscribe(token: str) -> bool:
    if not token or len(token) > 64:
        return False
    with get_db() as db:
        changed = db.execute("UPDATE device_appeals SET web_email = NULL WHERE web_email_token = ? AND web_email IS NOT NULL", (token,)).rowcount
    return bool(changed)


def _sent(case: dict) -> list[str]:
    return json.loads(case.get("web_emails_sent") or "[]")


def _mark_sent(appeal_id: int, sent: list[str]) -> None:
    with get_db() as db:
        db.execute("UPDATE device_appeals SET web_emails_sent = ? WHERE id = ?", (json.dumps(sent), appeal_id))


def _email(case: dict, subject: str, lines: list[str], button: str) -> bool:
    base = config.APP_URL.rstrip("/")
    link = f"{base}/appeals/case/{case['id']}"
    stop = f"{base}/appeals/unsubscribe/{case['web_email_token']}"
    body = "".join(f"<p>{escape(line)}</p>" for line in lines)
    html = (f"{body}<p><a href=\"{link}\" style=\"background:#111;color:#fff;padding:12px 18px;border-radius:8px;"
            f"text-decoration:none\">{escape(button)}</a></p>"
            f"<p style=\"color:#666;font-size:12px\">You asked BillKarma to remind you about this appeal. "
            f"<a href=\"{stop}\">Stop these emails</a>. The link opens your appeal only in the browser you used.</p>")
    text = "\n\n".join(lines) + f"\n\n{button}: {link}\n\nStop these emails: {stop}"
    try:
        return email_service.send_email(case["web_email"], subject, html, text)
    except RuntimeError:
        return False


def due_emails(today: date | None = None) -> list[tuple[dict, str]]:
    """(case, kind) pairs to send today. Emails name no insurer, care or amount: inboxes are shared and previewed."""
    today = today or date.today()
    with get_db() as db:
        rows = [dict(row) for row in db.execute(
            "SELECT * FROM device_appeals WHERE device_id LIKE 'web\\_%' ESCAPE '\\' AND web_email IS NOT NULL")]
    due = []
    for case in rows:
        sent = _sent(case)
        if case.get("sent_on") or case.get("decision"):
            if kind := _answer_reminder(case, sent, today):
                due.append((case, kind))
            continue
        by, _ = device_appeals.deadline(case)
        if by:
            left = (by - today).days
            for days in sorted(config.WEB_APPEAL_REMIND_DAYS_BEFORE):
                kind = f"deadline_{days}"
                if 0 <= left <= days and kind not in sent and not any(k.startswith("deadline_") and int(k.split("_")[1]) < days for k in sent):
                    due.append((case, kind))
                    break
        created = date.fromisoformat(str(case["created_at"])[:10])
        if not case.get("unlocked_at") and "nudge" not in sent and (today - created).days >= config.WEB_APPEAL_NUDGE_AFTER_DAYS \
                and not any(other["id"] == case["id"] for other, _ in due):
            due.append((case, "nudge"))
    return due


ANSWER_EMAILS = {
    "info": ("Your insurer is waiting for something", "Your insurer asked for more information for your appeal, and the date to send it is close."),
    "next": ("Your next appeal step is due soon", "The date for the next step in your appeal is close."),
}


def _answer_reminder(case: dict, sent: list[str], today: date) -> str | None:
    """After the insurer answered: before the date to send what they asked for, or to contest what they refused. The date is
    part of the key, so a corrected date is reminded about again and an answered one never is."""
    stage = appeal_outcomes.stage(case)
    if stage == "info_needed":
        what, by = "info", appeal_outcomes._date(case.get("info_due"))
    elif stage in ("partial", "denied_again"):
        what, by = "next", appeal_outcomes.next_deadline(case)[0]
    else:
        return None
    left = (by - today).days if by else -1
    days = next((days for days in sorted(config.WEB_APPEAL_REMIND_DAYS_BEFORE) if 0 <= left <= days), None)
    if days is None or any(key.startswith(f"{what}:{by.isoformat()}:") and int(key.rsplit(":", 1)[1]) <= days for key in sent):
        return None
    return f"{what}:{by.isoformat()}:{days}"


def send_due_emails(today: date | None = None) -> int:
    count = 0
    for case, kind in due_emails(today):
        if kind == "nudge":
            ok = _email(case, "Your appeal is ready to finish",
                        ["You checked an insurance denial with BillKarma. Your deadline and the reason they gave are saved.",
                         "Most denials are never appealed. Finishing yours takes about ten minutes."], "Finish my appeal")
        elif ":" in kind:
            what, by, _ = kind.split(":")
            subject, line = ANSWER_EMAILS[what]
            day = date.fromisoformat(by)
            ok = _email(case, subject, [line, f"The date is {day:%B} {day.day}, {day.year}. If your letter gives another date, follow your letter."],
                        "Open my appeal")
        else:
            left = (device_appeals.deadline(case)[0] - (today or date.today())).days
            when = "today" if left == 0 else "tomorrow" if left == 1 else f"in {left} days"
            ok = _email(case, "Today is the last day to appeal" if left == 0 else f"{left} {'day' if left == 1 else 'days'} left to appeal",
                        [f"Your insurance appeal deadline is {when}.",
                         "Send your appeal before then. If you can't finish it, send what you have and say more is coming."], "Open my appeal")
        if ok:
            _mark_sent(case["id"], _sent(case) + [kind])
            count += 1
    return count


def funnel(days: int = 30) -> dict:
    """Counts for the ops page: web appeals started, emails given, bought, by plan."""
    since = (date.today() - timedelta(days=days)).isoformat()
    with get_db() as db:
        row = db.execute(
            "SELECT COUNT(*) AS started, SUM(web_email IS NOT NULL) AS emails, SUM(unlocked_at IS NOT NULL) AS bought, "
            "SUM(web_plan = 'letter') AS letter, SUM(web_plan = 'all_in') AS all_in FROM device_appeals "
            "WHERE device_id LIKE 'web\\_%' ESCAPE '\\' AND created_at >= ?", (since,)).fetchone()
    return {key: row[key] or 0 for key in row.keys()}
