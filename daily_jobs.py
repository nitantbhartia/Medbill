"""Daily follow-up and reminder jobs, run inside the web process (the service runs one replica)."""

import logging
import runpy
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import config
import compliance
import dispute_service
import hold_calls
import mail_tracking
import ocr_quality
import rule_learning

log = logging.getLogger(__name__)
REMINDER_SCRIPT = Path(__file__).parent / "scripts" / "send_concierge_reminders.py"


def seconds_until_next_run(now: datetime) -> float:
    next_run = now.replace(hour=config.DAILY_JOBS_HOUR_UTC, minute=0, second=0, microsecond=0)
    if next_run <= now:
        next_run += timedelta(days=1)
    return (next_run - now).total_seconds()


def run_daily_jobs() -> None:
    try:
        log.info("Daily jobs: %d hospital follow-ups sent", dispute_service.process_due_followups())
    except Exception:
        log.exception("Daily jobs: hospital follow-ups failed")
    try:
        hold_calls.reap_stale_calls()
    except Exception:
        log.exception("Daily jobs: stale hold calls failed")
    try:
        mail_tracking.catch_up()
        import device_appeals
        device_appeals.remove_old_denial_pages()
        mail_tracking.forget_old_letters()
    except Exception:
        log.exception("Daily jobs: mailed letters failed")
    try:
        import billing_directory
        log.info("Daily jobs: billing directory learned %s", billing_directory.backfill())
    except Exception:
        log.exception("Daily jobs: billing directory failed")
    try:
        import reply_times
        log.info("Daily jobs: reply times for %d hospitals", reply_times.refresh())
    except Exception:
        log.exception("Daily jobs: reply times failed")
    try:
        log.info("Daily jobs: %d old records purged", compliance.purge_old_data())
    except Exception:
        log.exception("Daily jobs: retention purge failed")
    try:
        import web_appeals
        log.info("Daily jobs: %d web appeal emails sent", web_appeals.send_due_emails())
    except Exception:
        log.exception("Daily jobs: web appeal emails failed")
    try:
        rule_learning.nightly_update()
    except Exception:
        log.exception("Daily jobs: rule demotions failed")
    try:
        ocr_quality.record_weekly()
    except Exception:
        log.exception("Daily jobs: weekly OCR quality numbers failed")
    try:
        runpy.run_path(str(REMINDER_SCRIPT), run_name="__main__")
    except Exception:
        log.exception("Daily jobs: reminders failed")


def _loop() -> None:
    while True:
        time.sleep(seconds_until_next_run(datetime.now(timezone.utc)))
        run_daily_jobs()


def _mail_loop() -> None:
    """People are told within a day that their letter is mailed or refunded, so those retries run every hour.
    A cancellation only has a few hours, so it is retried every few minutes."""
    last_hourly = time.monotonic()
    phones_pending = True  # once soon after each start too, so frequent deploys don't keep putting it off
    while True:
        time.sleep(config.MAIL_CANCEL_RETRY_SECONDS)
        try:
            mail_tracking.retry_cancellations()
            if time.monotonic() - last_hourly >= config.MAIL_JOB_SECONDS:
                last_hourly = time.monotonic()
                mail_tracking.run_hourly()
                phones_pending = True
        except Exception:
            log.exception("Mail job failed")
        if phones_pending:
            phones_pending = False
            _hospital_phones()


def _hospital_phones() -> None:
    """A batch of missing hospital phones each hour from the public NPI registry, until every hospital has been asked."""
    try:
        import hospital_corrections
        import npi_phones
        corrected = hospital_corrections.apply()
        if corrected:
            log.info("Hospital corrections applied: %s", corrected)
        result = npi_phones.backfill()
        if result["checked"]:
            log.info("Hospital phones from the NPI registry: %s", result)
    except Exception:
        log.exception("Hospital phones failed")


def _hold_call_loop() -> None:
    """Calls asked for after hours are placed within a minute of the billing office opening."""
    while True:
        time.sleep(60)
        try:
            hold_calls.dial_due()
        except Exception:
            log.exception("Placing queued hold calls failed")


def start_daily_jobs() -> None:
    threading.Thread(target=_loop, daemon=True, name="daily-jobs").start()
    threading.Thread(target=_mail_loop, daemon=True, name="mail-jobs").start()
    if config.HOLD_CALLS_ENABLED:
        threading.Thread(target=_hold_call_loop, daemon=True, name="hold-calls").start()
