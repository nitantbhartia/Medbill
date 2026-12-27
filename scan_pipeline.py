"""Shared scan pipeline: OCR one or more bill pages, analyze, and save. Used by the web and mobile APIs."""

from __future__ import annotations

import logging
from functools import partial

import anyio
import anyio.to_thread

import analyzer
import bill_contact
import billing_directory
import config
import eob_observations
import extraction_selfcheck
import insurance_check
import scan_dates
import scanner
import validators.text_layer as text_layer_check
from db import get_db
from compliance import scrub_extracted_data

log = logging.getLogger(__name__)


class AnalysisFailed(Exception):
    """Raised when extraction worked but analyzing or saving the bill did not."""


_slots = anyio.CapacityLimiter(config.SCANS_AT_ONCE)


async def in_background(work, *args):
    """Run a slow read in a thread, so everyone else's pages and the payment webhooks keep answering."""
    return await anyio.to_thread.run_sync(partial(work, *args), limiter=_slots)


NO_CHARGES = ("That photo doesn't show any charges. Take a photo of the bill itself: the page with the amounts, "
              "ideally the itemized list of charges.")


def require_charges(extracted: dict) -> None:
    """A read with no charge lines and no totals is not a bill (a logo, a letter, a blank page). Saying "nothing looks
    wrong" about it would be false, so it's refused before anything is saved."""
    totals = (extracted.get("total_charged"), extracted.get("total_patient_owes"))
    if not (extracted.get("line_items") or []) and not any(t not in (None, 0, 0.0, "") for t in totals):
        raise ValueError(NO_CHARGES)


def extract_pages(images: list[tuple[bytes, str]], text_layer: str | None = None) -> dict:
    """OCR one page, or several pages merged into one bill. Raises scanner errors as-is.
    A PDF's text layer, when there is one, is passed along: its numbers are exact and win over the image."""
    if len(images) == 1:
        return scanner.process_bill_with_verification(*images[0], text_layer=text_layer) if text_layer else scanner.process_bill_with_verification(*images[0])
    return scanner.process_multi_page_bill(images, text_layer) if text_layer else scanner.process_multi_page_bill(images)


def run_scan(
    images: list[tuple[bytes, str]],
    zip_code: str,
    user_id: int | None,
    referral_code: str | None,
    eob_images: list[tuple[bytes, str]] | None = None,
    share_observations: bool = False,
    text_layer: str | None = None,
    input_kind: str | None = None,
) -> tuple[int, dict, dict]:
    """OCR the pages, analyze, save. Returns (bill_id, extracted, analysis)."""
    text_layer = text_layer_check.clean(text_layer) or None
    extracted = extract_pages(images, text_layer) if text_layer else extract_pages(images)
    require_charges(extracted)
    eob_data = None
    try:
        extracted = scrub_extracted_data(extracted)
        if text_layer:
            text_layer_check.reconcile(extracted, text_layer)
        scan_dates.normalise(extracted)
        extracted = extraction_selfcheck.check_lines(extracted, images, text_layer)
        if eob_images:
            eob_data = scrub_extracted_data(extract_pages(eob_images))
            extracted = analyzer.merge_eob_into_extracted(extracted, eob_data)
        bill_id, analysis = _analyze_and_save(extracted, zip_code, user_id, referral_code, input_kind, eob_data)
        if eob_data:
            insurance_check.record(bill_id, eob_data, extracted.get("total_patient_owes"))
            if share_observations:
                _share_observations(bill_id, eob_data, extracted, zip_code)
    except Exception as exc:
        log.error("Analysis/save failed: %s", exc, exc_info=True)
        raise AnalysisFailed(str(exc)) from exc
    return bill_id, extracted, analysis


def _analyze_and_save(extracted: dict, zip_code: str, user_id: int | None, referral_code: str | None,
                      input_kind: str | None, eob_data: dict | None = None) -> tuple[int, dict]:
    analysis = analyzer.analyze_bill(extracted, zip_code)
    bill_id = analyzer.save_bill_and_findings(user_id, extracted, analysis, zip_code, referral_code)
    with get_db() as db:
        db.execute("UPDATE bills SET input_kind = ? WHERE id = ?", (input_kind, bill_id))
    bill_contact.store_from_extraction(bill_id, extracted)
    billing_directory.record_from_bill(bill_id)
    insurance_check.record_denial(bill_id, extracted, eob_data)
    return bill_id, analysis


def check_and_save(extracted: dict, zip_code: str, user_id: int | None, referral_code: str | None, input_kind: str) -> tuple[int, dict]:
    """Analyze and keep a bill whose lines didn't come from a photo."""
    try:
        return _analyze_and_save(scan_dates.normalise(scrub_extracted_data(extracted)), zip_code, user_id, referral_code, input_kind)
    except Exception as exc:
        log.error("Analysis/save failed: %s", exc, exc_info=True)
        raise AnalysisFailed(str(exc)) from exc


def _share_observations(bill_id: int, eob_data: dict, extracted: dict, zip_code: str) -> None:
    """Store what the insurer allowed per line, for a user who agreed to help improve BillKarma."""
    hospital = analyzer.find_hospital_match(extracted.get("provider_name") or "", zip_code)
    if hospital:
        eob_observations.record(bill_id, {**eob_data, "insurer_name": eob_data.get("insurer_name") or extracted.get("insurer_name")}, hospital["facility_id"])


class CannotRebuild(Exception):
    """The stored bill doesn't hold enough to merge a statement into."""


def rebuild_extracted(bill_id: int) -> tuple[dict, dict]:
    """The saved bill and its lines in the shape the analyzer takes."""
    with get_db() as db:
        bill = db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,)).fetchone()
        items = db.execute("SELECT * FROM line_items WHERE bill_id = ? ORDER BY id", (bill_id,)).fetchall()
    if not bill or not items:
        raise CannotRebuild("no stored line items")
    extracted = {key: bill[key] for key in ("provider_name", "provider_address", "bill_date",
                                            "total_charged", "total_patient_owes", "insurer_name",
                                            "eob_patient_owes", "eob_date", "document_type", "insurer_discounted")}
    # A patient share we worked out ourselves is worked out again, never taken for the insurer's figure.
    extracted["line_items"] = [{**dict(item), **({"patient_responsibility": None} if item["patient_share_estimated"] else {})} for item in items]
    return dict(bill), extracted


def add_eob(bill_id: int, eob_images: list[tuple[bytes, str]], share_observations: bool = False) -> None:
    """Merge an insurance statement into a saved bill and redo its checks. The unlock is kept."""
    bill, extracted = rebuild_extracted(bill_id)
    eob_data = scrub_extracted_data(extract_pages(eob_images))
    try:
        merged = analyzer.merge_eob_into_extracted(extracted, eob_data)
        analysis = analyzer.analyze_bill(merged, bill["zip_code"] or "")
        analyzer.replace_findings_and_insurance_fields(bill_id, merged, analysis)
        insurance_check.record(bill_id, eob_data, bill["total_patient_owes"])
        insurance_check.record_denial(bill_id, eob_data)
        if share_observations:
            _share_observations(bill_id, eob_data, extracted, bill["zip_code"] or "")
    except Exception as exc:
        log.error("Adding a statement failed: %s", exc, exc_info=True)
        raise AnalysisFailed(str(exc)) from exc
