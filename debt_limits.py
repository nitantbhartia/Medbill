"""Time limits to sue over medical debt: the one table every tool, letter and page uses.

Checked against the linked state law in December 2026, and each state again against its statute on December 21, 2026. "shortest" and "longest" differ when the
limit depends on the debt, usually on whether the patient signed a contract.
"payment_restarts" is None where we could not confirm the state's rule.
"""
from datetime import date

CHECKED_ON = "2026-12-15"

STATE_NAMES = {
    "AL": "Alabama",
    "AK": "Alaska",
    "AZ": "Arizona",
    "AR": "Arkansas",
    "CA": "California",
    "CO": "Colorado",
    "CT": "Connecticut",
    "DE": "Delaware",
    "FL": "Florida",
    "GA": "Georgia",
    "HI": "Hawaii",
    "ID": "Idaho",
    "IL": "Illinois",
    "IN": "Indiana",
    "IA": "Iowa",
    "KS": "Kansas",
    "KY": "Kentucky",
    "LA": "Louisiana",
    "ME": "Maine",
    "MD": "Maryland",
    "MA": "Massachusetts",
    "MI": "Michigan",
    "MN": "Minnesota",
    "MS": "Mississippi",
    "MO": "Missouri",
    "MT": "Montana",
    "NE": "Nebraska",
    "NV": "Nevada",
    "NH": "New Hampshire",
    "NJ": "New Jersey",
    "NM": "New Mexico",
    "NY": "New York",
    "NC": "North Carolina",
    "ND": "North Dakota",
    "OH": "Ohio",
    "OK": "Oklahoma",
    "OR": "Oregon",
    "PA": "Pennsylvania",
    "RI": "Rhode Island",
    "SC": "South Carolina",
    "SD": "South Dakota",
    "TN": "Tennessee",
    "TX": "Texas",
    "UT": "Utah",
    "VT": "Vermont",
    "VA": "Virginia",
    "WA": "Washington",
    "WV": "West Virginia",
    "WI": "Wisconsin",
    "WY": "Wyoming",
    "DC": "District of Columbia",
}

DEBT_LIMITS = {
    "AK": {"shortest": 3, "longest": 3, "payment_restarts": True,
           "law": "AS 09.10.053",
           "url": "https://www.akleg.gov/basis/statutes.asp?media=print&secStart=09.10.053&secEnd=09.10.053"},
    "AL": {"shortest": 3, "longest": 6, "payment_restarts": True,
           "law": "Ala. Code 6-2-37, 6-2-34",
           "url": "https://alaleg.gov/code-of-alabama?section=6-2-37",
           "note": "A payment made after the deadline does not bring the debt back."},
    "AR": {"shortest": 2, "longest": 2, "payment_restarts": True,
           "law": "Ark. Code 16-56-106",
           "url": "https://www.lexisnexis.com/hottopics/arcode/",
           "note": "This 2-year limit is for medical services. It runs from the service or your last partial payment, whichever is later. A separate loan or medical credit card may have a longer limit."},
    "AZ": {"shortest": 3, "longest": 6, "payment_restarts": None,
           "law": "A.R.S. 12-543, 12-548",
           "url": "https://www.azleg.gov/ars/12/00543.htm"},
    "CA": {"shortest": 4, "longest": 4, "payment_restarts": None,
           "law": "Code Civ. Proc. 337(a), 337(b), 339",
           "url": "https://california.public.law/codes/code_of_civil_procedure_section_337",
           "note": "It is 4 years for a signed contract and for a bill kept as an account, written or not, which is how most medical bills are kept. Only a purely spoken agreement has 2 years."},
    "CO": {"shortest": 3, "longest": 6, "payment_restarts": True,
           "law": "C.R.S. 13-80-101, 13-80-103.5",
           "url": "https://content.leg.colorado.gov/sites/default/files/images/olls/crs2024-title-13.pdf",
           "note": "It is 6 years when the bill is for a set amount, which covers many medical bills, and 3 years for other contract claims."},
    "CT": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "Conn. Gen. Stat. 52-576, 52-581",
           "url": "https://www.cga.ct.gov/current/pub/chap_926.htm",
           "note": "It is 6 years for an account or a written or implied contract, which covers medical bills for care already given. The 3-year limit for spoken agreements is for promises not yet carried out."},
    "DC": {"shortest": 3, "longest": 3, "payment_restarts": None,
           "law": "D.C. Code 12-301, 28-3814(l), 28-3814(o)",
           "url": "https://code.dccouncil.gov/us/dc/council/code/sections/12-301",
           "note": "A payment made after the deadline does not bring the debt back."},
    "DE": {"shortest": 3, "longest": 3, "payment_restarts": None,
           "law": "10 Del. C. 8106",
           "url": "https://delcode.delaware.gov/title10/c081/index.html"},
    "FL": {"shortest": 3, "longest": 5, "payment_restarts": True,
           "law": "Fla. Stat. 95.11",
           "url": "http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0000-0099/0095/Sections/0095.11.html",
           "note": "A licensed hospital or surgery center has 3 years, counted from the day it sends the bill to an outside collector, so the date of service alone cannot tell you if time is up. Other bills: 4 years without a signed contract, 5 years with one."},
    "GA": {"shortest": 4, "longest": 6, "payment_restarts": True,
           "law": "O.C.G.A. 9-3-25, 9-3-24",
           "url": "https://www.lexisnexis.com/hottopics/gacode/",
           "note": "We read these sections on a legal publisher's site, not a state site."},
    "HI": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "HRS 657-1",
           "url": "https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0657/HRS_0657-0001.htm"},
    "IA": {"shortest": 5, "longest": 10, "payment_restarts": None,
           "law": "Iowa Code 614.1",
           "url": "https://www.legis.iowa.gov/docs/code/614.1.pdf"},
    "ID": {"shortest": 4, "longest": 5, "payment_restarts": True,
           "law": "Idaho Code 5-217, 5-216",
           "url": "https://legislature.idaho.gov/statutesrules/idstat/title5/t5ch2/sect5-217/"},
    "IL": {"shortest": 5, "longest": 10, "payment_restarts": True,
           "law": "735 ILCS 5/13-205, 13-206",
           "url": "https://www.ilga.gov/documents/legislation/ilcs/documents/073500050K13-206.htm"},
    "IN": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "Ind. Code 34-11-2-7, 34-11-2-9",
           "url": "https://iga.in.gov/ic/2025/Title_34/Article_11/Chapter_2.pdf"},
    "KS": {"shortest": 3, "longest": 5, "payment_restarts": True,
           "law": "K.S.A. 60-512, 60-511",
           "url": "https://www.ksrevisor.org/statutes/chapters/ch60/060_005_0012.html"},
    "KY": {"shortest": 5, "longest": 10, "payment_restarts": None,
           "law": "KRS 413.120, 413.160",
           "url": "https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=43544"},
    "LA": {"shortest": 3, "longest": 10, "payment_restarts": None,
           "law": "La. Civ. Code 3494, 3499",
           "url": "https://www.legis.la.gov/legis/Law.aspx?d=110518"},
    "MA": {"shortest": 6, "longest": 6, "payment_restarts": True,
           "law": "M.G.L. c. 260, sec. 2",
           "url": "https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleV/Chapter260/Section2"},
    "MD": {"shortest": 3, "longest": 3, "payment_restarts": False,
           "law": "Cts. & Jud. Proc. 5-101",
           "url": "https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gcj&section=5-101&enactments=false"},
    "ME": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "14 M.R.S. 752",
           "url": "https://legislature.maine.gov/statutes/14/title14sec752.html"},
    "MI": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "MCL 600.5807",
           "url": "https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-5807"},
    "MN": {"shortest": 6, "longest": 6, "payment_restarts": True,
           "law": "Minn. Stat. 541.05, 541.053",
           "url": "https://www.revisor.mn.gov/statutes/cite/541.05",
           "note": "A payment made after the deadline does not bring the debt back."},
    "MO": {"shortest": 5, "longest": 10, "payment_restarts": True,
           "law": "Mo. Rev. Stat. 516.120, 516.110",
           "url": "https://revisor.mo.gov/main/OneSection.aspx?section=516.120"},
    "MS": {"shortest": 3, "longest": 3, "payment_restarts": None,
           "law": "Miss. Code 15-1-29, 15-1-49",
           "url": "https://www.lexisnexis.com/hottopics/mscode/",
           "note": "We read the state code on a copy, not a state site. A payment made after the deadline does not bring the debt back."},
    "MT": {"shortest": 5, "longest": 6, "payment_restarts": True,
           "law": "Mont. Code 27-2-202",
           "url": "https://archive.legmt.gov/bills/mca/title_0270/chapter_0020/part_0020/section_0020/0270-0020-0020-0020.html"},
    "NC": {"shortest": 3, "longest": 3, "payment_restarts": True,
           "law": "N.C.G.S. 1-52",
           "url": "https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_1/GS_1-52.html"},
    "ND": {"shortest": 6, "longest": 6, "payment_restarts": True,
           "law": "N.D.C.C. 28-01-16",
           "url": "https://ndlegis.gov/cencode/t28c01.pdf"},
    "NE": {"shortest": 4, "longest": 5, "payment_restarts": True,
           "law": "Neb. Rev. Stat. 25-206, 25-205",
           "url": "https://nebraskalegislature.gov/laws/statutes.php?statute=25-206"},
    "NH": {"shortest": 3, "longest": 3, "payment_restarts": None,
           "law": "RSA 508:4",
           "url": "https://gc.nh.gov/rsa/html/LII/508/508-4.htm"},
    "NJ": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "N.J.S.A. 2A:14-1",
           "url": "https://law.justia.com/codes/new-jersey/title-2a/section-2a-14-1/"},
    "NM": {"shortest": 4, "longest": 6, "payment_restarts": None,
           "law": "NMSA 37-1-4, 37-1-3",
           "url": "https://law.justia.com/codes/new-mexico/2021/chapter-37/article-1/section-37-1-4/",
           "note": "It is 4 years for an account or an unwritten agreement, and 6 years for a written contract."},
    "NV": {"shortest": 4, "longest": 6, "payment_restarts": True,
           "law": "NRS 11.2095, 11.190",
           "url": "https://www.leg.state.nv.us/nrs/nrs-011.html",
           "note": "Hospital bills have a 4-year limit. The clock pauses while an insurer decides on coverage or while you are making payments. Other signed contracts have 6 years. A payment made after the deadline does not bring the debt back."},
    "NY": {"shortest": 3, "longest": 6, "payment_restarts": None,
           "law": "CPLR 213-d",
           "url": "https://www.nysenate.gov/legislation/laws/CVP/213-D",
           "note": "Hospitals and licensed health professionals have 3 years from treatment. Other billers, such as an ambulance company, may have up to 6 years."},
    "OH": {"shortest": 6, "longest": 6, "payment_restarts": True,
           "law": "R.C. 2305.07(C)",
           "url": "https://codes.ohio.gov/ohio-revised-code/section-2305.07"},
    "OK": {"shortest": 3, "longest": 5, "payment_restarts": True,
           "law": "12 O.S. 95",
           "url": "https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=439150"},
    "OR": {"shortest": 6, "longest": 6, "payment_restarts": True,
           "law": "ORS 12.080",
           "url": "https://www.oregonlegislature.gov/bills_laws/ors/ors012.html"},
    "PA": {"shortest": 4, "longest": 4, "payment_restarts": None,
           "law": "42 Pa.C.S. 5525",
           "url": "https://www.palegis.us/WU01/LI/LI/CT/HTM/42/00.055.025.000..HTM"},
    "RI": {"shortest": 10, "longest": 10, "payment_restarts": None,
           "law": "R.I. Gen. Laws 9-1-13",
           "url": "https://webserver.rilegislature.gov/Statutes/TITLE9/9-1/9-1-13.htm"},
    "SC": {"shortest": 3, "longest": 3, "payment_restarts": True,
           "law": "S.C. Code 15-3-530",
           "url": "https://www.scstatehouse.gov/code/t15c003.php"},
    "SD": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "SDCL 15-2-13",
           "url": "https://sdlegislature.gov/Statutes/15-2-13"},
    "TN": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "Tenn. Code 28-3-109",
           "url": "https://www.lexisnexis.com/hottopics/tncode/"},
    "TX": {"shortest": 4, "longest": 4, "payment_restarts": None,
           "law": "Civ. Prac. & Rem. Code 16.004, 16.051; Fin. Code 392.307",
           "url": "https://statutes.capitol.texas.gov/?tab=1&code=CP&chapter=CP.16&artSec=16.004",
           "note": "A payment does not bring back an expired debt that a debt buyer is collecting."},
    "UT": {"shortest": 4, "longest": 6, "payment_restarts": True,
           "law": "Utah Code 78B-2-307, 78B-2-309",
           "url": "https://le.utah.gov/xcode/Title78B/Chapter2/C78B-2-S307_2023050320230503.html"},
    "VA": {"shortest": 3, "longest": 3, "payment_restarts": None,
           "law": "Va. Code 8.01-246",
           "url": "https://law.lis.virginia.gov/vacode/title8.01/chapter4/section8.01-246/",
           "note": "For medical bills, the clock runs from the due date on the final invoice, which can be later than the date of service."},
    "VT": {"shortest": 6, "longest": 6, "payment_restarts": True,
           "law": "12 V.S.A. 511",
           "url": "https://legislature.vermont.gov/statutes/section/12/023/00511"},
    "WA": {"shortest": 6, "longest": 6, "payment_restarts": True,
           "law": "RCW 4.16.040, 4.16.270",
           "url": "https://app.leg.wa.gov/rcw/default.aspx?cite=4.16.040",
           "note": "It is 6 years for a signed contract or an account a business keeps, which covers medical bills. A payment made after the deadline does not bring the debt back."},
    "WI": {"shortest": 6, "longest": 6, "payment_restarts": None,
           "law": "Wis. Stat. 893.43",
           "url": "https://docs.legis.wisconsin.gov/statutes/statutes/893/iv/43"},
    "WV": {"shortest": 5, "longest": 10, "payment_restarts": None,
           "law": "W. Va. Code 55-2-6",
           "url": "https://code.wvlegislature.gov/55-2-6/"},
    "WY": {"shortest": 8, "longest": 10, "payment_restarts": True,
           "law": "Wyo. Stat. 1-3-105",
           "url": "https://wyoleg.gov/statutes/compress/title01.pdf"},
}

# The clock can start after the date of service, so that date alone cannot show the time is up.
LATER_CLOCK_STATES = {"FL", "VA"}


# States where an ordinary hospital bill without a signed contract does not get the shortest limit.
ORDINARY_BILL_YEARS = {"CA": 4, "CO": 6, "CT": 6, "FL": 4, "WA": 6}


def ordinary_bill_years(state: str) -> int:
    """Limit for a hospital bill with no signed contract, the longer one where facts decide it."""
    return ORDINARY_BILL_YEARS.get(state, DEBT_LIMITS[state]["shortest"])


def years_label(state: str) -> str:
    limit = DEBT_LIMITS[state]
    if limit["shortest"] == limit["longest"]:
        return str(limit["longest"])
    return f"{limit['shortest']} to {limit['longest']}"


def describe_limit(state: str) -> str:
    """Plain-language limit, including what it depends on."""
    limit = DEBT_LIMITS[state]
    name = "the District of Columbia" if state == "DC" else STATE_NAMES[state]
    text = f"In {name}, the time limit to sue over medical debt is {years_label(state)} years."
    if limit.get("note"):
        return f"{text} {limit['note']}"
    if limit["shortest"] != limit["longest"]:
        return (f"{text} It is usually {limit['shortest']} years without a signed contract "
                f"and {limit['longest']} years with one.")
    return text


def describe_payment_rule(state: str) -> str:
    name = "the District of Columbia" if state == "DC" else STATE_NAMES[state]
    rule = DEBT_LIMITS[state]["payment_restarts"]
    if rule is None:
        return f"We could not confirm whether a payment restarts the clock in {name}. To be safe, assume it could."
    if rule:
        return f"In {name}, a payment made before the time limit runs out can restart the clock."
    return f"In {name}, a later payment does not restart the clock on a consumer debt."


def add_years(start: date, years: int) -> date:
    try:
        return start.replace(year=start.year + years)
    except ValueError:  # February 29
        return start.replace(year=start.year + years, day=28)


def limit_status(state: str, start: date, today: date | None = None) -> str:
    """Return "past" only when every limit that could apply has run out."""
    today = today or date.today()
    limit = DEBT_LIMITS[state]
    if today < add_years(start, limit["shortest"]):
        return "within"
    if state in LATER_CLOCK_STATES or today < add_years(start, limit["longest"]):
        return "depends"
    return "past"
