"""Money in, for the ops page: what each product brought in since a date. Refunded payments don't count.
App Store amounts are list prices before Apple's cut."""

from datetime import date

import app_funnel
import config
import web_appeals
from db import get_db

GOAL_CENTS = 1_000_000  # $10,000


def since(start: date) -> dict:
    day = start.isoformat()
    with get_db() as db:
        reports = db.execute(
            "SELECT SUM(stripe_session_id NOT LIKE 'iap:%') AS web, SUM(stripe_session_id LIKE 'iap:%') AS app, "
            "SUM(CASE WHEN stripe_session_id NOT LIKE 'iap:%' THEN amount_cents ELSE 0 END) AS web_cents, "
            "SUM(CASE WHEN stripe_session_id LIKE 'iap:%' THEN amount_cents ELSE 0 END) AS app_cents "
            "FROM report_unlocks WHERE status = 'paid' AND stripe_session_id NOT LIKE 'plus:%' AND COALESCE(paid_at, created_at) >= ?", (day,)).fetchone()
        mail = db.execute(
            "SELECT COUNT(*) AS n, SUM(amount_cents) AS cents FROM mail_orders WHERE prepaid = 0 AND paid_at >= ? "
            "AND status NOT IN ('refunded', 'refund_pending', 'awaiting_payment', 'expired')", (day,)).fetchone()
        appeals = db.execute(
            "SELECT SUM(web_plan = 'letter') AS letter, SUM(web_plan = 'all_in') AS all_in, "
            "SUM(unlock_key LIKE 'iap:%') AS app FROM device_appeals WHERE unlocked_at >= ?", (day,)).fetchone()
    rows = [
        {"product": "Bill check report, web", "count": reports["web"] or 0, "cents": reports["web_cents"] or 0},
        {"product": "Bill check report, app", "count": reports["app"] or 0, "cents": reports["app_cents"] or 0},
        {"product": "Appeal letter, web", "count": appeals["letter"] or 0, "cents": (appeals["letter"] or 0) * config.WEB_APPEAL_LETTER_CENTS},
        {"product": "Appeal done for you, web", "count": appeals["all_in"] or 0, "cents": (appeals["all_in"] or 0) * config.WEB_APPEAL_ALL_IN_CENTS},
        {"product": "Appeal unlock, app", "count": appeals["app"] or 0, "cents": (appeals["app"] or 0) * config.REPORT_PRICE_CENTS},
        {"product": "Mailed or faxed letters", "count": mail["n"] or 0, "cents": mail["cents"] or 0},
    ]
    total = sum(row["cents"] for row in rows)
    return {"rows": rows, "total_cents": total, "goal_cents": GOAL_CENTS, "start": day,
            "web_appeal_funnel": web_appeals.funnel((date.today() - start).days or 1),
            "app": app_funnel.since(start)}
