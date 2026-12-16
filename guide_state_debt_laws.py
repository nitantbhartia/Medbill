"""Programmatic state-level medical debt law guides.

One guide per state covering: statute of limitations, wage garnishment caps,
property exemptions, charity care requirements, and notable state laws.
"""
from guides import register

# (state, sol, sol_note, citation, sol_url, garnishment, garnishment_url, notable_laws_html, credit_rule, credit_url)
_STATE_DATA = [
    ("California", "4-year",
     "The 4-year limit covers written contracts and running book accounts. Agreements that are not in writing get 2 years.",
     "Cal. Code Civ. Proc. § 337",
     "https://california.public.law/codes/code_of_civil_procedure_section_337",
     "A creditor can take the smaller of 20% of take-home pay or 40% of the amount over 48 times the state or local minimum wage",
     "https://california.public.law/codes/code_of_civil_procedure_section_706.050",
     "Hospitals must have charity care or discount policies for uninsured patients and patients with high medical costs at or below <a href=\"https://california.public.law/codes/health_and_safety_code_section_127405\" target=\"_blank\" rel=\"noopener\">400% of the federal poverty level</a>. A hospital <a href=\"https://california.public.law/codes/health_and_safety_code_section_127425\" target=\"_blank\" rel=\"noopener\">cannot sue until 180 days</a> after the first bill.",
     "Medical debt cannot be reported to credit bureaus. A provider that knowingly reports it loses the right to collect it (Civil Code 1785.27).",
     "https://california.public.law/codes/civil_code_section_1785.27"),
    ("Texas", "4-year",
     "The limit is the same with or without a written contract.",
     "Tex. Civ. Prac. & Rem. Code § 16.004",
     "https://statutes.capitol.texas.gov/?tab=1&code=CP&chapter=CP.16&artSec=16.004",
     "Current wages cannot be garnished for medical debt",
     "https://texas.public.law/statutes/tex._prop._code_section_42.001",
     "Texas protects <a href=\"https://texas.public.law/statutes/tex._prop._code_section_42.001\" target=\"_blank\" rel=\"noopener\">current wages</a> and <a href=\"https://texas.public.law/statutes/tex._prop._code_section_41.002\" target=\"_blank\" rel=\"noopener\">a home on up to 10 acres in a city, or up to 200 acres for a rural family</a>. Nonprofit hospitals must <a href=\"https://texas.public.law/statutes/tex._health_and_safety_code_section_311.045\" target=\"_blank\" rel=\"noopener\">provide charity care and other community benefits</a>, but the state sets no income limit for free care.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("New York", "3-year",
     "It runs from the date of treatment and covers lawsuits by hospitals and licensed health professionals. It has applied since 2020.",
     "NY CPLR § 213-d",
     "https://www.nysenate.gov/legislation/laws/CVP/213-D",
     "Wages cannot be garnished to collect a medical debt judgment won by a hospital or licensed health professional",
     "https://newyork.public.law/laws/n.y._civil_practice_law_and_rules_section_5231",
     "Hospitals must <a href=\"https://newyork.public.law/laws/n.y._public_health_law_section_2807-k\" target=\"_blank\" rel=\"noopener\">waive all charges</a> for eligible patients below 200% of the federal poverty level and discount bills up to 400%. Interest on a hospital payment plan cannot exceed 2%.",
     "Hospitals, licensed health professionals and ambulance services cannot report medical debt to credit bureaus (Public Health Law 4926).",
     "https://newyork.public.law/laws/n.y._public_health_law_section_4926"),
    ("Florida", "3-year",
     "For hospitals and other licensed facilities, the 3 years start when the bill is sent to an outside collector. Other bills get 5 years with a written contract, or 4 without one.",
     "Fla. Stat. § 95.11",
     "http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0000-0099/0095/Sections/0095.11.html",
     "A head of family keeps all take-home pay up to $750 a week, and any pay above that unless they agreed otherwise in writing",
     "http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0222/Sections/0222.11.html",
     "The head-of-family rule is Florida's main protection, and you have to claim it. Florida <a href=\"https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/\" target=\"_blank\" rel=\"noopener\">has not expanded Medicaid</a>, so hospital charity care matters more for low-income adults.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Illinois", "10-year",
     "The 10-year limit covers written contracts. Unwritten agreements get 5 years.",
     "735 ILCS 5/13-206",
     "https://www.ilga.gov/documents/legislation/ilcs/documents/073500050K13-206.htm",
     "A creditor can take the smaller of 15% of gross pay or the take-home pay over 45 times the minimum wage",
     "https://www.ilga.gov/documents/legislation/ilcs/documents/073500050K12-803.htm",
     "Under the <a href=\"https://www.ilga.gov/documents/legislation/ilcs/documents/021000890K10.htm\" target=\"_blank\" rel=\"noopener\">Hospital Uninsured Patient Discount Act</a>, most hospitals must give free care to uninsured patients at or below 200% of the federal poverty level and discounts up to 600%. Rural hospitals have lower limits.",
     "Credit bureaus cannot include medical debt in a credit report (815 ILCS 505/2EEEE, since January 1, 2025).",
     "https://www.ilga.gov/documents/legislation/ilcs/documents/081505050K2EEEE.htm"),
    ("Pennsylvania", "4-year",
     "The limit is the same with or without a written contract.",
     "42 Pa. C.S. § 5525",
     "https://www.palegis.us/WU01/LI/LI/CT/HTM/42/00.055.025.000..HTM",
     "Wages are exempt from garnishment, with a short list of exceptions. Medical debt is not on the list",
     "https://www.palegis.us/WU01/LI/LI/CT/HTM/42/00.081.027.000..HTM",
     "Pennsylvania <a href=\"https://www.palegis.us/WU01/LI/LI/CT/HTM/42/00.081.027.000..HTM\" target=\"_blank\" rel=\"noopener\">protects wages</a> while your employer still holds them. A creditor with a judgment can still go after other property, such as money in a bank account.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Ohio", "6-year",
     "It covers consumer debts whether or not they are in writing.",
     "Ohio Rev. Code § 2305.07",
     "https://codes.ohio.gov/ohio-revised-code/section-2305.07",
     "The greater of 75% of take-home pay or 30 times the federal minimum wage each week is protected",
     "https://codes.ohio.gov/ohio-revised-code/section-2329.66",
     "Hospitals in the state's care assurance program must give <a href=\"https://codes.ohio.gov/ohio-revised-code/section-5168.14\" target=\"_blank\" rel=\"noopener\">free basic, medically necessary hospital care</a> to residents at or below the federal poverty line who are not on Medicaid.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Georgia", "6-year",
     "The 6-year limit covers written contracts. Open accounts get 4 years.",
     "O.C.G.A. § 9-3-24",
     "https://www.lexisnexis.com/hottopics/gacode/",
     "A creditor can take the smaller of 25% of take-home pay or the amount over $217.50 a week",
     "https://www.lexisnexis.com/hottopics/gacode/",
     "Georgia <a href=\"https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/\" target=\"_blank\" rel=\"noopener\">has not fully expanded Medicaid</a>. Nonprofit hospitals must still have a <a href=\"https://www.law.cornell.edu/cfr/text/26/1.501(r)-4\" target=\"_blank\" rel=\"noopener\">written financial assistance policy</a> under federal law.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("North Carolina", "3-year",
     "The limit is the same with or without a written contract.",
     "N.C. Gen. Stat. § 1-52",
     "https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_1/GS_1-52.html",
     "A court cannot apply pay earned in the last 60 days to a judgment if you show your family needs it",
     "https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_1/GS_1-362.html",
     "The <a href=\"https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_1/GS_1-362.html\" target=\"_blank\" rel=\"noopener\">60-day wage rule</a> is not automatic: you must file an affidavit saying the pay is needed to support your family. North Carolina <a href=\"https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/\" target=\"_blank\" rel=\"noopener\">expanded Medicaid in December 2023</a>.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Michigan", "6-year",
     "The limit is the same with or without a written contract.",
     "MCL § 600.5807",
     "https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-5807",
     "The federal cap applies: the smaller of 25% of take-home pay or the amount over 30 times the federal minimum wage each week",
     "https://www.law.cornell.edu/uscode/text/15/1673",
     "Michigan <a href=\"https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/\" target=\"_blank\" rel=\"noopener\">expanded Medicaid</a>. Nonprofit hospitals must have a <a href=\"https://www.law.cornell.edu/cfr/text/26/1.501(r)-4\" target=\"_blank\" rel=\"noopener\">written financial assistance policy</a> under federal law.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("New Jersey", "6-year",
     "The limit is the same with or without a written contract.",
     "N.J.S.A. § 2A:14-1",
     "https://www.njleg.state.nj.us/legislative-downloads?downloadType=Statutes",
     "Wages cannot be garnished for medical debt if your income is below 600% of the federal poverty level",
     "https://pub.njleg.gov/bills/2024/PL24/48_.PDF",
     "A 2024 law <a href=\"https://pub.njleg.gov/bills/2024/PL24/48_.PDF\" target=\"_blank\" rel=\"noopener\">caps medical debt interest at 3%</a>. State law also makes people at or below <a href=\"https://www.njleg.state.nj.us/legislative-downloads?downloadType=Statutes\" target=\"_blank\" rel=\"noopener\">300% of the federal poverty level</a> eligible for free or reduced-charge hospital care (N.J.S.A. 26:2H-18.60).",
     "Medical providers and collectors cannot report medical debt to credit bureaus for care received after the 2024 law took effect (P.L.2024, c.48).",
     "https://pub.njleg.gov/bills/2024/PL24/48_.PDF"),
    ("Virginia", "3-year",
     "For medical debt, it runs from the due date on the final invoice, or from the day a payment plan is broken.",
     "Va. Code § 8.01-246",
     "https://law.lis.virginia.gov/vacode/title8.01/chapter4/section8.01-246/",
     "A creditor can take the smaller of 25% of take-home pay or the amount over 40 times the minimum wage each week",
     "https://law.lis.virginia.gov/vacode/title34/chapter4/section34-29/",
     "Virginia <a href=\"https://law.lis.virginia.gov/vacode/title59.1/section59.1-612/\" target=\"_blank\" rel=\"noopener\">caps medical debt interest at 3%</a>, with none until 90 days after the final invoice is due, when a large health facility or debt buyer is collecting. Medical creditors cannot foreclose on your home, or garnish your wages if you qualify for financial assistance.",
     "Health care facilities, ambulance services and their collectors cannot report medical debt to credit bureaus (Va. Code 59.1-444.4).",
     "https://law.lis.virginia.gov/vacode/title59.1/chapter35/section59.1-444.4/"),
    ("Washington", "6-year",
     "It covers written contracts and accounts receivable. Other unwritten agreements get 3 years.",
     "RCW § 4.16.040",
     "https://app.leg.wa.gov/rcw/default.aspx?cite=4.16.040",
     "For consumer debt, the greater of 80% of take-home pay or 35 times the state minimum wage is protected",
     "https://app.leg.wa.gov/rcw/default.aspx?cite=6.27.150",
     "Large hospitals must give <a href=\"https://app.leg.wa.gov/rcw/default.aspx?cite=70.170.060\" target=\"_blank\" rel=\"noopener\">free care at or below 300% of the federal poverty level</a> and discounts up to 400%. Other hospitals must give free care up to 200% and discounts up to 300%.",
     "Hospitals, health care providers and collectors cannot report medical debt to credit bureaus (2025 law, since July 27, 2025).",
     "https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bills/Session%20Laws/Senate/5480-S.SL.pdf"),
    ("Arizona", "6-year",
     "The 6-year limit covers written contracts. Open accounts and oral agreements get 3 years.",
     "A.R.S. § 12-548",
     "https://www.azleg.gov/ars/12/00543.htm",
     "A creditor can take the smaller of 10% of take-home pay or the amount over 60 times the minimum wage",
     "https://www.azleg.gov/ars/33/01131.htm",
     "Arizona caps <a href=\"https://www.azleg.gov/ars/44/01201.htm\" target=\"_blank\" rel=\"noopener\">interest on medical debt</a> at 3% a year or less, including on court judgments.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Massachusetts", "6-year",
     "The limit is the same with or without a written contract.",
     "M.G.L. c. 260 § 2",
     "https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleV/Chapter260/Section2",
     "The greater of 85% of gross pay or 50 times the minimum wage each week is protected",
     "https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleIV/Chapter246/Section28",
     "The <a href=\"https://www.law.cornell.edu/regulations/massachusetts/101-CMR-613-04\" target=\"_blank\" rel=\"noopener\">Health Safety Net</a> pays hospitals and health centers for care to residents with income up to 300% of the federal poverty level. People above 150% may owe a deductible.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Tennessee", "6-year",
     "The limit is the same with or without a written contract.",
     "Tenn. Code Ann. § 28-3-109",
     "https://www.lexisnexis.com/hottopics/tncode/",
     "A creditor can take the smaller of 25% of take-home pay or the amount over 30 times the federal minimum wage each week",
     "https://www.lexisnexis.com/hottopics/tncode/",
     "Tennessee <a href=\"https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/\" target=\"_blank\" rel=\"noopener\">has not expanded Medicaid</a>. Nonprofit hospitals must still have a <a href=\"https://www.law.cornell.edu/cfr/text/26/1.501(r)-4\" target=\"_blank\" rel=\"noopener\">written financial assistance policy</a> under federal law.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Indiana", "6-year",
     "The limit is the same for accounts, unwritten contracts and written contracts to pay money.",
     "Ind. Code § 34-11-2-9",
     "https://iga.in.gov/ic/2025/Title_34/Article_11/Chapter_2.pdf",
     "A creditor can take the smaller of 25% of take-home pay or the amount over 30 times the federal minimum wage. A judge can lower it to 10% for good cause",
     "https://iga.in.gov/ic/2025/Title_24/Article_4.5/Chapter_5.pdf",
     "Hospitals must <a href=\"https://iga.in.gov/laws/2026/ic/titles/16#16-21-9.5-3\" target=\"_blank\" rel=\"noopener\">tell patients about payment assistance in writing</a> and try to notify them before sending a bill to collections.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Missouri", "10-year",
     "The 10-year limit covers written promises to pay money. Other contracts get 5 years.",
     "Mo. Rev. Stat. § 516.110",
     "https://revisor.mo.gov/main/OneSection.aspx?section=516.120",
     "A creditor can take the smaller of 25% of take-home pay or the amount over 30 times the federal minimum wage, and 10% for a head of family who lives in Missouri",
     "https://revisor.mo.gov/main/OneSection.aspx?section=525.030",
     "The <a href=\"https://revisor.mo.gov/main/OneSection.aspx?section=525.030\" target=\"_blank\" rel=\"noopener\">10% cap for heads of family</a> is Missouri's main extra protection for wages. Missouri has also <a href=\"https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/\" target=\"_blank\" rel=\"noopener\">expanded Medicaid</a>.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Maryland", "3-year",
     "The limit is the same with or without a written contract.",
     "Md. Code, Cts. & Jud. Proc. § 5-101",
     "https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gcj&section=5-101&enactments=false",
     "The greater of 75% of take-home pay or 30 times the state minimum wage each week is protected. A hospital cannot garnish the wages of a patient who qualifies for free or reduced-cost care",
     "https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gcl&section=15-601.1&enactments=false",
     "Hospitals must give <a href=\"https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ghg&amp;section=19-214.1&amp;enactments=false\" target=\"_blank\" rel=\"noopener\">free care at or below 200% of the federal poverty level</a> and reduced-cost care above that, up to 500% in a financial hardship. A hospital <a href=\"https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ghg&amp;section=19-214.2&amp;enactments=false\" target=\"_blank\" rel=\"noopener\">cannot sue within 240 days, sue over $500 or less</a>, or put a lien on your main home.",
     "Hospitals and other health care providers cannot report medical debt to credit bureaus, and the bureaus cannot list it (2025 law, since October 1, 2025).",
     "https://mgaleg.maryland.gov/mgawebsite/Legislation/Details/hb1020?ys=2025RS"),
    ("Wisconsin", "6-year",
     "It covers contracts, including bills for professional services.",
     "Wis. Stat. § 893.43",
     "https://docs.legis.wisconsin.gov/statutes/statutes/893/iv/43",
     "80% of take-home pay is protected. All of it is protected if your household is below the poverty line or gets need-based aid",
     "https://docs.legis.wisconsin.gov/statutes/statutes/812/ii/34",
     "The <a href=\"https://docs.legis.wisconsin.gov/statutes/statutes/812/ii/34\" target=\"_blank\" rel=\"noopener\">full wage protection</a> for low-income households is one of the stronger ones in the country.",
     "Federal law sets no ban, so the credit bureaus' own rules apply.",
     ""),
    ("Colorado", "6-year",
     "The 6-year limit covers a fixed amount owed. Other contract claims get 3 years.",
     "Colo. Rev. Stat. § 13-80-103.5",
     "https://content.leg.colorado.gov/sites/default/files/images/olls/crs2024-title-13.pdf",
     "A creditor can take the smaller of 20% of take-home pay or the amount over 40 times the minimum wage",
     "https://content.leg.colorado.gov/sites/default/files/images/olls/crs2024-title-13.pdf",
     "Patients with income up to <a href=\"https://colorado.public.law/statutes/crs_25.5-3-501\" target=\"_blank\" rel=\"noopener\">250% of the federal poverty level</a> can get <a href=\"https://colorado.public.law/statutes/crs_25.5-3-503\" target=\"_blank\" rel=\"noopener\">discounted hospital care</a>, with monthly payments capped at 4% of income for the hospital bill and the balance cleared after 36 months. Medical debt interest is <a href=\"https://leg.colorado.gov/bills/sb23-093\" target=\"_blank\" rel=\"noopener\">capped at 3%</a>.",
     "Credit bureaus cannot include medical debt in a credit report (HB 23-1126, 2023).",
     "https://leg.colorado.gov/bills/hb23-1126"),
    ("Minnesota", "6-year",
     "The limit is the same with or without a written contract.",
     "Minn. Stat. § 541.05",
     "https://www.revisor.mn.gov/statutes/cite/541.05",
     "At most 25% of take-home pay, dropping to 15% or 10% at lower incomes. Pay under 40 times the minimum wage is protected",
     "https://www.revisor.mn.gov/statutes/cite/571.922",
     "Hospitals must <a href=\"https://www.revisor.mn.gov/statutes/cite/144.587\" target=\"_blank\" rel=\"noopener\">screen uninsured patients for charity care</a>. You are not responsible for <a href=\"https://www.revisor.mn.gov/statutes/cite/519.05\" target=\"_blank\" rel=\"noopener\">your spouse’s medical debt</a>.",
     "Medical providers and collectors cannot report medical debt to credit bureaus, and the bureaus cannot list it (Minn. Stat. 332C.03, 2024).",
     "https://www.revisor.mn.gov/statutes/cite/332C.03"),
    ("Oregon", "6-year",
     "The limit is the same with or without a written contract.",
     "ORS § 12.080",
     "https://www.oregonlegislature.gov/bills_laws/ors/ors012.html",
     "75% of take-home pay is protected, and at least $400 a week through June 30, 2027",
     "https://www.oregonlegislature.gov/bills_laws/ors/ors018.html",
     "Nonprofit hospitals must give <a href=\"https://www.oregonlegislature.gov/bills_laws/ors/ors442.html\" target=\"_blank\" rel=\"noopener\">free care at or below 200% of the federal poverty level</a> and discounts up to 400% (ORS 442.614).",
     "Medical debt cannot be reported to credit bureaus (ORS 646A.677, since January 1, 2026).",
     "https://www.oregonlegislature.gov/bills_laws/ors/ors646A.html"),
    ("Nevada", "4-year",
     "It covers hospital bills. The clock stops while an insurer or public program decides on coverage, and while you make payments. Other written contracts get 6 years.",
     "NRS § 11.2095",
     "https://www.leg.state.nv.us/nrs/nrs-011.html",
     "18% of take-home pay if you earn $770 a week or less before taxes, or 25% above that. Pay under 50 times the federal minimum wage is protected",
     "https://www.leg.state.nv.us/nrs/nrs-031.html",
     "A collection agency must <a href=\"https://www.leg.state.nv.us/nrs/nrs-649.html\" target=\"_blank\" rel=\"noopener\">mail you a notice 60 days before</a> it starts collecting a medical debt. A hospital that breaks price-posting rules <a href=\"https://www.leg.state.nv.us/nrs/nrs-439b.html\" target=\"_blank\" rel=\"noopener\">cannot sue you or send the bill to collections</a> until it complies. A major hospital must cut an uninsured inpatient bill by at least 30% if you arrange payment within 30 days of its notice.",
     "Nevada does not ban credit reporting of medical debt. A collection agency cannot report it during the 60-day notice period.",
     "https://www.leg.state.nv.us/nrs/nrs-649.html"),
    ("Connecticut", "6-year",
     "It covers accounts, implied contracts and written contracts. A spoken agreement gets 3 years.",
     "Conn. Gen. Stat. § 52-576",
     "https://www.cga.ct.gov/current/pub/chap_926.htm",
     "A creditor can take the smaller of 25% of take-home pay or the amount over 40 times the minimum wage each week",
     "https://www.cga.ct.gov/current/pub/chap_906.htm",
     "Uninsured patients at or below <a href=\"https://www.cga.ct.gov/current/pub/chap_368z.htm\" target=\"_blank\" rel=\"noopener\">250% of the federal poverty guidelines</a> get extra protection: a hospital cannot charge them more than its cost. Hospitals cannot foreclose on your main home over a hospital bill.",
     "Health care providers and collectors cannot report medical debt to credit bureaus (Public Act 24-6, since July 1, 2024).",
     "https://www.cga.ct.gov/2024/act/pa/pdf/2024PA-00006-R00SB-00395-PA.pdf"),
]


def _link(url: str, text: str) -> str:
    return f'<a href="{url.replace("&", "&amp;")}" target="_blank" rel="noopener">{text}</a>'


def _build_guide(state: str, sol: str, sol_note: str, sol_citation: str, sol_url: str,
                 wage_garn: str, wage_url: str, notable_law: str, credit_rule: str, credit_url: str) -> dict:
    slug = f"medical-debt-laws-{state.lower().replace(' ', '-')}"
    credit_source = f" {_link(credit_url, 'Read the law')}." if credit_url else ""
    credit_item = f"\n  <li>{_link(credit_url, f'{state} law on medical debt and credit reports')}</li>" if credit_url else ""
    return {
        "slug": slug,
        "title": f"{state} Medical Debt Laws: Statute of Limitations, Garnishment & Your Rights",
        "meta_description": (
            f"Medical debt in {state}: the {sol} limit on lawsuits, wage garnishment rules, "
            f"credit reporting and charity care, with a link to each law."
        ),
        "category": "State Guides",
        "published": "2026-04-15",
        "reviewed_on": "2026-12-15",
        "author": "BillKarma Team",
        "faqs": [
            {
                "q": f"What is the statute of limitations on medical debt in {state}?",
                "a": (
                    f"{state} has a {sol} statute of limitations ({sol_citation}). {sol_note} "
                    f"After the limit passes, you can use it as a defense if you are sued. "
                    f"Collectors may still ask you to pay."
                ),
            },
            {
                "q": f"Can a hospital garnish my wages in {state}?",
                "a": (
                    f"{wage_garn}. "
                    f"Garnishment only occurs after a creditor wins a lawsuit and obtains a court judgment. "
                    f"If you respond to any medical debt lawsuit, you can almost always negotiate before it reaches garnishment."
                ),
            },
            {
                "q": f"Does medical debt affect my credit in {state}?",
                "a": credit_rule + " Nationwide, the three credit bureaus choose not to list paid medical collections, medical collections under $500, or unpaid ones less than a year old.",
            },
            {
                "q": f"What financial assistance is available for medical bills in {state}?",
                "a": (
                    f"Nonprofit hospitals in {state} are required under federal IRS rules to offer financial "
                    f"assistance programs. You have 240 days from the first bill to apply. Apply in writing and "
                    f"request a copy of the hospital's Financial Assistance Policy (FAP)."
                ),
            },
        ],
        "body": f"""<p class="lead">Medical debt in {state} is governed by a <strong>{sol} statute of limitations</strong> ({_link(sol_url, sol_citation)}). After this period, you can use the expired limit as a defense if you are sued. {state} also has specific rules on wage garnishment, charity care, and credit reporting that affect how you should handle medical debt.</p>

<h2>Statute of limitations on medical debt in {state}</h2>
<p>Under {_link(sol_url, sol_citation)}, {state} has a <strong>{sol}</strong> limit on lawsuits. {sol_note}</p>
<p>Once this period expires, the debt is "time-barred" — you can ask the court to dismiss a lawsuit over it. However:</p>
<ul>
  <li>The debt still legally exists and collectors can still request payment</li>
  <li>Making a payment or acknowledging the debt in writing can restart the clock in many states</li>
  <li>The debt may still appear on your credit report for up to 7 years from first delinquency</li>
</ul>

<h2>Wage garnishment rules in {state}</h2>
<p><strong>{wage_garn}.</strong> {_link(wage_url, 'Read the law')}.</p>
<p>Wage garnishment can only occur after a creditor:</p>
<ol>
  <li>Files a civil lawsuit against you</li>
  <li>Serves you with a summons and complaint</li>
  <li>Wins a judgment (often by default if you don't respond)</li>
  <li>Obtains a separate garnishment order</li>
</ol>
<p>If you receive a lawsuit notice, ALWAYS respond — even just to request more time. Default judgments are the most common path to wage garnishment.</p>

<h2>Credit reporting rules for medical debt in {state}</h2>
<p>{credit_rule}{credit_source}</p>
<p>The three credit bureaus also follow their own rules nationwide. Only the 7-year limit is federal law:</p>
<ul>
  <li>Medical debt under $500 is not reported on credit files (as of 2023)</li>
  <li>Paid medical collections are removed from credit reports</li>
  <li>Unpaid medical debt does not appear until it is a year old</li>
  <li>Negative medical debt entries are removed after 7 years under FCRA</li>
</ul>

<h2>Notable {state} medical debt protections</h2>
<p>{notable_law}</p>

<h2>What to do if you have medical debt in {state}</h2>
<ol>
  <li><strong>Request an itemized bill.</strong> Federal privacy law (HIPAA) also lets you get copies of your billing records. Audit each line against Medicare rates before paying anything.</li>
  <li><strong>Apply for financial assistance.</strong> All nonprofit hospitals are required by IRS rules to offer charity care programs. Each hospital sets its own income limits.</li>
  <li><strong>Verify the statute of limitations.</strong> If the debt is past the {sol} limit with no payment activity, it may be time-barred and unenforceable in court.</li>
  <li><strong>Negotiate before paying.</strong> Medical debt collectors typically buy debt for 5–10 cents on the dollar — they will often settle for 20–40% of face value.</li>
  <li><strong>Never ignore a lawsuit.</strong> Default judgments are the most common path to wage garnishment. Always respond to court notices even if only to request more time.</li>
  <li><strong>If you cannot pay, consider bankruptcy.</strong> Medical debt is fully dischargeable in Chapter 7 bankruptcy. Medical bills are the leading cause of personal bankruptcy in the US.</li>
</ol>

<div class="key-takeaway"><strong>Bottom line:</strong> {state} has a {sol} statute of limitations on medical debt. Wage rule: {wage_garn[0].lower() + wage_garn[1:]}. Audit your bill first, apply for charity care, and never make a payment on old debt without understanding whether it's time-barred.</div>

<h2>Sources</h2>
<ul class="sources-list">
  <li>{_link(sol_url, sol_citation)}: time limit</li>
  <li>{_link(wage_url, f'{state} wage garnishment rule')}</li>{credit_item}
  <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: hospital financial assistance policies</a></li>
  <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: 240 days to apply</a></li>
</ul>""",
    }


for _entry in _STATE_DATA:
    _g = _build_guide(*_entry)
    register(_g["slug"], _g)
