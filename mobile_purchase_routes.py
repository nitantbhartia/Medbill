"""iOS app API: unlock a bill with an in-app purchase, and the RevenueCat webhook."""

from __future__ import annotations

import secrets

from fastapi import APIRouter, Depends, HTTPException, Request

import config
import mobile_auth
import mobile_purchases
import mobile_view
from api import _check_rate_limit
from mobile_routes import ok

router = APIRouter(prefix="/api/m")


@router.post("/bills/{bill_id}/unlock")
def unlock_bill(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    # Not async: it waits on RevenueCat, and waiting on the event loop would stop every other visitor.
    mobile_auth.require_device_bill_access(device_id, bill_id)
    if not _check_rate_limit(f"m-unlock:{device_id}", config.UNLOCK_TRIES_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again in an hour. You won't be charged twice.")
    transaction_id = str(payload.get("transaction_id") or "").strip()
    used = True
    if transaction_id:
        used = mobile_purchases.unlock_with_purchase(device_id, bill_id, transaction_id)
    elif not mobile_purchases.unlock_with_plus(device_id, bill_id, force_refresh=True):
        raise HTTPException(402, "BillKarma Plus is not active on this device")
    # purchase_unused: this bill was already open, so the app keeps the purchase for the next one instead of losing it.
    return ok({**mobile_view.build_bill_view(bill_id, device_id), "purchase_unused": not used})


@router.post("/revenuecat/webhook")
async def revenuecat_webhook(request: Request, payload: dict):
    expected = config.REVENUECAT_WEBHOOK_AUTH
    presented = request.headers.get("authorization", "")
    if not expected or not secrets.compare_digest(presented, expected):
        raise HTTPException(401, "Invalid webhook authorization")
    mobile_purchases.handle_webhook_event(payload.get("event") or {})
    return ok({"ok": True})
