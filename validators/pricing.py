from datetime import datetime

from db import get_db
import config
from validators.geo import get_medicare_locality as _geo_medicare_locality, extract_zip


def get_medicare_rate(cpt_code: str, locality: str = "0000000", date_of_service: str | None = None) -> float | None:
    """
    Look up the Medicare facility rate for a CPT code and locality.
    If date_of_service is provided, match rates by that year first.
    """
    target_year = None
    if date_of_service:
        try:
            target_year = datetime.strptime(date_of_service, "%Y-%m-%d").year
        except ValueError:
            pass

    with get_db() as db:
        # Try exact locality + year match
        if target_year:
            row = db.execute(
                "SELECT facility_rate FROM medicare_rates "
                "WHERE cpt_code = ? AND locality = ? AND effective_year = ?",
                (cpt_code, locality, target_year),
            ).fetchone()
            if row and row["facility_rate"]:
                return row["facility_rate"]

        # Try exact locality, most recent year
        row = db.execute(
            "SELECT facility_rate FROM medicare_rates "
            "WHERE cpt_code = ? AND locality = ? "
            "ORDER BY effective_year DESC LIMIT 1",
            (cpt_code, locality),
        ).fetchone()
        if row and row["facility_rate"]:
            return row["facility_rate"]

        # Fall back to any locality, match year if available
        if target_year:
            row = db.execute(
                "SELECT facility_rate FROM medicare_rates "
                "WHERE cpt_code = ? AND effective_year = ? AND facility_rate IS NOT NULL "
                "LIMIT 1",
                (cpt_code, target_year),
            ).fetchone()
            if row and row["facility_rate"]:
                return row["facility_rate"]

        # Final fallback: any locality, most recent year
        row = db.execute(
            "SELECT facility_rate FROM medicare_rates "
            "WHERE cpt_code = ? AND facility_rate IS NOT NULL "
            "ORDER BY effective_year DESC LIMIT 1",
            (cpt_code,),
        ).fetchone()
        return row["facility_rate"] if row else None


def get_medicare_locality(zip_code: str, provider_address: str | None = None) -> str:
    """Resolve Medicare pricing locality using ZIP-driven mapping first."""
    return _geo_medicare_locality(zip_code, provider_address)


def validate_geo_match(user_zip: str, provider_address: str | None) -> str | None:
    """
    Check if the user's zip code and provider address are in different areas.
    Returns a warning string if mismatch, else None.
    """
    if not provider_address or not user_zip:
        return None

    provider_zip = extract_zip(provider_address)
    if not provider_zip:
        return None

    if provider_zip[:3] == user_zip[:3]:
        return None  # same 3-digit prefix = same metro area

    return (
        f"Your zip code ({user_zip}) and the provider's address appear to be "
        f"in different areas. Medicare rates vary by location — make sure "
        f"your zip code is correct for the most accurate comparison."
    )


def get_opps_rate(cpt_code: str, date_of_service: str | None = None) -> float | None:
    """Look up the Medicare OPPS (hospital outpatient) rate for a CPT code."""
    target_year = None
    if date_of_service:
        try:
            target_year = datetime.strptime(date_of_service, "%Y-%m-%d").year
        except ValueError:
            pass

    with get_db() as db:
        if target_year:
            row = db.execute(
                "SELECT national_payment_rate FROM hospital_opps_rates "
                "WHERE cpt_code = ? AND effective_year = ?",
                (cpt_code, target_year),
            ).fetchone()
            if row and row["national_payment_rate"]:
                return row["national_payment_rate"]

        row = db.execute(
            "SELECT national_payment_rate FROM hospital_opps_rates "
            "WHERE cpt_code = ? AND national_payment_rate IS NOT NULL "
            "ORDER BY effective_year DESC LIMIT 1",
            (cpt_code,),
        ).fetchone()
        return row["national_payment_rate"] if row else None


def medicare_total(cpt_code: str, locality: str = "0000000", date_of_service: str | None = None) -> dict | None:
    """The most Medicare pays for one unit: {"doctor", "hospital", "total"}. A hospital line is mostly the facility charge,
    so when Medicare has a hospital outpatient (OPPS) rate for the code it is added to the physician fee; the physician
    fee alone would overstate a markup several-fold. With no hospital rate, the doctor's office fee may be the higher one."""
    doctor = get_medicare_rate(cpt_code, locality, date_of_service)
    if not doctor:
        return None
    hospital = get_opps_rate(cpt_code, date_of_service) or 0
    if not hospital:
        doctor = max(doctor, get_office_rate(cpt_code, locality) or 0)
    return {"doctor": doctor, "hospital": hospital, "total": doctor + hospital}


def get_office_rate(cpt_code: str, locality: str) -> float | None:
    """Medicare's fee when the same service is given in a doctor's office, which pays for the room and staff too."""
    with get_db() as db:
        row = db.execute("SELECT non_facility_rate AS rate FROM medicare_rates WHERE cpt_code = ? AND non_facility_rate > 0 "
                         "ORDER BY locality = ? DESC, effective_year DESC LIMIT 1", (cpt_code, locality)).fetchone()
    return row["rate"] if row else None


def units_of(item: dict) -> int:
    """How many units the line's amount covers. Medicare's rates are for one."""
    try:
        return max(1, int(float(item.get("quantity") or 1)))
    except (TypeError, ValueError):
        return 1


def check_pricing(
    item: dict,
    locality: str,
    markup_threshold: float | None = None,
    high_markup_threshold: float | None = None,
) -> dict | None:
    """Compare a line item's charge against Medicare rates."""
    if not item.get("cpt_code") or not item.get("charged_amount"):
        return None

    units = units_of(item)
    rates = medicare_total(item["cpt_code"], locality, item.get("date_of_service"))
    if not rates:
        return None
    medicare_rate, opps_rate = rates["doctor"] * units, rates["hospital"] * units
    benchmark = medicare_rate + opps_rate

    markup = item["charged_amount"] / benchmark

    markup_threshold = (
        config.MEDICARE_MARKUP_THRESHOLD if markup_threshold is None else markup_threshold
    )
    high_markup_threshold = (
        config.HIGH_MARKUP_THRESHOLD if high_markup_threshold is None else high_markup_threshold
    )

    if markup > high_markup_threshold:
        severity = "high"
    elif markup > markup_threshold:
        severity = "medium"
    else:
        return None

    savings = item["charged_amount"] - (benchmark * markup_threshold)

    patient_resp = item.get("patient_responsibility")
    description = item.get("description") or "this service"
    if units > 1:
        description = f"{units} units of {description}"
    paid_for = (
        f"${benchmark:,.2f} in total (${medicare_rate:,.2f} to the doctor and ${opps_rate:,.2f} to the hospital)"
        if opps_rate else f"${medicare_rate:,.2f}"
    )

    if patient_resp is not None:
        # Most bills give one amount owed. Split over the lines it's our estimate, so it isn't said as a fact.
        share = (f"About ${patient_resp:,.0f} of what you owe is for {description}, " if item.get("_patient_resp_prorated")
                 else f"You owe ${patient_resp:,.2f} for {description}, ")
        message = (
            f"{share}"
            f"but the total charge of ${item['charged_amount']:,.2f} is "
            f"{markup:.1f}× what Medicare pays: {paid_for}. "
            f"A high price can raise your share."
        )
    else:
        message = (
            f"You were charged ${item['charged_amount']:,.2f} for {description}. "
            f"Medicare pays {paid_for} for this in your area. "
            f"That's {markup:.1f}× Medicare."
        )

    result = {
        "type": "price_markup",
        "severity": severity,
        "line_item": item,
        "charged": item["charged_amount"],
        "medicare_rate": round(benchmark, 2),
        "physician_rate": medicare_rate,
        "units": units,
        "markup_multiple": round(markup, 1),
        "potential_savings": max(0, round(savings, 2)),
        "message": message,
    }
    if patient_resp is not None:
        result["patient_responsibility"] = patient_resp
    if opps_rate:
        result["opps_rate"] = opps_rate
        result["total_medicare"] = round(benchmark, 2)

    return result
