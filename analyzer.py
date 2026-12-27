import json
import logging
import os
import re
import time
from difflib import SequenceMatcher

import config
from code_lookup import CODE_SOURCE, fill_codes
from db import get_db
from local_rates import NATIONAL
from rule_learning import demoted_rules
from rule_sources import RULES
from validators.ambulance import check_ambulance
from validators.geo import service_zip, state_of_zip
from validators.pricing import units_of, check_pricing, get_medicare_locality, get_medicare_rate, validate_geo_match
from validators.official_prices import check_official_price
from validators.surgery_center import is_surgery_center
from validators.llm_review import review_findings
from validators.innocent_explanations import apply_innocent_explanations
from validators.duplicates import find_duplicates
from validators.unbundling import check_unbundling
from validators.upcoding import check_upcoding
from validators.nsa import check_no_surprises_act
from validators.extraction import validate_extraction, validate_cpt_description
from validators.benchmarks import check_benchmark
from validators.eob import check_eob_reconciliation
from outcome_stats import get_hospital_outcomes
from validators.er_level import check_er_level_v2
from validators.quantity import check_quantities_v2
from validators.insurer_rate import check_insurer_rate, check_peer_rate
from validators.balance_billing import check_bill_above_eob
from data_freshness import get_data_freshness_warnings, get_data_freshness

log = logging.getLogger(__name__)


def merge_eob_into_extracted(extracted: dict, eob_data: dict) -> dict:
    """
    Enrich bill extraction with insurance fields from an uploaded EOB.
    Matches by CPT first, then by line index fallback.
    """
    merged = dict(extracted or {})
    # What the statement says the patient owes, compared with the bill by check_bill_above_eob. A statement with only a
    # total still counts.
    import insurance_check  # imported here: analyzer is imported by nearly everything
    merged["eob_patient_owes"] = insurance_check.eob_owed(eob_data or {})
    merged["eob_date"] = (eob_data or {}).get("bill_date")
    bill_items = list(merged.get("line_items") or [])
    eob_items = list((eob_data or {}).get("line_items") or [])
    if not bill_items or not eob_items:
        return merged

    eob_by_cpt: dict[str, list[tuple[int, dict]]] = {}
    for i, row in enumerate(eob_items):
        code = (row.get("cpt_code") or "").strip()
        if not code:
            continue
        eob_by_cpt.setdefault(code, []).append((i, row))

    used_indices: set[int] = set()
    matched: dict[int, dict] = {}
    for idx, item in enumerate(bill_items):
        code = (item.get("cpt_code") or "").strip()
        for eob_idx, eob in eob_by_cpt.get(code, []) if code else []:
            if eob_idx not in used_indices:
                matched[idx] = eob
                used_indices.add(eob_idx)
                break
    for idx, item in enumerate(bill_items):
        # With two different codes the same position means nothing, so it only counts when a code is missing.
        if idx not in matched and idx < len(eob_items) and idx not in used_indices and not (item.get("cpt_code") and eob_items[idx].get("cpt_code")):
            matched[idx] = eob_items[idx]
            used_indices.add(idx)
        candidate = matched.get(idx)
        if candidate is None:
            continue
        for fld in ("insurance_paid", "insurance_adjustment", "patient_responsibility", "allowed_amount"):
            if item.get(fld) is None and candidate.get(fld) is not None:
                item[fld] = candidate[fld]
        if candidate.get("adjustment_codes") and not item.get("adjustment_codes"):
            item["adjustment_codes"] = list(candidate["adjustment_codes"])
        if item.get("date_of_service") is None and candidate.get("date_of_service"):
            item["date_of_service"] = candidate["date_of_service"]

    merged["line_items"] = bill_items
    if not merged.get("insurer_name") and eob_data.get("insurer_name"):
        merged["insurer_name"] = eob_data["insurer_name"]
    merged["_eob_merge"] = {
        "bill_lines": len(bill_items),
        "eob_lines": len(eob_items),
    }
    return merged


SEVERITY_ORDER = {"high": 0, "medium": 1, "low": 2, "informational": 3}

# Confidence scoring rules for findings
CONFIDENCE_RULES = {
    "duplicate_charge": "high",  # same code, date, amount — very reliable
    "price_markup": None,  # depends on markup level
    "unbundling": None,  # depends on modifier indicator
    "upcoding": "medium",  # can't confirm without medical record
    "quantity_flag": "low",  # might be correct
    "no_surprises_act": "low",  # needs more context to confirm
    "benchmark_outlier": "medium",  # statistical comparison, informational
    "eob_mismatch": "high",  # arithmetic consistency check
    "bill_above_eob": "high",  # the insurer's own figure
}

RULE_ID_BY_TYPE = {
    "duplicate_charge": "RULE_DUPLICATE_SAME_CODE_DATE_AMOUNT",
    "price_markup": "RULE_MARKUP_VS_MEDICARE",
    "unbundling": "RULE_NCCI_UNBUNDLING",
    "upcoding": "RULE_ER_LEVEL_UPCODING_HEURISTIC",
    "quantity_flag": "RULE_HIGH_QUANTITY_CHECK",
    "no_surprises_act": "RULE_NO_SURPRISES_ACT_HEURISTIC",
    "benchmark_outlier": "RULE_REGIONAL_BENCHMARK_OUTLIER",
    "eob_mismatch": "RULE_EOB_RECONCILIATION",
    "bill_above_eob": "RULE_BILL_ABOVE_EOB",
    "insurer_rate": "RULE_INSURER_CONTRACTED_RATE",
    "quantity_question": "RULE_HIGH_QUANTITY_CHECK",
    "price_info": "RULE_MARKUP_VS_MEDICARE",
    "drug_price": "RULE_DRUG_VS_MEDICARE_LIMIT",
    "equipment_price": "RULE_EQUIPMENT_VS_MEDICARE",
    "ambulance_price": "RULE_AMBULANCE_VS_MEDICARE",
    "ambulance_question": "RULE_AMBULANCE_PAIRS",
}


def _insured_in_network(item: dict, extracted_data: dict) -> bool:
    """An insurer has already cut this line's price, and nothing says the care was out of network."""
    if item.get("insurance_adjustment") is None and not insurer_discounted(extracted_data):
        return False
    text = " ".join(str(value or "") for value in (item.get("description"), extracted_data.get("provider_name"))).lower()
    return not any(word in text for word in config.OUT_OF_NETWORK_WORDS)


def insurer_discounted(extracted_data: dict) -> bool:
    """The bill as a whole shows an insurer took its share: there is a sign of insurance and less is owed than was charged.
    Most bills print the insurer's payment and discount once for the whole bill, not on each line. When everything charged
    is still owed, the insurer hasn't cut anything, so the list price is what the person faces."""
    owed = extracted_data.get("total_patient_owes")
    charged = extracted_data.get("total_charged") or sum(float(i.get("charged_amount") or 0) for i in extracted_data.get("line_items") or [])
    if owed is None or not charged or float(owed) >= float(charged) * config.INSURER_DISCOUNT_MAX_SHARE:
        return False
    return bool(extracted_data.get("insurer_name") or extracted_data.get("insurer_discounted")
                or extracted_data.get("eob_patient_owes") is not None or extracted_data.get("document_type") == "insurance_statement")


def _as_price_info(finding: dict) -> dict:
    """A price comparison on an insured, in-network line is information: the insurer already took its discount."""
    return {**finding, "type": "price_info", "severity": "low", "potential_savings": 0,
            "message": (f"Priced at {finding['markup_multiple']}\u00d7 Medicare. Your insurer already applied its discount, "
                        "so this mostly affects the insurer, not you.")}
ER_CODES = {"99281", "99282", "99283", "99284", "99285"}
HOSPITAL_STAY_CODES = {"99221", "99222", "99223", "99231", "99232", "99233", "99238", "99239"}
LAB_IMAGING_RANGES = ((70010, 79999), (80047, 89398))
SURGERY_RANGE = (10004, 69990)
NOT_SURGERY_RANGE = (36400, 36599)  # blood draws and IV access
DOCTOR_CODES = {"99202", "99203", "99204", "99205", "99211", "99212", "99213", "99214", "99215"}
ROOM_AND_BOARD_REVENUE_CODES = {"0100", "0101", "0110", "0111", "0120", "0121", "0130", "0140", "0150", "0200", "0201", "0210"}


def infer_bill_type(line_items: list[dict]) -> str:
    """The kind of bill, from its codes: er, hospital_stay, surgery, lab_imaging, doctor or other. ER wins over the rest,
    then a stay, then surgery; lab and imaging only when every coded line is a test."""
    codes = [str(item.get("cpt_code") or "").strip().upper() for item in line_items]
    if any(code in ER_CODES for code in codes):
        return "er"
    if any(code in HOSPITAL_STAY_CODES or code in ROOM_AND_BOARD_REVENUE_CODES for code in codes):
        return "hospital_stay"
    numeric = [int(code) for code in codes if len(code) == 5 and code.isdigit()]
    if any(SURGERY_RANGE[0] <= value <= SURGERY_RANGE[1] and not NOT_SURGERY_RANGE[0] <= value <= NOT_SURGERY_RANGE[1] for value in numeric):
        return "surgery"
    if numeric and all(any(low <= value <= high for low, high in LAB_IMAGING_RANGES) for value in numeric):
        return "lab_imaging"
    if any(code in DOCTOR_CODES for code in codes):
        return "doctor"
    return "other"


def _assign_confidence(finding: dict) -> str:
    """Assign a confidence level to a finding based on type and details."""
    if finding.get("evidence_level") == "low":
        return "low"

    ftype = finding.get("type")

    if ftype == "duplicate_charge":
        return "high"

    if ftype == "price_markup":
        markup = finding.get("markup_multiple", 0)
        if markup > 5:
            return "high"
        return "medium"

    if ftype == "unbundling":
        mod = finding.get("modifier_indicator")
        if mod == "0":
            return "high"
        if mod == "1":
            return "medium"
        return "medium"

    if ftype == "upcoding":
        return "medium"

    if ftype == "benchmark_outlier":
        return "medium"

    if ftype == "eob_mismatch":
        return "high"

    return "low"


def _get_outcome_precision_by_type() -> dict:
    with get_db() as db:
        rows = db.execute(
            "SELECT f.finding_type, "
            "COUNT(DISTINCT d.id) AS outcomes, "
            "SUM(CASE WHEN COALESCE(d.actual_savings, d.original_patient_owes - d.final_patient_owes, 0) > 0 "
            "THEN 1 ELSE 0 END) AS successes "
            "FROM findings f "
            "JOIN dispute_outcomes d ON d.bill_id = f.bill_id "
            "GROUP BY f.finding_type"
        ).fetchall()
    precision = {}
    for row in rows:
        outcomes = int(row["outcomes"] or 0)
        successes = int(row["successes"] or 0)
        precision[row["finding_type"]] = (successes / outcomes) if outcomes else 0.0
    return precision


_adaptive_cache: dict = {}
_adaptive_cache_ts: float = 0.0


def _invalidate_adaptive_cache() -> None:
    global _adaptive_cache_ts
    _adaptive_cache_ts = 0.0


def _get_adaptive_thresholds() -> dict:
    """
    Outcome loop v1: raise trigger thresholds slightly when precision is weak.
    Cached for ADAPTIVE_THRESHOLDS_CACHE_TTL_SECONDS to avoid a DB query per analysis.
    """
    global _adaptive_cache, _adaptive_cache_ts
    now = time.monotonic()
    if _adaptive_cache and (now - _adaptive_cache_ts) < config.ADAPTIVE_THRESHOLDS_CACHE_TTL_SECONDS:
        return _adaptive_cache

    precision = _get_outcome_precision_by_type()
    pricing_precision = precision.get("price_markup")
    benchmark_precision = precision.get("benchmark_outlier")

    pricing_markup_threshold = 3.0
    pricing_high_threshold = 5.0
    benchmark_multiplier = 1.0

    if pricing_precision is not None and pricing_precision < 0.35:
        pricing_markup_threshold = 3.5
        pricing_high_threshold = 5.5
    if benchmark_precision is not None and benchmark_precision < 0.35:
        benchmark_multiplier = 1.1

    _adaptive_cache = {
        "pricing_markup_threshold": pricing_markup_threshold,
        "pricing_high_threshold": pricing_high_threshold,
        "benchmark_multiplier": benchmark_multiplier,
        "precision_by_type": precision,
    }
    _adaptive_cache_ts = now
    return _adaptive_cache


def _ensure_evidence_panel(finding: dict, freshness: dict) -> None:
    """
    Standard evidence object for UI evidence panels.
    """
    existing = finding.get("evidence") if isinstance(finding.get("evidence"), dict) else {}
    source = existing.get("source")
    if not source:
        source = {
            "price_markup": "cms_medicare_pfs_opps",
            "benchmark_outlier": "regional_benchmark_dataset",
            "unbundling": "cms_ncci_ptp",
            "duplicate_charge": "line_item_identity_match",
            "upcoding": "er_level_heuristic",
            "quantity_flag": "line_item_quantity_check",
            "no_surprises_act": "nsa_rule_heuristic",
            "eob_mismatch": "insurance_reconciliation",
            "bill_above_eob": "insurance_statement",
            "ambulance_price": "cms_ambulance_fee_schedule",
            "ambulance_question": "cms_claims_processing_manual",
        }.get(finding.get("type"), "internal_rule")

    data_date = (
        str(freshness.get("medicare_pfs", {}).get("latest_year"))
        if source in ("cms_medicare_pfs_opps", "cms_ncci_ptp")
        else None
    )
    sample_size = existing.get("sample_size", finding.get("sample_size"))
    limitations = existing.get("limitations")
    if not limitations:
        limitations = "This finding may need human review and source document confirmation."

    finding["evidence"] = {
        "source": source,
        "data_date": data_date,
        "sample_size": sample_size,
        "confidence": finding.get("confidence"),
        "limitations": limitations,
        "source_anchor": (finding.get("line_item") or {}).get("source_anchor"),
    }


def _downgrade_severity(severity: str) -> str:
    if severity == "high":
        return "medium"
    if severity == "medium":
        return "low"
    if severity == "low":
        return "informational"
    return severity


def _sum_patient_responsibility(items: list[dict]) -> float | None:
    values = []
    for it in items:
        val = it.get("patient_responsibility")
        if val is not None:
            values.append(float(val))
    if not values:
        return None
    return max(0.0, round(sum(values), 2))


PAYMENT_ROW = re.compile(r"insurance payment|payor|payer|contractual|adjustment|write[- ]?off|patient payment|copay paid", re.I)
INSURER_ROW = re.compile(r"insurance|payor|payer|contractual", re.I)


BILLING_CODE = re.compile(r"[0-9]{4}[0-9A-Z]|[A-Z][0-9]{4}")


def _clean_billing_codes(extracted_data: dict) -> None:
    """A CPT/HCPCS code is 5 characters. Longer item or revenue numbers the reader put there can't be priced."""
    for item in extracted_data.get("line_items") or []:
        code = str(item.get("cpt_code") or "").strip().upper()
        if code and not BILLING_CODE.fullmatch(code):
            item["item_number"] = code
            item["cpt_code"] = None
        elif code:
            item["cpt_code"] = code


def _drop_payment_rows(extracted_data: dict) -> None:
    """Statements list insurance payments and allowances as rows. They are not charges, so keep them out of the checks."""
    items = extracted_data.get("line_items") or []
    kept = [
        item for item in items
        if item.get("cpt_code") or not PAYMENT_ROW.search(str(item.get("description") or ""))
    ]
    if len(kept) != len(items) and kept:
        extracted_data["line_items"] = kept
        # Remembered, because the rows themselves aren't saved and the bill is checked again after a correction.
        if any(INSURER_ROW.search(str(item.get("description") or "")) for item in items if item not in kept):
            extracted_data["insurer_discounted"] = True


def _infer_total_patient_owes(extracted_data: dict) -> str | None:
    """Infer patient balance when bill-level total_patient_owes is missing.

    Returns a source key when inferred, otherwise None.
    """
    current = extracted_data.get("total_patient_owes")
    try:
        if current is not None and float(current) > 0:
            return None
    except (TypeError, ValueError):
        pass

    line_items = extracted_data.get("line_items", [])
    if not line_items:
        return None

    # Best signal: explicit per-line patient responsibility values.
    from_line_items = _sum_patient_responsibility(line_items)
    if from_line_items is not None and from_line_items > 0:
        extracted_data["total_patient_owes"] = round(from_line_items, 2)
        return "line_item_patient_responsibility"

    # Fallback for insurer-style statements: charged - insurance paid - adjustments.
    try:
        total_charged = float(extracted_data.get("total_charged") or 0)
    except (TypeError, ValueError):
        total_charged = 0.0
    if total_charged <= 0:
        return None

    paid_total = 0.0
    adj_total = 0.0
    has_insurance_fields = False
    for item in line_items:
        if item.get("insurance_paid") is not None:
            has_insurance_fields = True
            paid_total += float(item.get("insurance_paid") or 0)
        if item.get("insurance_adjustment") is not None:
            has_insurance_fields = True
            adj_total += float(item.get("insurance_adjustment") or 0)

    if not has_insurance_fields:
        # An itemized statement with no insurance details has no known patient balance. The extractor
        # reports that as 0, and a 0 would cap every savings estimate at $0, so treat it as unknown.
        if not current:
            extracted_data["total_patient_owes"] = None
        return None

    inferred = max(0.0, total_charged - paid_total - adj_total)
    extracted_data["total_patient_owes"] = round(min(inferred, total_charged), 2)
    return "charged_minus_insurance"


def _apply_patient_impact_savings(finding: dict, bill_patient_owes: float | None) -> None:
    """Convert raw savings into patient-impact estimate when possible."""
    gross = float(finding.get("potential_savings") or 0.0)
    finding["gross_potential_savings"] = round(gross, 2)

    line_items = []
    if isinstance(finding.get("line_item"), dict):
        line_items.append(finding["line_item"])
    if isinstance(finding.get("related_items"), list):
        line_items.extend([i for i in finding["related_items"] if isinstance(i, dict)])

    patient_cap = _sum_patient_responsibility(line_items)
    if patient_cap is None and bill_patient_owes is not None:
        patient_cap = max(0.0, float(bill_patient_owes))

    if patient_cap is None:
        finding["estimated_patient_savings"] = round(gross, 2)
        return

    patient_est = min(gross, patient_cap)
    finding["estimated_patient_savings"] = round(patient_est, 2)
    finding["potential_savings"] = round(patient_est, 2)


def _apply_evidence_policy(finding: dict, freshness: dict) -> None:
    """Adjust severity when supporting evidence is sparse or stale."""
    ftype = finding.get("type")
    finding["evidence_level"] = "medium"

    if ftype == "benchmark_outlier":
        sample_size = int(finding.get("sample_size") or 0)
        if sample_size < 500:
            finding["evidence_level"] = "low"
            finding["severity"] = _downgrade_severity(finding.get("severity", "low"))
            finding["message"] += " Benchmark sample size is limited for this comparison."
        elif sample_size >= 2000:
            finding["evidence_level"] = "high"

    if ftype == "upcoding":
        # Without clinical documentation, this should remain a softer signal.
        finding["evidence_level"] = "low"
        if not config.ER_LEVEL_RULE_V2:  # v2 findings are already "low"
            finding["severity"] = _downgrade_severity(finding.get("severity", "medium"))
        finding["message"] += " This is an informational flag and requires chart-level review."

    stale_rate_data = not freshness.get("medicare_pfs", {}).get("fresh", True)
    stale_ncci = not freshness.get("ncci_edits", {}).get("fresh", True)
    if ftype in ("price_markup", "benchmark_outlier") and stale_rate_data:
        finding["evidence_level"] = "low"
        finding["severity"] = _downgrade_severity(finding.get("severity", "low"))
    if ftype == "unbundling" and stale_ncci:
        finding["evidence_level"] = "low"
        finding["severity"] = _downgrade_severity(finding.get("severity", "low"))


def _prorate_patient_responsibility(extracted_data: dict) -> None:
    """Fill missing per-line patient_responsibility from bill-level total_patient_owes.

    Most hospital bills show a "you owe" total but not per-line patient shares.
    Without this, savings are computed against the full charge instead of what the
    patient actually owes. Proration assigns each line item a share proportional
    to its charged_amount.
    """
    line_items = extracted_data.get("line_items", [])
    total_patient_owes = extracted_data.get("total_patient_owes")
    if not line_items or not total_patient_owes:
        return

    total_patient_owes = float(total_patient_owes)
    if total_patient_owes <= 0:
        return

    # Skip if any line already has patient_responsibility — the data is already present
    has_any = any(item.get("patient_responsibility") is not None for item in line_items)
    if has_any:
        return

    total_charged = sum(float(item.get("charged_amount") or 0) for item in line_items)
    if total_charged <= 0:
        return

    for item in line_items:
        charged = float(item.get("charged_amount") or 0)
        if charged > 0:
            item["patient_responsibility"] = round(
                total_patient_owes * (charged / total_charged), 2
            )
            item["_patient_resp_prorated"] = True


def compute_case_summary(findings: list[dict], has_eob: bool = False, has_portal: bool = False) -> dict:
    """Aggregate findings into a case summary with win probability and confidence."""
    if not findings:
        return {
            "potential_savings": 0, "issue_count": 0,
            "severity_breakdown": {"high": 0, "medium": 0, "low": 0, "informational": 0},
            "win_probability": 0, "confidence_score": 0, "summary_text": "",
            "evidence_types": ["bill"] + (["eob"] if has_eob else []) + (["portal"] if has_portal else []),
        }

    severity_counts = {"high": 0, "medium": 0, "low": 0, "informational": 0}
    total_savings = 0.0
    confidence_sum = 0
    conf_map = {"high": 3, "medium": 2, "low": 1}

    for f in findings:
        sev = f.get("severity", "low")
        severity_counts[sev] = severity_counts.get(sev, 0) + 1
        total_savings += float(f.get("potential_savings") or 0)
        confidence_sum += conf_map.get(f.get("confidence", "low"), 1)

    n = len(findings)
    avg_confidence = confidence_sum / n
    confidence_score = round(min(avg_confidence / 3 * 100, 100))

    base_prob = min(severity_counts["high"] * 25 + severity_counts["medium"] * 15, 80)
    evidence_bonus = (10 if has_eob else 0) + (5 if has_portal else 0)
    win_probability = min(base_prob + evidence_bonus, 95)

    summary_text = _build_summary_text(n, severity_counts, total_savings, win_probability)

    return {
        "potential_savings": round(total_savings, 2),
        "issue_count": n,
        "severity_breakdown": severity_counts,
        "win_probability": win_probability,
        "confidence_score": confidence_score,
        "summary_text": summary_text,
        "evidence_types": ["bill"] + (["eob"] if has_eob else []) + (["portal"] if has_portal else []),
    }


def _build_summary_text(n: int, severity: dict, savings: float, win_prob: int) -> str:
    """Build a plain-English summary for the case summary card."""
    parts = []
    if severity.get("high"):
        parts.append(f"{severity['high']} high-confidence billing error{'s' if severity['high'] != 1 else ''}")
    if severity.get("medium"):
        parts.append(f"{severity['medium']} issue{'s' if severity['medium'] != 1 else ''} worth reviewing")

    if not parts:
        return "We found some potential issues but none with strong enough evidence to dispute confidently."

    finding_desc = " and ".join(parts)
    text = f"We found {finding_desc} totaling ${savings:,.0f} in potential savings."
    if win_prob >= 70:
        text += " Based on the evidence strength, this is a strong case to dispute."
    elif win_prob >= 40:
        text += " With the right approach, there's a reasonable chance of getting a reduction."
    else:
        text += " The evidence is limited, but it's still worth raising these issues."
    return text


def analyze_bill(extracted_data: dict, zip_code: str) -> dict:
    """
    Run all analysis checks against extracted bill data.
    Returns findings sorted by severity, with confidence scoring,
    extraction validation, geo checks, and data freshness warnings.
    """
    findings = []
    warnings = []
    total_potential_savings = 0.0
    freshness = get_data_freshness()
    adaptive = _get_adaptive_thresholds()

    _drop_payment_rows(extracted_data)
    _clean_billing_codes(extracted_data)
    matched_hospital = find_hospital_match(extracted_data.get("provider_name") or "", zip_code)
    # Without the person's own ZIP code a name can match a hospital in another state, so its address proves nothing.
    hospital_zip = matched_hospital["zip"] if matched_hospital and matched_hospital["state"] == state_of_zip(zip_code) else None
    care_zip = service_zip(zip_code, extracted_data.get("provider_address"), hospital_zip)
    locality = get_medicare_locality(zip_code, extracted_data.get("provider_address"), hospital_zip)
    fill_codes(extracted_data, matched_hospital)
    line_items = extracted_data.get("line_items", [])

    inferred_patient_owes_source = _infer_total_patient_owes(extracted_data)
    if inferred_patient_owes_source:
        warnings.append(
            "Estimated patient balance from insurance/billing breakdown because explicit outstanding balance was not detected."
        )

    # Prorate bill-level patient_owes to line items so savings are patient-centric
    _prorate_patient_responsibility(extracted_data)

    # Pre-analysis: validate extraction quality
    extraction_issues = validate_extraction(extracted_data)
    if extraction_issues:
        warnings.extend(extraction_issues)

    # Pre-analysis: geo match check
    geo_warning = validate_geo_match(zip_code, extracted_data.get("provider_address"))
    if geo_warning:
        warnings.append(geo_warning)

    # Pre-analysis: data freshness check
    dos_dates = [item.get("date_of_service") for item in line_items if item.get("date_of_service")]
    if dos_dates:
        freshness_warnings = get_data_freshness_warnings(dos_dates[0])
        warnings.extend(freshness_warnings)

    # Pre-analysis: CPT description cross-check
    for item in line_items:
        if item.get("cpt_code") and item.get("description"):
            if not validate_cpt_description(item["cpt_code"], item["description"]):
                warnings.append(
                    f"CPT {item['cpt_code']} description doesn't match our records "
                    f"for '{item['description']}'. The code may be misread."
                )

    if config.QUANTITY_RULE_V2:
        for finding in check_quantities_v2(line_items):
            _apply_evidence_policy(finding, freshness)
            findings.append(finding)
            total_potential_savings += finding["potential_savings"]

    for finding in check_ambulance(line_items, zip_code, adaptive["pricing_markup_threshold"]):
        if finding["type"] == "ambulance_price" and config.INSURED_PRICE_INFO_ONLY and _insured_in_network(finding["line_item"], extracted_data):
            finding = _as_price_info(finding)
        _apply_evidence_policy(finding, freshness)
        findings.append(finding)

    hospital = matched_hospital if extracted_data.get("insurer_name") else None
    at_surgery_center = (not matched_hospital and infer_bill_type(line_items) not in ("er", "hospital_stay")
                         and is_surgery_center(extracted_data.get("provider_name")))
    for item in line_items:
        # CHECK 0: the insurer's own contracted rate at this hospital, which beats the Medicare comparison
        insurer_finding = check_insurer_rate(item, hospital["facility_id"], extracted_data["insurer_name"], hospital["name"]) if hospital else None
        # A hospital whose files often disagree with what insurers paid keeps its file rate as supporting evidence only
        file_unreliable = bool(insurer_finding and hospital.get("mrf_reliability") == "low")
        if file_unreliable:
            insurer_finding["severity"] = "low"
        peer_finding = check_peer_rate(item, hospital["facility_id"], extracted_data["insurer_name"], hospital["name"]) if hospital and not insurer_finding else None
        insurer_finding = insurer_finding or peer_finding
        if insurer_finding:
            _apply_evidence_policy(insurer_finding, freshness)
            findings.append(insurer_finding)
            total_potential_savings += insurer_finding["potential_savings"]

        # CHECK 1: Price vs Medicare rate (the fallback when no insurer rate was found)
        insurer_rate_stands = insurer_finding and not file_unreliable and insurer_finding is not peer_finding
        # Drugs, equipment and surgery centers have price lists of their own
        official = None if insurer_rate_stands else check_official_price(
            item, zip_code, locality, at_surgery_center, adaptive["pricing_markup_threshold"], adaptive["pricing_high_threshold"])
        pricing_finding = None if insurer_rate_stands else official["finding"] if official else check_pricing(
            item,
            locality,
            markup_threshold=adaptive["pricing_markup_threshold"],
            high_markup_threshold=adaptive["pricing_high_threshold"],
            zip_code=care_zip,
        )
        if pricing_finding and config.INSURED_PRICE_INFO_ONLY and _insured_in_network(item, extracted_data):
            pricing_finding = _as_price_info(pricing_finding)
        if pricing_finding:
            _apply_evidence_policy(pricing_finding, freshness)
            _apply_patient_impact_savings(pricing_finding, extracted_data.get("total_patient_owes"))
            findings.append(pricing_finding)
            total_potential_savings += pricing_finding["potential_savings"]

        # CHECK 2: Duplicate charges
        dup_finding = find_duplicates(item, line_items)
        if dup_finding:
            _apply_evidence_policy(dup_finding, freshness)
            _apply_patient_impact_savings(dup_finding, extracted_data.get("total_patient_owes"))
            findings.append(dup_finding)
            total_potential_savings += dup_finding["potential_savings"]

        # CHECK 3: Unbundling detection
        unbundle_finding = check_unbundling(item, line_items)
        if unbundle_finding:
            _apply_evidence_policy(unbundle_finding, freshness)
            _apply_patient_impact_savings(unbundle_finding, extracted_data.get("total_patient_owes"))
            findings.append(unbundle_finding)
            total_potential_savings += unbundle_finding["potential_savings"]

        # CHECK 4: Upcoding detection
        upcode_finding = check_er_level_v2(item, line_items) if config.ER_LEVEL_RULE_V2 else check_upcoding(item)
        if upcode_finding:
            _apply_evidence_policy(upcode_finding, freshness)
            _apply_patient_impact_savings(upcode_finding, extracted_data.get("total_patient_owes"))
            findings.append(upcode_finding)
            total_potential_savings += upcode_finding["potential_savings"]

        # CHECK 5: Quantity flags (the old rule; QUANTITY_RULE_V2 replaces it below, once per bill)
        if not config.QUANTITY_RULE_V2 and item.get("quantity") and item["quantity"] > 1 and item.get("charged_amount") and item.get("cpt_code") not in config.MILEAGE_CODES:
            extra = item["charged_amount"] * (item["quantity"] - 1) / item["quantity"]
            findings.append(
                {
                    "type": "quantity_flag",
                    "severity": "low",
                    "line_item": item,
                    "potential_savings": round(extra, 2),
                    "message": (
                        f"You were billed for {item['quantity']} units of "
                        f"'{item['description']}'. If only 1 was administered, "
                        f"the extra units add ${extra:,.2f}."
                    ),
                }
            )
            _apply_evidence_policy(findings[-1], freshness)
            _apply_patient_impact_savings(findings[-1], extracted_data.get("total_patient_owes"))
            total_potential_savings += findings[-1]["potential_savings"]

        # CHECK 6: Regional benchmark comparison, which compares list prices, so it says nothing about a discounted line
        benchmark_finding = None if config.INSURED_PRICE_INFO_ONLY and _insured_in_network(item, extracted_data) else check_benchmark(
            item,
            zip_code,
            extracted_data.get("provider_address"),
            percentile_multiplier=adaptive["benchmark_multiplier"],
        )
        if benchmark_finding:
            _apply_evidence_policy(benchmark_finding, freshness)
            _apply_patient_impact_savings(benchmark_finding, extracted_data.get("total_patient_owes"))
            findings.append(benchmark_finding)
            total_potential_savings += benchmark_finding["potential_savings"]

    # CHECK 7: No Surprises Act
    nsa_finding = check_no_surprises_act(extracted_data)
    if nsa_finding:
        _apply_evidence_policy(nsa_finding, freshness)
        _apply_patient_impact_savings(nsa_finding, extracted_data.get("total_patient_owes"))
        findings.append(nsa_finding)
        total_potential_savings += nsa_finding.get("potential_savings", 0)

    # CHECK 8: EOB math reconciliation
    eob_findings = check_eob_reconciliation(extracted_data)
    for eob_finding in eob_findings:
        _apply_evidence_policy(eob_finding, freshness)
        _apply_patient_impact_savings(eob_finding, extracted_data.get("total_patient_owes"))
        findings.append(eob_finding)
        total_potential_savings += eob_finding.get("potential_savings", 0)

    # CHECK 9: the bill asks for more than the insurance statement says the patient owes
    above_eob = check_bill_above_eob(extracted_data)
    if above_eob:
        _apply_evidence_policy(above_eob, freshness)
        _apply_patient_impact_savings(above_eob, extracted_data.get("total_patient_owes"))
        findings.append(above_eob)
        total_potential_savings += above_eob.get("potential_savings", 0)

    # B16.7: rules that hospitals mostly reject are shown only as worth asking, and rules still in shadow mode are set aside
    outcome_hospital = matched_hospital
    demoted = demoted_rules(outcome_hospital["facility_id"] if outcome_hospital else None)
    shadow = [f for f in findings if _is_shadow(f)]
    findings = [f for f in findings if f not in shadow]
    total_potential_savings -= sum(f.get("potential_savings", 0) for f in shadow)
    for finding in findings:
        if RULE_ID_BY_TYPE.get(finding.get("type")) in demoted and finding.get("severity") in ("high", "medium"):
            finding["severity"], finding["demoted"] = "low", True
            total_potential_savings -= finding.get("potential_savings", 0)

    # B16.5: a legitimate explanation downgrades a finding, and a charge only worth asking about adds nothing to the total
    for finding in findings:
        was_counted = finding.get("severity") in ("high", "medium")
        apply_innocent_explanations([finding])
        if was_counted and finding.get("innocent_reason") and finding["severity"] not in ("high", "medium"):
            total_potential_savings -= finding.get("potential_savings", 0)

    counted = [f for f in findings if f.get("severity") in ("high", "medium")]
    review_findings(line_items, findings)
    total_potential_savings -= sum(f.get("potential_savings", 0) for f in counted if f.get("severity") not in ("high", "medium"))
    bill_patient_owes = extracted_data.get("total_patient_owes")
    if bill_patient_owes is not None:
        total_potential_savings = min(total_potential_savings, float(bill_patient_owes))

    # Assign confidence to each finding
    for finding in findings:
        finding["rule_id"] = finding.get("rule_id") or RULE_ID_BY_TYPE.get(finding.get("type"), "RULE_GENERIC_HEURISTIC")
        finding["confidence"] = _assign_confidence(finding)
        if (finding.get("line_item") or {}).get("code_source") == CODE_SOURCE and matched_hospital:
            finding["code_source_note"] = f"Code from {matched_hospital['name']}'s own price list."
        _ensure_evidence_panel(finding, freshness)

    # Within a severity, findings this hospital has actually corrected for people come first.
    hospital_outcomes = get_hospital_outcomes(outcome_hospital["facility_id"]) if outcome_hospital else {}
    for finding in findings:
        record = hospital_outcomes.get(finding.get("rule_id") or "")
        finding["hospital_success_rate"] = record["success_rate"] if record else None
    findings.sort(key=lambda f: (SEVERITY_ORDER.get(f.get("severity", "low"), 2), -(f.get("hospital_success_rate") or 0)))

    has_patient_data = any(
        item.get("patient_responsibility") is not None for item in line_items
    )
    savings_prorated = any(
        item.get("_patient_resp_prorated") for item in line_items
    )

    return {
        "total_findings": len(findings),
        "total_potential_savings": round(total_potential_savings, 2),
        "total_gross_potential_savings": round(
            sum(float(f.get("gross_potential_savings", f.get("potential_savings", 0) or 0)) for f in findings), 2
        ),
        "findings": findings,
        "shadow_findings": shadow,
        "warnings": warnings,
        "medicare_locality": locality,
        "bill_total": extracted_data.get("total_charged"),
        "patient_owes": extracted_data.get("total_patient_owes"),
        "patient_owes_inferred_source": inferred_patient_owes_source,
        "has_patient_data": has_patient_data,
        "savings_prorated": savings_prorated,
        "adaptive_thresholds": {
            "pricing_markup_threshold": adaptive["pricing_markup_threshold"],
            "pricing_high_threshold": adaptive["pricing_high_threshold"],
            "benchmark_percentile_multiplier": adaptive["benchmark_multiplier"],
        },
    }


def _page_number(value) -> int | None:
    try:
        page = int(value)
    except (TypeError, ValueError):
        return None
    return page if 1 <= page <= 50 else None


def _line_box(value) -> str | None:
    """Where the reader says a line sits on its page: [ymin, xmin, ymax, xmax] from 0 to 1000, as JSON. None if unusable."""
    if not isinstance(value, (list, tuple)) or len(value) != 4:
        return None
    try:
        y0, x0, y1, x1 = (float(v) for v in value)
    except (TypeError, ValueError):
        return None
    if not (0 <= y0 < y1 <= 1000 and 0 <= x0 < x1 <= 1000):
        return None
    return json.dumps([round(y0), round(x0), round(y1), round(x1)])


def _insert_findings(db, bill_id: int, analysis: dict) -> None:
    for finding in analysis.get("shadow_findings", []):
        db.execute("INSERT INTO shadow_findings (bill_id, rule_id, finding_type, severity, details) VALUES (?, ?, ?, ?, ?)",
                   (bill_id, finding.get("rule_id") or RULE_ID_BY_TYPE.get(finding["type"], ""), finding["type"], finding.get("severity"), json.dumps(finding)))
    for finding in analysis.get("findings", []):
        db.execute(
            "INSERT INTO findings (bill_id, finding_type, rule_id, severity, confidence, "
            "evidence_source, evidence_json, potential_savings, message, details) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                bill_id,
                finding["type"],
                finding.get("rule_id"),
                finding["severity"],
                finding.get("confidence"),
                (finding.get("evidence") or {}).get("source"),
                json.dumps(finding.get("evidence") or {}),
                finding.get("potential_savings", 0),
                finding["message"],
                json.dumps(finding),
            ),
        )


def replace_findings_and_insurance_fields(bill_id: int, extracted: dict, analysis: dict) -> None:
    """Re-run results for a saved bill (after adding an EOB). The bill row, and so its unlock, stays."""
    global _stats_cache_ts
    _stats_cache_ts = 0.0
    with get_db() as db:
        db.execute("DELETE FROM findings WHERE bill_id = ?", (bill_id,))
        stored = db.execute("SELECT id FROM line_items WHERE bill_id = ? ORDER BY id", (bill_id,)).fetchall()
        for row, item in zip(stored, extracted.get("line_items", [])):
            db.execute(
                "UPDATE line_items SET insurance_paid = ?, insurance_adjustment = ?, patient_responsibility = ?, "
                "date_of_service = ?, patient_share_estimated = ? WHERE id = ?",
                (item.get("insurance_paid"), item.get("insurance_adjustment"), item.get("patient_responsibility"),
                 item.get("date_of_service"), 1 if item.get("_patient_resp_prorated") else 0, row["id"]),
            )
        db.execute("UPDATE bills SET total_findings = ?, total_potential_savings = ?, rules_version = ?, dataset_versions = ? WHERE id = ?",
                   (analysis["total_findings"], analysis["total_potential_savings"], config.RULES_VERSION,
                    json.dumps(dataset_versions()), bill_id))
        _insert_findings(db, bill_id, analysis)


def _is_shadow(finding: dict) -> bool:
    return bool(RULES.get(RULE_ID_BY_TYPE.get(finding.get("type"), ""), {}).get("shadow"))


def dataset_versions() -> dict:
    """The data a result was computed from, stored with the bill so it can be reproduced."""
    with get_db() as db:
        mue = db.execute("SELECT MAX(version) AS v FROM mue_limits").fetchone()
        files = db.execute("SELECT MAX(file_updated) AS d FROM price_observations").fetchone()
    return {"medicare_pfs": config.MEDICARE_PFS_YEAR, "ncci": config.NCCI_EDITS_VERSION,
            "mue": mue["v"] if mue else None, "hospital_files": files["d"] if files else None}


def save_bill_and_findings(
    user_id: int | None, extracted: dict, analysis: dict, zip_code: str = "", referral_code: str | None = None
) -> int:
    """Persist a scanned bill, its line items, and findings to the database."""
    global _stats_cache_ts
    _stats_cache_ts = 0.0  # invalidate stats cache so next call reflects new data

    with get_db() as db:
        cursor = db.execute(
            "INSERT INTO bills (user_id, provider_name, provider_address, bill_date, zip_code, "
            "total_charged, total_patient_owes, total_findings, total_potential_savings, status, referral_code, insurer_name) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'analyzed', ?, ?)",
            (
                user_id,
                extracted.get("provider_name"),
                extracted.get("provider_address"),
                extracted.get("bill_date"),
                zip_code,
                extracted.get("total_charged"),
                extracted.get("total_patient_owes"),
                analysis["total_findings"],
                analysis["total_potential_savings"],
                referral_code,
                extracted.get("insurer_name"),
            ),
        )
        bill_id = cursor.lastrowid
        db.execute("UPDATE bills SET rules_version = ?, dataset_versions = ?, document_type = ?, insurer_discounted = ? WHERE id = ?",
                   (config.RULES_VERSION, json.dumps(dataset_versions()), extracted.get("document_type"),
                    1 if insurer_discounted(extracted) else 0, bill_id))

        for item in extracted.get("line_items", []):
            medicare_rate = get_medicare_rate(item["cpt_code"], analysis.get("medicare_locality") or NATIONAL, item.get("date_of_service")) if item.get("cpt_code") else None
            markup = (
                round(item["charged_amount"] / (medicare_rate * units_of(item)), 2)
                if medicare_rate and item.get("charged_amount")
                else None
            )
            db.execute(
                "INSERT INTO line_items (bill_id, date_of_service, cpt_code, description, "
                "quantity, charged_amount, insurance_paid, insurance_adjustment, "
                "patient_responsibility, medicare_rate, markup_multiple, extraction_confidence, "
                "needs_confirm, issue_kind, issue_field, modifiers, code_source, issue_choices, patient_share_estimated, page, box) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    bill_id,
                    item.get("date_of_service"),
                    item.get("cpt_code"),
                    item.get("description"),
                    item.get("quantity", 1),
                    item.get("charged_amount"),
                    item.get("insurance_paid"),
                    item.get("insurance_adjustment"),
                    item.get("patient_responsibility"),
                    medicare_rate,
                    markup,
                    item.get("confidence", "high"),
                    1 if item.get("needs_confirm") else 0,
                    item.get("issue_kind"),
                    item.get("issue_field"),
                    json.dumps(item.get("modifiers") or []),
                    item.get("code_source"),
                    item.get("issue_choices"),
                    1 if item.get("_patient_resp_prorated") else 0,
                    _page_number(item.get("page")),
                    _line_box(item.get("box")),
                ),
            )

        _insert_findings(db, bill_id, analysis)

    return bill_id


_HOSPITAL_GENERIC = frozenset({"the", "of", "and", "at", "a", "an", "inc", "llc", "ltd"})


# Words nearly every hospital has. Two names that share only these aren't the same place.
_HOSPITAL_KIND = frozenset({"medical", "center", "centre", "hospital", "hospitals", "health", "healthcare", "system", "clinic", "regional",
                            "community", "campus", "ctr", "med", "hosp", "general", "memorial", "university", "saint", "st"})


def _own_words(norm_name: str, city: str | None = None) -> set[str]:
    place = set(_norm_hospital_name(city or "").split())
    words = {w for w in norm_name.split() if w not in _HOSPITAL_GENERIC and w not in _HOSPITAL_KIND}
    return (words - place) or words


def _same_own_words(bill_name: str, listed_name: str, city: str | None) -> bool:
    """"Harbor View Medical Center" is not "LAC/Harbor-UCLA Medical Center", however alike the letters are: every word that
    makes one of the two names its own has to be in the other, allowing for a misread letter."""
    ours, theirs = _own_words(bill_name, city), _own_words(listed_name, city)
    if not ours or not theirs:
        return bill_name == listed_name  # nothing but words like "Community Hospital"

    def found(word: str, name: str) -> bool:
        joined = name.replace(" ", "")
        return word in joined or any(SequenceMatcher(None, word, other).ratio() >= 0.8 for other in name.split())

    return all(found(w, listed_name) for w in ours) or all(found(w, bill_name) for w in theirs)


def _norm_hospital_name(name: str) -> str:
    txt = re.sub(r"[^a-z0-9\s]", " ", name.lower())
    return re.sub(r"\s+", " ", txt).strip()


def find_hospital_match(provider_name: str, zip_code: str | None) -> dict | None:
    """Fuzzy-match a bill's provider_name against the hospitals table. Returns the best match or None."""
    if not provider_name or len(provider_name.strip()) < 4:
        return None
    tokens = [t for t in _norm_hospital_name(provider_name).split()
              if t not in _HOSPITAL_GENERIC and len(t) > 2]
    if not tokens:
        return None

    keyword = tokens[0]
    pattern = f"%{keyword}%"
    base_query = """
        SELECT h.facility_id, h.name, h.city, h.state, h.zip, h.phone,
               h.hospital_type, h.is_nonprofit, h.ownership, h.ownership_type,
               h.is_pe_owned, h.pe_firm, h.slug, h.state_slug, h.city_slug,
               h.cms_star_rating, h.bed_count,
               m.avg_markup_vs_medicare, m.billing_grade, m.national_percentile,
               f.charity_care_pct, f.has_financial_assistance, f.fa_application_url, h.mrf_reliability, h.lat, h.lon
        FROM hospitals h
        LEFT JOIN billing_metrics m ON m.facility_id = h.facility_id
        LEFT JOIN hospital_financials f ON f.facility_id = h.facility_id
        WHERE h.name LIKE ?
    """
    state = state_of_zip(zip_code)
    with get_db() as db:
        candidates = []
        if zip_code:
            candidates = [dict(r) for r in db.execute(base_query + " AND h.zip = ?", (pattern, zip_code)).fetchall()]
        if not candidates and state:
            candidates = [dict(r) for r in db.execute(base_query + " AND h.state = ?", (pattern, state)).fetchall()]
        elif not candidates:
            candidates = [dict(r) for r in db.execute(base_query, (pattern,)).fetchall()]
    # Many hospitals share a name, so without a state only a near-exact name counts.
    needed = config.HOSPITAL_MATCH_MIN if state else config.HOSPITAL_MATCH_MIN_NO_STATE

    if not candidates:
        return None

    norm_q = _norm_hospital_name(provider_name)
    from procedure_pages import _haversine_miles, get_zip_latlon  # imports this module
    here = get_zip_latlon(zip_code or "")
    best, best_score, best_rank = None, 0.0, None
    for c in candidates:
        score = SequenceMatcher(None, norm_q, _norm_hospital_name(c["name"])).ratio()
        lat, lon = c.pop("lat"), c.pop("lon")
        miles = _haversine_miles(*here, lat, lon) if here and lat is not None and lon is not None else None
        # Systems give many hospitals nearly the same name. One across the state has to be named almost exactly.
        if miles is not None and miles > config.HOSPITAL_MATCH_FAR_MILES and score < config.HOSPITAL_MATCH_FAR_MIN:
            continue
        rank = (round(score, 2), -(miles if miles is not None else 1e6))
        if (best_rank is None or rank > best_rank) and _same_own_words(norm_q, _norm_hospital_name(c["name"]), c.get("city")):
            best_score, best, best_rank = score, c, rank

    if best_score < needed:
        return None

    best["match_confidence"] = round(best_score, 2)
    return best


def get_bill_results(bill_id: int) -> dict | None:
    """Load a bill and its findings from the database."""
    with get_db() as db:
        bill = db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,)).fetchone()
        if not bill:
            return None

        line_items = db.execute(
            "SELECT * FROM line_items WHERE bill_id = ? ORDER BY id", (bill_id,)
        ).fetchall()

        findings = db.execute(
            "SELECT * FROM findings WHERE bill_id = ? ORDER BY "
            "CASE severity WHEN 'high' THEN 0 WHEN 'medium' THEN 1 ELSE 2 END",
            (bill_id,),
        ).fetchall()

    normalized_findings = []
    for row in findings:
        finding = dict(row)
        try:
            parsed = json.loads(finding.get("details") or "{}")
        except json.JSONDecodeError:
            parsed = {}
        finding["parsed_details"] = parsed
        finding["confidence"] = finding.get("confidence") or parsed.get("confidence")
        finding["rule_id"] = finding.get("rule_id") or parsed.get("rule_id")
        evidence = parsed.get("evidence") or {}
        if not finding.get("evidence_source"):
            finding["evidence_source"] = evidence.get("source")
        finding["estimated_patient_savings"] = parsed.get(
            "estimated_patient_savings", finding.get("potential_savings", 0)
        )
        normalized_findings.append(finding)

    li_dicts = [dict(li) for li in line_items]
    has_patient_data = any(li.get("patient_responsibility") is not None for li in li_dicts)
    has_insurance_data = any(li.get("insurance_paid") is not None for li in li_dicts)

    total_gross = sum(
        float(f.get("parsed_details", {}).get("gross_potential_savings") or f.get("potential_savings") or 0)
        for f in normalized_findings
    )

    bill_dict = dict(bill)
    hospital_match = find_hospital_match(
        bill_dict.get("provider_name"), bill_dict.get("zip_code")
    )

    return {
        "bill": bill_dict,
        "line_items": li_dicts,
        "findings": normalized_findings,
        "has_patient_data": has_patient_data,
        "has_insurance_data": has_insurance_data,
        "total_gross_potential_savings": round(total_gross, 2),
        "hospital_match": hospital_match,
    }


_stats_cache: dict = {}
_stats_cache_ts: float = 0.0


def get_stats() -> dict:
    """Get aggregate stats for the live counter, cached for STATS_CACHE_TTL_SECONDS."""
    global _stats_cache, _stats_cache_ts
    now = time.monotonic()
    use_cache = os.getenv("DB_PATH") != ":memory:"
    if use_cache and _stats_cache and (now - _stats_cache_ts) < config.STATS_CACHE_TTL_SECONDS:
        return _stats_cache

    with get_db() as db:
        row = db.execute(
            "SELECT COUNT(*) as bills_scanned, "
            "COALESCE(SUM(total_potential_savings), 0) as total_found, "
            "COALESCE(AVG(total_potential_savings), 0) as avg_savings, "
            "(SELECT COALESCE(SUM(actual_savings), 0) FROM dispute_outcomes) as realized_savings, "
            "(SELECT COUNT(*) FROM dispute_outcomes) as dispute_outcomes_count "
            "FROM bills WHERE total_findings > 0"
        ).fetchone()
    payload = dict(row)
    if use_cache:
        _stats_cache = payload
        _stats_cache_ts = now
    return payload


def get_effectiveness_metrics() -> dict:
    """
    Evaluate historical finding effectiveness using dispute outcomes.
    Precision here is a proxy: percentage of outcomes with realized savings.
    """
    with get_db() as db:
        overall = db.execute(
            "SELECT "
            "COUNT(DISTINCT d.id) AS outcomes, "
            "SUM(CASE WHEN COALESCE(d.actual_savings, d.original_patient_owes - d.final_patient_owes, 0) > 0 "
            "THEN 1 ELSE 0 END) AS successful_outcomes, "
            "COALESCE(AVG(CASE WHEN d.original_patient_owes > 0 "
            "THEN COALESCE(d.actual_savings, d.original_patient_owes - d.final_patient_owes, 0) / d.original_patient_owes "
            "END), 0) AS avg_recovery_rate "
            "FROM dispute_outcomes d"
        ).fetchone()

        by_type = db.execute(
            "SELECT f.finding_type, "
            "COUNT(DISTINCT d.id) AS outcomes, "
            "SUM(CASE WHEN COALESCE(d.actual_savings, d.original_patient_owes - d.final_patient_owes, 0) > 0 "
            "THEN 1 ELSE 0 END) AS successful_outcomes, "
            "COALESCE(AVG(CASE WHEN d.original_patient_owes > 0 "
            "THEN COALESCE(d.actual_savings, d.original_patient_owes - d.final_patient_owes, 0) / d.original_patient_owes "
            "END), 0) AS avg_recovery_rate "
            "FROM dispute_outcomes d "
            "JOIN findings f ON f.bill_id = d.bill_id "
            "GROUP BY f.finding_type "
            "ORDER BY outcomes DESC"
        ).fetchall()

    overall_dict = dict(overall)
    outcomes = int(overall_dict.get("outcomes") or 0)
    success = int(overall_dict.get("successful_outcomes") or 0)
    precision = (success / outcomes) if outcomes else 0.0
    overall_dict["precision_proxy"] = round(precision, 4)

    type_metrics = []
    for row in by_type:
        d = dict(row)
        o = int(d.get("outcomes") or 0)
        s = int(d.get("successful_outcomes") or 0)
        d["precision_proxy"] = round((s / o), 4) if o else 0.0
        type_metrics.append(d)

    return {"overall": overall_dict, "by_finding_type": type_metrics}
