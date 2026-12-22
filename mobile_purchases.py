"""In-app purchase unlocks for the iOS app, verified with RevenueCat.

A paid unlock is a `report_unlocks` row, so report.is_unlocked() works for web and mobile alike.
IAP rows use stripe_session_id = "iap:<store transaction id>" (UNIQUE, so one purchase unlocks one bill).
Plus rows use "plus:<device>:<bill>".
"""

from __future__ import annotations

import json
import logging
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

from fastapi import HTTPException

import config
import report
from db import get_db

log = logging.getLogger(__name__)

TEST_TRANSACTION_PREFIX = "test_"
REPORT_PRODUCTS = (config.REVENUECAT_REPORT_PRODUCT_ID, config.REVENUECAT_REPORT_OFFER_PRODUCT_ID)
MAILED_PRODUCTS = (config.REVENUECAT_MAILED_PRODUCT_ID,)
TEST_MAILED_PREFIX = "test_mailed_"
ACTIVATING_EVENTS = {"INITIAL_PURCHASE", "RENEWAL", "PRODUCT_CHANGE", "UNCANCELLATION"}
REVENUECAT_TIMEOUT_SECONDS = 15
V2_MAX_PAGES = 10


def _fetch_subscriber(device_id: str) -> dict:
    """The device's purchases as {"entitlements": {key: {"expires_date"}}, "non_subscriptions": {product: [..]}}."""
    try:
        if config.REVENUECAT_API_VERSION == "2":
            return _fetch_subscriber_v2(device_id)
        return _get_json(f"{config.REVENUECAT_API_URL}/{device_id}")["subscriber"]
    except (urllib.error.URLError, ValueError, KeyError, TypeError) as exc:
        log.error("RevenueCat lookup failed: %s", type(exc).__name__)
        raise HTTPException(503, "Could not verify your purchase right now. Please try again.") from exc


def _get_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {config.REVENUECAT_SECRET_API_KEY}"})
    try:
        with urllib.request.urlopen(request, timeout=REVENUECAT_TIMEOUT_SECONDS) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as exc:
        # Name the endpoint: a 403 here means the key lacks read permission for that part of the API.
        exc.msg = f"{exc.msg} from {url.split('?')[0]}"
        raise


_v2_names: dict[tuple[str, str], str] = {}  # (kind, RevenueCat id) -> our identifier; these never change
_v2_project: list[str] = []


def _v2_project_url() -> str:
    project = config.REVENUECAT_PROJECT_ID or (_v2_project[0] if _v2_project else "")
    if not project:
        project = _get_json(f"{config.REVENUECAT_V2_URL}/projects")["items"][0]["id"]
        _v2_project.append(project)
    return f"{config.REVENUECAT_V2_URL}/projects/{project}"


def _v2_items(path: str) -> list[dict]:
    """Every item of a V2 list. A customer RevenueCat has never seen has bought nothing."""
    items: list[dict] = []
    url = _v2_project_url() + path
    for _ in range(V2_MAX_PAGES):
        try:
            page = _get_json(url)
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return items
            raise
        items += page.get("items") or []
        if not page.get("next_page"):
            break
        url = urllib.parse.urljoin(config.REVENUECAT_V2_URL, page["next_page"])
    return items


def _v2_name(kind: str, revenuecat_id: str, field: str) -> str:
    """V2 lists carry RevenueCat's own ids; look up the store product id or entitlement key once."""
    if (kind, revenuecat_id) not in _v2_names:
        _v2_names[(kind, revenuecat_id)] = _get_json(f"{_v2_project_url()}/{kind}/{revenuecat_id}")[field]
    return _v2_names[(kind, revenuecat_id)]


def _fetch_subscriber_v2(device_id: str) -> dict:
    customer = f"/customers/{urllib.parse.quote(device_id, safe='')}"
    entitlements = {}
    for item in _v2_items(f"{customer}/active_entitlements"):
        expires_ms = item.get("expires_at")
        expires = datetime.fromtimestamp(expires_ms / 1000, timezone.utc).isoformat() if expires_ms else None
        entitlements[_v2_name("entitlements", item["entitlement_id"], "lookup_key")] = {"expires_date": expires}
    purchases: dict[str, list[dict]] = {}
    for item in _v2_items(f"{customer}/purchases"):
        if item.get("status") != "owned":
            continue
        product = _v2_name("products", item["product_id"], "store_identifier")
        purchases.setdefault(product, []).append({"store_transaction_id": item.get("store_purchase_identifier"),
                                                    "is_sandbox": item.get("environment") == "sandbox"})
    return {"entitlements": entitlements, "non_subscriptions": purchases}


def _in_mock_mode() -> bool:
    return config.ALLOW_TEST_PURCHASES and config.ENV != "production" and not config.REVENUECAT_SECRET_API_KEY


def _transaction(device_id: str, transaction_id: str, products: tuple) -> tuple[str | None, bool]:
    """(which of these products the device bought in this transaction, whether it was a test purchase nobody paid for)."""
    if _in_mock_mode():
        if not transaction_id.startswith(TEST_TRANSACTION_PREFIX):
            return None, False
        wanted = MAILED_PRODUCTS[0] if transaction_id.startswith(TEST_MAILED_PREFIX) else REPORT_PRODUCTS[0]
        return (wanted if wanted in products else None), False
    purchases = _fetch_subscriber(device_id).get("non_subscriptions", {})
    for product_id in products:
        for purchase in purchases.get(product_id, []):
            if purchase.get("store_transaction_id") == transaction_id:
                return product_id, bool(purchase.get("is_sandbox"))
    return None, False


def _transaction_product(device_id: str, transaction_id: str, products: tuple) -> str | None:
    return _transaction(device_id, transaction_id, products)[0]


def _transaction_is_genuine(device_id: str, transaction_id: str, products: tuple = REPORT_PRODUCTS) -> bool:
    return _transaction_product(device_id, transaction_id, products) is not None


def _insert_unlock(bill_id: int, key: str) -> bool:
    """Insert a paid unlock. False when this key already exists."""
    with get_db() as db:
        cursor = db.execute(
            "INSERT OR IGNORE INTO report_unlocks (bill_id, stripe_session_id, amount_cents, status, paid_at) "
            "VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)",
            (bill_id, key, config.REPORT_PRICE_CENTS, report.PAID),
        )
        return cursor.rowcount == 1


def _used_by_an_appeal(key: str) -> int | None:
    with get_db() as db:
        row = db.execute("SELECT id FROM device_appeals WHERE unlock_key = ?", (key,)).fetchone()
    return row["id"] if row else None


def _is_spent(key: str) -> bool:
    with get_db() as db:
        return db.execute("SELECT 1 FROM spent_purchases WHERE purchase_key = ?", (key,)).fetchone() is not None


def unlock_with_purchase(device_id: str, bill_id: int, transaction_id: str) -> bool:
    """Unlock one bill with a verified consumable purchase. 409 if the purchase already unlocked something else.

    True when this purchase is the one that paid for the bill. False when the bill was already open and the purchase was
    left unspent, so a second payment for the same bill is still good for another one."""
    key = f"iap:{transaction_id}"
    existing = report.bill_for_session(key)
    if existing == bill_id:
        return True
    if existing is not None or _is_spent(key) or _used_by_an_appeal(key):
        raise HTTPException(409, "This purchase was already used for another bill")
    product, sandbox = _transaction(device_id, transaction_id, REPORT_PRODUCTS + MAILED_PRODUCTS)
    if not product:
        raise HTTPException(402, "We couldn't verify that purchase")
    if product in REPORT_PRODUCTS and report.is_paid(bill_id):
        log.warning("A purchase came in for bill %s, which is already unlocked. It was left unspent.", bill_id)
        return False
    # Together or not at all: a crash in between must not leave a purchase spent with nothing unlocked.
    with get_db() as db:
        if db.execute("INSERT OR IGNORE INTO spent_purchases (purchase_key) VALUES (?)", (key,)).rowcount == 1:
            if product in REPORT_PRODUCTS and db.execute("SELECT 1 FROM report_unlocks WHERE bill_id = ? AND status = ?", (bill_id, report.PAID)).fetchone():
                db.execute("DELETE FROM spent_purchases WHERE purchase_key = ?", (key,))  # another payment got here first
                return False
            db.execute("INSERT OR IGNORE INTO report_unlocks (bill_id, stripe_session_id, amount_cents, status, paid_at) "
                       "VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)", (bill_id, key, config.REPORT_PRICE_CENTS, report.PAID))
            if product in MAILED_PRODUCTS:
                db.execute("INSERT OR IGNORE INTO mail_credits (device_id, bill_id, purchase_key, sandbox) VALUES (?, ?, ?, ?)",
                           (device_id, bill_id, key, int(sandbox)))
            return True
    # The app sent the same purchase twice at once: the other request has just unlocked this bill with it.
    if report.bill_for_session(key) == bill_id:
        return True
    raise HTTPException(409, "This purchase was already used for another bill")


def mail_credit(device_id: str, bill_id: int) -> int | None:
    """The unused certified mailing this person bought with this bill's letter, if any, on this phone or another of theirs."""
    import device_appeals
    mine = device_appeals.same_person(device_id)
    with get_db() as db:
        row = db.execute(f"SELECT id FROM mail_credits WHERE device_id IN ({','.join('?' * len(mine))}) AND bill_id = ? AND order_id IS NULL AND refunded_at IS NULL "
                         "ORDER BY id LIMIT 1", (*mine, bill_id)).fetchone()
    return row["id"] if row else None


def _claim(key: str) -> bool:
    """Mark a purchase as spent. Only one request can, so two at once can't both unlock something with it."""
    with get_db() as db:
        return db.execute("INSERT OR IGNORE INTO spent_purchases (purchase_key) VALUES (?)", (key,)).rowcount == 1


def unlock_appeal(device_id: str, appeal_id: int, transaction_id: str | None) -> bool:
    """Unlock one appeal letter with Plus or with one verified report purchase. A purchase unlocks one bill or one appeal, never both.
    False when the appeal was already open and this purchase was left unspent, so it is still good for something else.
    `device_id` is the phone that paid: the owner's, or a family helper's. The route has already checked it may open the appeal."""
    import device_appeals
    case = device_appeals.get(device_id, appeal_id)
    if not case:
        raise HTTPException(404, "Appeal not found")
    if case["unlocked_at"]:
        if not transaction_id or case["unlock_key"] == f"iap:{transaction_id}" or _is_spent(f"iap:{transaction_id}"):
            return True
        return not _transaction_is_genuine(device_id, transaction_id)
    if not transaction_id:
        if not plus_is_active(device_id, force_refresh=True):
            raise HTTPException(402, "Unlock this appeal to see your letter")
        key = f"plus:{device_id}:appeal:{appeal_id}"
    else:
        key = f"iap:{transaction_id}"
        if _is_spent(key) or report.bill_for_session(key) is not None:
            raise HTTPException(409, "This purchase was already used")
        if not _transaction_is_genuine(device_id, transaction_id):
            raise HTTPException(402, "We couldn't verify that purchase")
    # Kept after the appeal is deleted, so the same purchase can't unlock another one. Claimed and unlocked together.
    with get_db() as db:
        if db.execute("INSERT OR IGNORE INTO spent_purchases (purchase_key) VALUES (?)", (key,)).rowcount == 1:
            if db.execute("UPDATE device_appeals SET unlock_key = ?, unlocked_at = CURRENT_TIMESTAMP WHERE id = ? AND unlocked_at IS NULL",
                          (key, appeal_id)).rowcount == 1:
                return True
            db.execute("DELETE FROM spent_purchases WHERE purchase_key = ?", (key,))  # another payment got here first
            return False
    if _used_by_an_appeal(key) == appeal_id:  # the same purchase sent twice at once
        return True
    raise HTTPException(409, "This purchase was already used")


def _set_plus(device_id: str, active: bool, expires_at: str | None) -> None:
    with get_db() as db:
        db.execute(
            "INSERT INTO mobile_entitlements (device_id, plus_active, plus_expires_at, updated_at) "
            "VALUES (?, ?, ?, CURRENT_TIMESTAMP) "
            "ON CONFLICT(device_id) DO UPDATE SET plus_active = excluded.plus_active, "
            "plus_expires_at = excluded.plus_expires_at, updated_at = CURRENT_TIMESTAMP",
            (device_id, int(active), expires_at),
        )


def _refresh_plus_from_revenuecat(device_id: str) -> None:
    entitlement = _fetch_subscriber(device_id).get("entitlements", {}).get(config.REVENUECAT_PLUS_ENTITLEMENT)
    expires = entitlement.get("expires_date") if entitlement else None
    active = bool(entitlement) and (expires is None or expires > datetime.now(timezone.utc).isoformat())
    _set_plus(device_id, active, expires)


def grant_reward_plus(device_id: str, days: int) -> None:
    """Free Plus as a reward, kept apart from the paid status so a RevenueCat refresh can't erase it."""
    with get_db() as db:
        db.execute(
            "INSERT INTO mobile_entitlements (device_id, plus_active, reward_plus_until) "
            "VALUES (?, 0, datetime('now', ?)) ON CONFLICT(device_id) DO UPDATE SET "
            "reward_plus_until = MAX(COALESCE(reward_plus_until, ''), excluded.reward_plus_until)",
            (device_id, f"+{days} days"))


def reward_plus_until(device_id: str) -> str | None:
    """When free Plus ends, or None when there is none running."""
    with get_db() as db:
        row = db.execute("SELECT reward_plus_until FROM mobile_entitlements WHERE device_id = ? AND reward_plus_until > datetime('now')",
                         (device_id,)).fetchone()
    return row["reward_plus_until"] if row else None


def plus_is_active(device_id: str, force_refresh: bool = False) -> bool:
    """Cached Plus status; refreshed from RevenueCat when older than MOBILE_PLUS_CACHE_SECONDS or when forced."""
    if reward_plus_until(device_id):
        return True
    with get_db() as db:
        row = db.execute(
            "SELECT plus_active, strftime('%s', 'now') - strftime('%s', updated_at) AS age "
            "FROM mobile_entitlements WHERE device_id = ?",
            (device_id,),
        ).fetchone()
    if row and (row["plus_active"] or not force_refresh) and (row["age"] <= config.MOBILE_PLUS_CACHE_SECONDS or _in_mock_mode()):
        return bool(row["plus_active"])
    if _in_mock_mode():
        return False
    _refresh_plus_from_revenuecat(device_id)
    return plus_is_active(device_id)


def unlock_with_plus(device_id: str, bill_id: int, force_refresh: bool = False) -> bool:
    """Unlock with Plus. The row is permanent, so the bill stays unlocked if Plus later lapses."""
    if not plus_is_active(device_id, force_refresh):
        return False
    _insert_unlock(bill_id, f"plus:{device_id}:{bill_id}")
    return True


def ensure_unlocked(device_id: str, bill_id: int) -> None:
    """Raise 402 unless the bill is unlocked, granting a Plus unlock first when the device has Plus."""
    if report.is_unlocked(bill_id):
        return
    unlock_with_plus(device_id, bill_id)
    report.require_unlocked(bill_id)


def handle_webhook_event(event: dict) -> None:
    """Apply a RevenueCat webhook event to entitlements and refunds."""
    kind = event.get("type")
    device_id = event.get("app_user_id")
    if not device_id:
        return
    has_plus = config.REVENUECAT_PLUS_ENTITLEMENT in (event.get("entitlement_ids") or [])
    expires_ms = event.get("expiration_at_ms")
    expires = datetime.fromtimestamp(expires_ms / 1000, timezone.utc).isoformat() if expires_ms else None
    if kind in ACTIVATING_EVENTS and has_plus:
        _set_plus(device_id, True, expires)
    elif kind == "EXPIRATION" and has_plus:
        _set_plus(device_id, False, expires)
    elif kind == "CANCELLATION" and event.get("product_id") in REPORT_PRODUCTS + MAILED_PRODUCTS:
        _mark_refunded(event.get("transaction_id") or event.get("original_transaction_id"))
    else:
        log.info("Ignoring RevenueCat event %s", kind)


def _mark_refunded(transaction_id: str | None) -> None:
    if not transaction_id:
        return
    with get_db() as db:
        db.execute(
            "UPDATE report_unlocks SET status = 'refunded' WHERE stripe_session_id = ?", (f"iap:{transaction_id}",)
        )
        db.execute("UPDATE device_appeals SET unlocked_at = NULL WHERE unlock_key = ?", (f"iap:{transaction_id}",))
        # Every credit from the purchase goes, including one on a letter that may still be cancelled: cancelling must not
        # hand back a mailing that was refunded.
        db.execute("UPDATE mail_credits SET refunded_at = CURRENT_TIMESTAMP WHERE purchase_key = ?",
                   (f"iap:{transaction_id}",))
