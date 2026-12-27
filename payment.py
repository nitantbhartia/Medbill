"""Stripe payment integration for flat-fee dispute service."""

from __future__ import annotations

import hashlib
import hmac
import json
import logging
import time
import urllib.error
import urllib.parse
import urllib.request

import config
from db import get_db

log = logging.getLogger(__name__)

STRIPE_API = "https://api.stripe.com/v1"


def takes_real_money() -> bool:
    """False with no key or a test key: checkout then looks normal but every real card is refused."""
    return config.STRIPE_SECRET_KEY.startswith(("sk_live_", "rk_live_"))


class CheckoutFailed(RuntimeError):
    """Stripe did not open a checkout page."""


def _stripe_post(path: str, params: dict) -> dict:
    """POST to Stripe REST API with form-encoded params."""
    if not config.STRIPE_SECRET_KEY:
        raise RuntimeError("STRIPE_SECRET_KEY not configured")
    body = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(
        f"{STRIPE_API}/{path}",
        data=body,
        headers={
            "Authorization": f"Bearer {config.STRIPE_SECRET_KEY}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body_text = e.read().decode(errors="replace")
        log.error("Stripe error %s: %s", e.code, body_text)
        raise RuntimeError(f"Stripe error {e.code}: {body_text}") from e


def _stripe_get(path: str) -> dict:
    req = urllib.request.Request(
        f"{STRIPE_API}/{path}",
        headers={"Authorization": f"Bearer {config.STRIPE_SECRET_KEY}"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body_text = e.read().decode(errors="replace")
        log.error("Stripe GET error %s: %s", e.code, body_text)
        raise RuntimeError(f"Stripe error {e.code}: {body_text}") from e


def fee_cents_for_bill(bill: dict) -> int:
    """The dispute fee for a bill: priced on what the patient owes, else the total charged."""
    return calculate_fee(float(bill.get("total_patient_owes") or bill.get("total_charged") or 0))


def calculate_fee(bill_total: float) -> int:
    """Return the dispute fee in cents based on bill total.

    Under $1k: $29 | $1k-$5k: $49 | $5k-$20k: $99 | Over $20k: $149
    """
    for threshold, fee_cents in config.DISPUTE_FEE_TIERS:
        if bill_total < threshold:
            return fee_cents
    return config.DISPUTE_FEE_TIERS[-1][1]


def create_checkout_session(bill_id: int, email: str, amount_cents: int) -> dict:
    """Create a Stripe Checkout session for dispute payment.

    Returns the session object with id and url.
    """
    success_url = config.STRIPE_SUCCESS_URL.replace("{CHECKOUT_SESSION_ID}", "{CHECKOUT_SESSION_ID}")
    cancel_url = config.STRIPE_CANCEL_URL.replace("{bill_id}", str(bill_id))

    params = {
        "mode": "payment",
        "customer_email": email,
        "line_items[0][price_data][currency]": "usd",
        "line_items[0][price_data][unit_amount]": str(amount_cents),
        "line_items[0][price_data][product_data][name]": "BillKarma Dispute Service",
        "line_items[0][price_data][product_data][description]": (
            "AI-powered medical bill dispute. No savings = full refund."
        ),
        "line_items[0][quantity]": "1",
        "metadata[bill_id]": str(bill_id),
        "success_url": success_url,
        "cancel_url": cancel_url,
        "payment_intent_data[metadata][bill_id]": str(bill_id),
    }

    session = _stripe_post("checkout/sessions", params)

    with get_db() as db:
        db.execute(
            """
            INSERT INTO dispute_payments (bill_id, stripe_session_id, amount_cents, status, patient_email)
            VALUES (?, ?, ?, 'pending', ?)
            """,
            (bill_id, session["id"], amount_cents, email),
        )

    return session


def create_payment_checkout(
    product_name: str, amount_cents: int, email: str, metadata: dict, success_url: str, cancel_url: str,
    cards_only: bool = False,
) -> dict:
    """Create a one-time Stripe Checkout session. Returns the session (id, url)."""
    params = {
        "mode": "payment",
        "customer_email": email,
        "line_items[0][price_data][currency]": "usd",
        "line_items[0][price_data][unit_amount]": str(amount_cents),
        "line_items[0][price_data][product_data][name]": product_name,
        "line_items[0][quantity]": "1",
        "success_url": success_url,
        "cancel_url": cancel_url,
    }
    if cards_only:
        params["payment_method_types[0]"] = "card"
        params["wallet_options[link][display]"] = "never"
    for key, value in metadata.items():
        params[f"metadata[{key}]"] = str(value)
    return _stripe_post("checkout/sessions", params)


def create_report_checkout(bill_id: int, email: str, lang: str = "") -> dict:
    """Stripe Checkout session for the one-time Bill Check Report. Returns the session (id, url).
    lang only changes the addresses Stripe sends the buyer back to."""
    app_url = config.APP_URL.rstrip("/")
    return create_payment_checkout(
        product_name="BillKarma Bill Check Report",
        amount_cents=config.REPORT_PRICE_CENTS,
        email=email,
        metadata={"payment_purpose": config.REPORT_PAYMENT_PURPOSE, "bill_id": bill_id},
        success_url=f"{app_url}/report/success?session_id={{CHECKOUT_SESSION_ID}}{'&lang=es' if lang == 'es' else ''}",
        cancel_url=f"{app_url}/results/{bill_id}{'?lang=es' if lang == 'es' else ''}#unlock",
        cards_only=True,  # a bank debit settles days later, and a report opens at once
    )


def create_mail_checkout(order_id: str, amount_cents: int | None = None, product: str = "Certified letter") -> dict:
    """Stripe Checkout for one mailed letter. Stripe learns our order id and the price, nothing about the bill.
    Cards only (this includes Apple Pay), so a finished checkout is always a finished payment."""
    back = f"{config.APP_URL.rstrip('/')}/mail/return"
    return _stripe_post("checkout/sessions", {
        "mode": "payment",
        "payment_method_types[0]": "card",
        "wallet_options[link][display]": "never",  # Link adds bank transfers and Klarna to a cards-only page
        "line_items[0][price_data][currency]": "usd",
        "line_items[0][price_data][unit_amount]": str(amount_cents or config.MAIL_LETTER_PRICE_CENTS),
        "line_items[0][price_data][product_data][name]": product,
        "line_items[0][quantity]": "1",
        "metadata[payment_purpose]": config.MAIL_PAYMENT_PURPOSE,
        "metadata[mail_order_id]": order_id,
        "success_url": f"{back}?result=paid",
        "cancel_url": f"{back}?result=canceled",
    })


def create_subscription_checkout(
    product_name: str, amount_cents: int, interval: str, email: str, metadata: dict, success_url: str, cancel_url: str
) -> dict:
    """Create a recurring Stripe Checkout session (interval 'month' or 'year'). Returns the session."""
    params = {
        "mode": "subscription",
        "customer_email": email,
        "line_items[0][price_data][currency]": "usd",
        "line_items[0][price_data][unit_amount]": str(amount_cents),
        "line_items[0][price_data][recurring][interval]": interval,
        "line_items[0][price_data][product_data][name]": product_name,
        "line_items[0][quantity]": "1",
        "success_url": success_url,
        "cancel_url": cancel_url,
    }
    for key, value in metadata.items():
        params[f"metadata[{key}]"] = str(value)
        params[f"subscription_data[metadata][{key}]"] = str(value)
    return _stripe_post("checkout/sessions", params)


def create_billing_portal_session(customer_id: str, return_url: str) -> dict:
    """Create a Stripe customer portal session so a subscriber can update or cancel. Returns it (url)."""
    return _stripe_post("billing_portal/sessions", {"customer": customer_id, "return_url": return_url})


def get_session(session_id: str) -> dict:
    """Retrieve a Stripe Checkout session."""
    return _stripe_get(f"checkout/sessions/{session_id}")


def expire_session(session_id: str) -> None:
    """Close a checkout nobody has paid, so it can't be paid later."""
    _stripe_post(f"checkout/sessions/{session_id}/expire", {})


def verify_webhook_signature(payload: bytes, sig_header: str, secret: str) -> bool:
    """Verify Stripe webhook signature using HMAC-SHA256.

    Returns True if valid. Does not raise — caller should check return value.
    """
    try:
        parts = {k: v for part in sig_header.split(",") for k, v in [part.split("=", 1)]}
        ts = int(parts["t"])
        sigs = [v for k, v in [p.split("=", 1) for p in sig_header.split(",")] if k == "v1"]
    except (KeyError, ValueError):
        return False

    # Reject timestamps more than 5 minutes old
    if abs(time.time() - ts) > 300:
        return False

    signed_payload = f"{ts}.".encode() + payload
    expected = hmac.new(secret.encode(), signed_payload, hashlib.sha256).hexdigest()
    return any(hmac.compare_digest(expected.encode(), sig.encode()) for sig in sigs)


def record_payment_success(session_id: str) -> int | None:
    """Mark a payment as paid and return bill_id. Returns None if already processed.
    Stripe still calls a refunded checkout "paid", so a refunded payment must stay refunded."""
    with get_db() as db:
        row = db.execute(
            "SELECT id, bill_id, status FROM dispute_payments WHERE stripe_session_id = ?",
            (session_id,),
        ).fetchone()
        if not row or row["status"] in ("paid", "refunded"):
            return None
        db.execute(
            "UPDATE dispute_payments SET status = 'paid' WHERE id = ?",
            (row["id"],),
        )
        return row["bill_id"]


def get_payment_for_bill(bill_id: int) -> dict | None:
    """Get the most recent payment record for a bill."""
    with get_db() as db:
        row = db.execute(
            "SELECT * FROM dispute_payments WHERE bill_id = ? ORDER BY created_at DESC LIMIT 1",
            (bill_id,),
        ).fetchone()
    return dict(row) if row else None


def issue_refund(payment_id: int) -> bool:
    """Issue a Stripe refund for a dispute payment.

    Returns True on success. Raises RuntimeError on Stripe failure.
    """
    with get_db() as db:
        row = db.execute(
            "SELECT stripe_payment_intent_id, amount_cents, status FROM dispute_payments WHERE id = ?",
            (payment_id,),
        ).fetchone()

    if not row:
        raise ValueError(f"Payment {payment_id} not found")
    if row["status"] == "refunded":
        return True  # Already refunded

    # Get payment intent ID if not stored — retrieve from session
    pi_id = row["stripe_payment_intent_id"]
    if not pi_id:
        with get_db() as db:
            sess_row = db.execute(
                "SELECT stripe_session_id FROM dispute_payments WHERE id = ?",
                (payment_id,),
            ).fetchone()
        if sess_row:
            session = get_session(sess_row["stripe_session_id"])
            pi_id = session.get("payment_intent")

    if not pi_id:
        raise RuntimeError("Cannot issue refund: payment intent ID not found")

    _stripe_post("refunds", {"payment_intent": pi_id})

    with get_db() as db:
        db.execute(
            "UPDATE dispute_payments SET status = 'refunded', refunded_at = CURRENT_TIMESTAMP WHERE id = ?",
            (payment_id,),
        )

    return True


def issue_refund_for_checkout_session(session_id: str, amount_cents: int | None = None) -> bool:
    """Issue a refund using a Stripe Checkout session id: all of it, or at most amount_cents of it.

    Safe for retries: only what hasn't been returned yet is refunded. A part refund is not repeated once
    that much has gone back.
    """
    session = get_session(session_id)
    pi_id = session.get("payment_intent")
    if not pi_id:
        raise RuntimeError("Cannot issue refund: payment intent ID not found for session")

    refunds = _stripe_get(f"refunds?payment_intent={urllib.parse.quote(pi_id)}&limit=100").get("data") or []
    returned = sum(refund["amount"] for refund in refunds if refund.get("status") not in ("failed", "canceled"))
    left = session["amount_total"] - returned
    if amount_cents is not None:
        left = min(left, amount_cents - returned)
    if left > 0:
        _stripe_post("refunds", {"payment_intent": pi_id, "amount": str(left)})
    return True


def revoke_refunded(charge: dict) -> None:
    """A fully refunded or charged-back payment for a web report or the dispute service no longer unlocks anything."""
    intent = charge.get("payment_intent")
    if not intent or not charge.get("refunded"):
        return
    with get_db() as db:
        db.execute("UPDATE dispute_payments SET status = 'refunded', refunded_at = COALESCE(refunded_at, CURRENT_TIMESTAMP) "
                   "WHERE stripe_payment_intent_id = ?", (intent,))
    # If this lookup fails, the error reaches Stripe, which sends the refund again later.
    sessions = _stripe_get(f"checkout/sessions?payment_intent={urllib.parse.quote(str(intent))}&limit=3").get("data") or []
    with get_db() as db:
        for session in sessions:
            db.execute("UPDATE report_unlocks SET status = 'refunded' WHERE stripe_session_id = ?", (session.get("id"),))
            db.execute("UPDATE dispute_payments SET status = 'refunded', refunded_at = COALESCE(refunded_at, CURRENT_TIMESTAMP) "
                       "WHERE stripe_session_id = ?", (session.get("id"),))
