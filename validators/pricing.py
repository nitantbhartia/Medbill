import config
import local_rates
import scan_dates
from db import get_db
from validators.geo import get_medicare_locality as _geo_medicare_locality, extract_zip


def years_for(date_of_service: str | None) -> tuple[int, int]:
    """(the year wanted, the newest year allowed) for a charge. No readable date means config.MEDICARE_PFS_YEAR, so
    loading next year's rates early never changes an undated charge, a page or a lookup. A dated charge is never
    compared with a later year's rates, except that one from before our first year gets that first year."""
    found = scan_dates.parse(date_of_service)
    wanted = found.year if found else config.MEDICARE_PFS_YEAR
    return wanted, max(wanted, config.MEDICARE_PFS_YEAR)


def medicare_year(date_of_service: str | None = None) -> int | None:
    """The year of the loaded fee schedule that a charge on this date is compared with."""
    wanted, newest = years_for(date_of_service)
    with get_db() as db:
        row = db.execute("SELECT effective_year FROM medicare_rates WHERE effective_year <= ? "
                         "ORDER BY ABS(effective_year - ?) LIMIT 1", (newest, wanted)).fetchone()
    return row["effective_year"] if row else None


def _doctor_rate(column: str, cpt_code: str, locality: str, date_of_service: str | None) -> tuple[float, int, bool] | None:
    """(rate, its year, whether it is this locality's own): the closest year to the service, then this locality's rate
    before the national one."""
    wanted, newest = years_for(date_of_service)
    with get_db() as db:
        row = db.execute(
            f"SELECT {column} AS rate, effective_year, locality FROM medicare_rates "
            f"WHERE cpt_code = ? AND effective_year <= ? AND {column} IS NOT NULL "
            "ORDER BY ABS(effective_year - ?), locality = ? DESC, locality LIMIT 1",
            (cpt_code, newest, wanted, locality),
        ).fetchone()
    if not row:
        return None
    if row["locality"] != local_rates.NATIONAL:
        return row["rate"], row["effective_year"], row["locality"] == locality
    setting = "office" if column == "non_facility_rate" else "facility"
    local = local_rates.doctor_rate(cpt_code, locality, row["effective_year"], setting, row["rate"])
    return local or row["rate"], row["effective_year"], bool(local)


def get_medicare_rate(cpt_code: str, locality: str = "0000000", date_of_service: str | None = None) -> float | None:
    """The Medicare facility rate for a code, from the fee schedule of the year of service."""
    found = _doctor_rate("facility_rate", cpt_code, locality, date_of_service)
    return found[0] if found else None


def is_local_rate(cpt_code: str, locality: str, date_of_service: str | None = None) -> bool:
    """Whether get_medicare_rate's answer is this locality's own. Lab tests, and places we can't price, get the national rate."""
    found = _doctor_rate("facility_rate", cpt_code, locality, date_of_service)
    return bool(found and found[2])


def get_medicare_locality(zip_code: str, provider_address: str | None = None, hospital_zip: str | None = None) -> str:
    """Resolve Medicare pricing locality using ZIP-driven mapping first."""
    return _geo_medicare_locality(zip_code, provider_address, hospital_zip)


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
    """The Medicare OPPS (hospital outpatient) rate for a code, from the list of the year of service. A code missing from
    that year's list has no separate hospital payment, so an older year's rate is not used in its place."""
    wanted, newest = years_for(date_of_service)
    with get_db() as db:
        row = db.execute(
            "SELECT national_payment_rate FROM hospital_opps_rates WHERE cpt_code = ? AND effective_year = "
            "(SELECT effective_year FROM hospital_opps_rates WHERE effective_year <= ? ORDER BY ABS(effective_year - ?) LIMIT 1)",
            (cpt_code, newest, wanted),
        ).fetchone()
    return row["national_payment_rate"] if row else None


def medicare_total(cpt_code: str, locality: str = "0000000", date_of_service: str | None = None) -> dict | None:
    """The most Medicare pays for one unit: {"doctor", "hospital", "total", "year"}. A hospital line is mostly the facility
    charge, so when Medicare has a hospital outpatient (OPPS) rate for the code it is added to the physician fee; the
    physician fee alone would overstate a markup several-fold. With no hospital rate, the doctor's office fee may be the
    higher one. Both parts come from the same year. Only the doctor's part can be local (see is_local_rate): the hospital
    part is always the national rate, before Medicare's wage adjustment for each hospital."""
    found = _doctor_rate("facility_rate", cpt_code, locality, date_of_service)
    if not found or not found[0]:
        return None
    doctor, year, _ = found
    same_year = f"{year}-01-01"
    hospital = get_opps_rate(cpt_code, same_year) or 0
    if not hospital:
        doctor = max(doctor, get_office_rate(cpt_code, locality, same_year) or 0)
    return {"doctor": doctor, "hospital": hospital, "total": doctor + hospital, "year": year}


def get_office_rate(cpt_code: str, locality: str, date_of_service: str | None = None) -> float | None:
    """Medicare's fee when the same service is given in a doctor's office, which pays for the room and staff too."""
    found = _doctor_rate("non_facility_rate", cpt_code, locality, date_of_service)
    return found[0] or None if found else None


def units_of(item: dict) -> int:
    """How many units the line's amount covers. Medicare's rates are for one."""
    try:
        return max(1, int(float(item.get("quantity") or 1)))
    except (TypeError, ValueError):
        return 1


def _medicare_pays(doctor: float, hospital: float, local: bool, zip_code: str | None) -> str:
    """What Medicare pays, saying which part is a local rate and which is national."""
    here = f"in your area (ZIP {zip_code})" if zip_code else "in your area"
    if not hospital:
        return f"${doctor:,.2f} for this {here}" if local else f"${doctor:,.2f} for this (national rate)"
    if local:
        return f"${doctor + hospital:,.2f} in total for this (${doctor:,.2f} to the doctor {here}, and ${hospital:,.2f} to the hospital at the national rate)"
    return f"${doctor + hospital:,.2f} in total for this (national rates: ${doctor:,.2f} to the doctor and ${hospital:,.2f} to the hospital)"


def check_pricing(
    item: dict,
    locality: str,
    markup_threshold: float | None = None,
    high_markup_threshold: float | None = None,
    zip_code: str | None = None,
) -> dict | None:
    """Compare a line item's charge against Medicare rates. zip_code is the one the locality came from, to name it."""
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
    local = is_local_rate(item["cpt_code"], locality, item.get("date_of_service"))
    paid_for = _medicare_pays(medicare_rate, opps_rate, local, zip_code)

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
            f"Medicare pays {paid_for}. "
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
        "rate_year": rates.get("year"),
        "local_doctor_rate": local,
        "rate_zip": zip_code if local else None,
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
