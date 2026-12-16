"""Pillar guide: Medical Debt Laws by State — hub for 25 state spoke pages."""
from guides import register

_SLUG = "medical-debt-laws-by-state"

# (state_name, slug, time_limit_html, wage_garnishment_html, notable_law_html)
_STATE_DATA = [
    ("Arizona", "medical-debt-laws-arizona", '<a href="https://www.azleg.gov/ars/12/00543.htm" target="_blank" rel="noopener">6 years (3 open account)</a>', '<a href="https://www.azleg.gov/ars/33/01131.htm" target="_blank" rel="noopener">10%</a>',
     '<a href="https://www.azleg.gov/ars/44/01201.htm" target="_blank" rel="noopener">A.R.S. 44-1201</a>: medical debt interest capped at 3%'),
    ("California", "medical-debt-laws-california", '<a href="https://california.public.law/codes/code_of_civil_procedure_section_337" target="_blank" rel="noopener">4 years (2 with no written contract)</a>', '<a href="https://california.public.law/codes/code_of_civil_procedure_section_706.050" target="_blank" rel="noopener">20%</a>',
     '<a href="https://california.public.law/codes/civil_code_section_1785.27" target="_blank" rel="noopener">Civil Code 1785.27</a>: medical debt cannot be reported to credit bureaus'),
    ("Colorado", "medical-debt-laws-colorado", '<a href="https://content.leg.colorado.gov/sites/default/files/images/olls/crs2024-title-13.pdf" target="_blank" rel="noopener">6 years (3 if amount not fixed)</a>', '<a href="https://content.leg.colorado.gov/sites/default/files/images/olls/crs2024-title-13.pdf" target="_blank" rel="noopener">20%</a>',
     '<a href="https://colorado.public.law/statutes/crs_25.5-3-501" target="_blank" rel="noopener">C.R.S. 25.5-3-501</a>: discounted hospital care up to 250% FPL'),
    ("Connecticut", "medical-debt-laws-connecticut", '<a href="https://www.cga.ct.gov/current/pub/chap_926.htm" target="_blank" rel="noopener">6 years</a>', '<a href="https://www.cga.ct.gov/current/pub/chap_906.htm" target="_blank" rel="noopener">25%</a>',
     '<a href="https://www.cga.ct.gov/2024/act/pa/pdf/2024PA-00006-R00SB-00395-PA.pdf" target="_blank" rel="noopener">Public Act 24-6</a>: medical debt cannot be reported to credit bureaus'),
    ("Florida", "medical-debt-laws-florida", '<a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0095/Sections/0095.11.html" target="_blank" rel="noopener">3 years for hospital bills (4 or 5 for others)</a>', '<a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0200-0299/0222/Sections/0222.11.html" target="_blank" rel="noopener">Head of family: exempt up to $750 a week</a>',
     '<a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0200-0299/0222/Sections/0222.11.html" target="_blank" rel="noopener">Fla. Stat. 222.11</a>: head-of-family wage exemption'),
    ("Georgia", "medical-debt-laws-georgia", '<a href="https://www.lexisnexis.com/hottopics/gacode/" target="_blank" rel="noopener">6 years (4 open account)</a>', '<a href="https://www.lexisnexis.com/hottopics/gacode/" target="_blank" rel="noopener">25%</a>',
     '<a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">Federal rule</a>: nonprofit hospitals must have a financial assistance policy'),
    ("Illinois", "medical-debt-laws-illinois", '<a href="https://www.ilga.gov/documents/legislation/ilcs/documents/073500050K13-206.htm" target="_blank" rel="noopener">10 years (5 with no written contract)</a>', '<a href="https://www.ilga.gov/documents/legislation/ilcs/documents/073500050K12-803.htm" target="_blank" rel="noopener">15% of gross pay</a>',
     '<a href="https://www.ilga.gov/documents/legislation/ilcs/documents/021000890K10.htm" target="_blank" rel="noopener">210 ILCS 89/10</a>: free care for uninsured patients up to 200% FPL at most hospitals'),
    ("Indiana", "medical-debt-laws-indiana", '<a href="https://iga.in.gov/ic/2025/Title_34/Article_11/Chapter_2.pdf" target="_blank" rel="noopener">6 years</a>', '<a href="https://iga.in.gov/ic/2025/Title_24/Article_4.5/Chapter_5.pdf" target="_blank" rel="noopener">25%, or 10% for good cause</a>',
     '<a href="https://iga.in.gov/laws/2026/ic/titles/16#16-21-9.5-3" target="_blank" rel="noopener">IC 16-21-9.5</a>: written notice of payment assistance before collections'),
    ("Maryland", "medical-debt-laws-maryland", '<a href="https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gcj&amp;section=5-101&amp;enactments=false" target="_blank" rel="noopener">3 years</a>', '<a href="https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gcl&amp;section=15-601.1&amp;enactments=false" target="_blank" rel="noopener">25%</a>',
     '<a href="https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ghg&amp;section=19-214.1&amp;enactments=false" target="_blank" rel="noopener">Health-Gen. 19-214.1</a>: free hospital care up to 200% FPL'),
    ("Massachusetts", "medical-debt-laws-massachusetts", '<a href="https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleV/Chapter260/Section2" target="_blank" rel="noopener">6 years</a>', '<a href="https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleIV/Chapter246/Section28" target="_blank" rel="noopener">15% of gross pay</a>',
     '<a href="https://www.law.cornell.edu/regulations/massachusetts/101-CMR-613-04" target="_blank" rel="noopener">Health Safety Net</a>: helps with hospital care up to 300% FPL'),
    ("Michigan", "medical-debt-laws-michigan", '<a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-5807" target="_blank" rel="noopener">6 years</a>', '<a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">25% (federal cap)</a>',
     '<a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">Federal rule</a>: nonprofit hospitals must have a financial assistance policy'),
    ("Minnesota", "medical-debt-laws-minnesota", '<a href="https://www.revisor.mn.gov/statutes/cite/541.05" target="_blank" rel="noopener">6 years</a>', '<a href="https://www.revisor.mn.gov/statutes/cite/571.922" target="_blank" rel="noopener">10% to 25% by income</a>',
     '<a href="https://www.revisor.mn.gov/statutes/cite/332C.03" target="_blank" rel="noopener">Minn. Stat. 332C.03</a>: medical debt cannot be reported to credit bureaus'),
    ("Missouri", "medical-debt-laws-missouri", '<a href="https://revisor.mo.gov/main/OneSection.aspx?section=516.120" target="_blank" rel="noopener">10 years (5 with no written contract)</a>', '<a href="https://revisor.mo.gov/main/OneSection.aspx?section=525.030" target="_blank" rel="noopener">25%, or 10% for head of family</a>',
     '<a href="https://revisor.mo.gov/main/OneSection.aspx?section=525.030" target="_blank" rel="noopener">Mo. Rev. Stat. 525.030</a>: 10% wage cap for heads of family'),
    ("Nevada", "medical-debt-laws-nevada", '<a href="https://www.leg.state.nv.us/nrs/nrs-011.html" target="_blank" rel="noopener">4 years for hospital bills</a>', '<a href="https://www.leg.state.nv.us/nrs/nrs-031.html" target="_blank" rel="noopener">18% or 25% by income</a>',
     '<a href="https://www.leg.state.nv.us/nrs/nrs-649.html" target="_blank" rel="noopener">NRS 649.366</a>: 60-day notice before medical debt collection'),
    ("New Jersey", "medical-debt-laws-new-jersey", '<a href="https://www.njleg.state.nj.us/legislative-downloads?downloadType=Statutes" target="_blank" rel="noopener">6 years</a>', '<a href="https://pub.njleg.gov/bills/2024/PL24/48_.PDF" target="_blank" rel="noopener">None if income is below 600% FPL</a>',
     '<a href="https://pub.njleg.gov/bills/2024/PL24/48_.PDF" target="_blank" rel="noopener">P.L.2024, c.48</a>: 3% interest cap and no credit reporting'),
    ("New York", "medical-debt-laws-new-york", '<a href="https://www.nysenate.gov/legislation/laws/CVP/213-D" target="_blank" rel="noopener">3 years</a>', '<a href="https://newyork.public.law/laws/n.y._civil_practice_law_and_rules_section_5231" target="_blank" rel="noopener">None for hospital and doctor bills</a>',
     '<a href="https://newyork.public.law/laws/n.y._public_health_law_section_2807-k" target="_blank" rel="noopener">Public Health Law 2807-k</a>: free hospital care below 200% FPL, discounts to 400%'),
    ("North Carolina", "medical-debt-laws-north-carolina", '<a href="https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_1/GS_1-52.html" target="_blank" rel="noopener">3 years</a>', '<a href="https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_1/GS_1-362.html" target="_blank" rel="noopener">None if your family needs the pay</a>',
     '<a href="https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_1/GS_1-362.html" target="_blank" rel="noopener">N.C.G.S. 1-362</a>: protects the last 60 days of pay a family needs'),
    ("Ohio", "medical-debt-laws-ohio", '<a href="https://codes.ohio.gov/ohio-revised-code/section-2305.07" target="_blank" rel="noopener">6 years</a>', '<a href="https://codes.ohio.gov/ohio-revised-code/section-2329.66" target="_blank" rel="noopener">25%</a>',
     '<a href="https://codes.ohio.gov/ohio-revised-code/section-5168.14" target="_blank" rel="noopener">R.C. 5168.14</a>: free hospital care at or below the poverty line'),
    ("Oregon", "medical-debt-laws-oregon", '<a href="https://www.oregonlegislature.gov/bills_laws/ors/ors012.html" target="_blank" rel="noopener">6 years</a>', '<a href="https://www.oregonlegislature.gov/bills_laws/ors/ors018.html" target="_blank" rel="noopener">25%</a>',
     '<a href="https://www.oregonlegislature.gov/bills_laws/ors/ors442.html" target="_blank" rel="noopener">ORS 442.614</a>: free care up to 200% FPL at nonprofit hospitals'),
    ("Pennsylvania", "medical-debt-laws-pennsylvania", '<a href="https://www.palegis.us/WU01/LI/LI/CT/HTM/42/00.055.025.000..HTM" target="_blank" rel="noopener">4 years</a>', '<a href="https://www.palegis.us/WU01/LI/LI/CT/HTM/42/00.081.027.000..HTM" target="_blank" rel="noopener">None</a>',
     '<a href="https://www.palegis.us/WU01/LI/LI/CT/HTM/42/00.081.027.000..HTM" target="_blank" rel="noopener">42 Pa.C.S. 8127</a>: wages exempt, with listed exceptions'),
    ("Tennessee", "medical-debt-laws-tennessee", '<a href="https://www.lexisnexis.com/hottopics/tncode/" target="_blank" rel="noopener">6 years</a>', '<a href="https://www.lexisnexis.com/hottopics/tncode/" target="_blank" rel="noopener">25%</a>',
     '<a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">Federal rule</a>: nonprofit hospitals must have a financial assistance policy'),
    ("Texas", "medical-debt-laws-texas", '<a href="https://statutes.capitol.texas.gov/?tab=1&amp;code=CP&amp;chapter=CP.16&amp;artSec=16.004" target="_blank" rel="noopener">4 years</a>', '<a href="https://texas.public.law/statutes/tex._prop._code_section_42.001" target="_blank" rel="noopener">None</a>',
     '<a href="https://texas.public.law/statutes/tex._prop._code_section_42.001" target="_blank" rel="noopener">Prop. Code 42.001</a>: current wages exempt'),
    ("Virginia", "medical-debt-laws-virginia", '<a href="https://law.lis.virginia.gov/vacode/title8.01/chapter4/section8.01-246/" target="_blank" rel="noopener">3 years</a>', '<a href="https://law.lis.virginia.gov/vacode/title34/chapter4/section34-29/" target="_blank" rel="noopener">25%</a>',
     '<a href="https://law.lis.virginia.gov/vacode/title59.1/section59.1-612/" target="_blank" rel="noopener">Va. Code 59.1-612</a>: 3% interest cap and no foreclosure over medical debt'),
    ("Washington", "medical-debt-laws-washington", '<a href="https://app.leg.wa.gov/rcw/default.aspx?cite=4.16.040" target="_blank" rel="noopener">6 years (3 for some unwritten debts)</a>', '<a href="https://app.leg.wa.gov/rcw/default.aspx?cite=6.27.150" target="_blank" rel="noopener">20%</a>',
     '<a href="https://app.leg.wa.gov/rcw/default.aspx?cite=70.170.060" target="_blank" rel="noopener">RCW 70.170.060</a>: free hospital care up to 200% or 300% FPL'),
    ("Wisconsin", "medical-debt-laws-wisconsin", '<a href="https://docs.legis.wisconsin.gov/statutes/statutes/893/iv/43" target="_blank" rel="noopener">6 years</a>', '<a href="https://docs.legis.wisconsin.gov/statutes/statutes/812/ii/34" target="_blank" rel="noopener">20%, or none below poverty line</a>',
     '<a href="https://docs.legis.wisconsin.gov/statutes/statutes/812/ii/34" target="_blank" rel="noopener">Wis. Stat. 812.34</a>: low-income households keep all their pay'),
]


def _build_state_table():
    rows = []
    for state, slug, sol, garn, notable in _STATE_DATA:
        rows.append(
            f'<tr>'
            f'<td><a href="/guides/{slug}/" class="font-medium text-accent-600">{state}</a></td>'
            f'<td class="text-center">{sol}</td>'
            f'<td class="text-center">{garn}</td>'
            f'<td class="text-sm text-gray-600">{notable}</td>'
            f'</tr>'
        )
    return "\n".join(rows)


def _build_state_links():
    items = []
    for state, slug, sol, garn, notable in _STATE_DATA:
        items.append(
            f'<li><a href="/guides/{slug}/">{state} Medical Debt Laws</a> — '
            f'time limit to sue: {sol}; wage garnishment: {garn}</li>'
        )
    return "<ul>" + "\n".join(items) + "</ul>"


_BODY = f"""
<p class="lead">Medical debt laws vary dramatically from state to state. The statute of limitations (how long a collector can sue you), wage garnishment rules, and credit reporting protections all depend on where you live. This guide summarizes the laws in 25 states — click any state for the full guide including citations, action steps, and model letters.</p>

<div class="answer-box">
<strong>Quick Answer</strong>
Medical debt laws — including how long a collector can sue you and whether they can garnish your wages — vary by state. Texas, Pennsylvania and South Carolina protect wages from medical debt. New York does too for hospital and doctor bills. New York and Virginia have 3-year limits written for medical debt. Many states, including California, Colorado, New York and Minnesota, bar medical debt from credit reports.
</div>

<h2>Key Medical Debt Terms Explained</h2>

<h3>Statute of Limitations (SOL)</h3>
<p>The statute of limitations is the time window in which a creditor can file a lawsuit to collect a debt. After it expires, the debt is "time-barred" — the collector cannot win a court judgment against you. In the 25 states below, the limit runs from 2 years (California, with no written contract) to 10 years (written contracts in Illinois and Missouri). When the clock starts depends on the state: treatment, the due date, or your last payment.</p>

<h3>Wage Garnishment</h3>
<p>If a collector wins a court judgment, they may be able to garnish your wages — take a percentage of your paycheck directly from your employer. Federal law caps garnishment at 25% of disposable income or 30× the federal minimum wage, whichever is less. (<a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">15 U.S.C. 1673</a>) Several states set stricter limits, and a few protect wages from medical debt entirely.</p>

<h3>Credit Reporting</h3>
<p>In 2023, the three major credit bureaus (Equifax, Experian, TransUnion) agreed to stop reporting medical debt under $500 and to give patients 1 year (instead of 6 months) before reporting any medical debt. State laws go further. Bans cover medical providers, credit bureaus, or both in <a href="https://california.public.law/codes/civil_code_section_1785.27" target="_blank" rel="noopener">California</a>, <a href="https://leg.colorado.gov/bills/hb23-1126" target="_blank" rel="noopener">Colorado</a>, <a href="https://www.cga.ct.gov/2024/act/pa/pdf/2024PA-00006-R00SB-00395-PA.pdf" target="_blank" rel="noopener">Connecticut</a>, <a href="https://www.ilga.gov/documents/legislation/ilcs/documents/081505050K2EEEE.htm" target="_blank" rel="noopener">Illinois</a>, <a href="https://legislature.maine.gov/statutes/10/title10sec1310-H.html" target="_blank" rel="noopener">Maine</a>, <a href="https://mgaleg.maryland.gov/mgawebsite/Legislation/Details/hb1020?ys=2025RS" target="_blank" rel="noopener">Maryland</a>, <a href="https://www.revisor.mn.gov/statutes/cite/332C.03" target="_blank" rel="noopener">Minnesota</a>, <a href="https://pub.njleg.gov/bills/2024/PL24/48_.PDF" target="_blank" rel="noopener">New Jersey</a>, <a href="https://newyork.public.law/laws/n.y._public_health_law_section_4926" target="_blank" rel="noopener">New York</a>, <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors646A.html" target="_blank" rel="noopener">Oregon</a>, <a href="https://webserver.rilegislature.gov/Statutes/TITLE6/6-60/6-60-3.htm" target="_blank" rel="noopener">Rhode Island</a>, <a href="https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT021/ACT021%20As%20Enacted.pdf" target="_blank" rel="noopener">Vermont</a>, <a href="https://law.lis.virginia.gov/vacode/title59.1/chapter35/section59.1-444.4/" target="_blank" rel="noopener">Virginia</a> and <a href="https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bills/Session%20Laws/Senate/5480-S.SL.pdf" target="_blank" rel="noopener">Washington</a>.</p>

<h2>Medical Debt Laws by State — At a Glance</h2>

<table>
<thead>
<tr>
<th>State</th>
<th>Statute of Limitations</th>
<th>Wage Garnishment Cap</th>
<th>Key Protection</th>
</tr>
</thead>
<tbody>
{_build_state_table()}
</tbody>
</table>

<p><em>FPL means federal poverty level. Garnishment limits apply to take-home pay unless noted, and most states also protect a minimum weekly amount. Each link goes to the law, checked in December 2026. Laws change frequently — always verify current statutes before taking action.</em></p>

<h2>State-by-State Deep Dive</h2>
<p>Select your state for the full breakdown — statute of limitations details, wage garnishment rules, credit reporting protections, notable state law, and step-by-step action guides.</p>
{_build_state_links()}

<h2>Major State Law Changes in 2020–2026</h2>

<h3>New York (2020–2024)</h3>
<p>New York set a <a href="https://www.nysenate.gov/legislation/laws/CVP/213-D" target="_blank" rel="noopener">3-year limit</a> on lawsuits by hospitals and health professionals in 2020. The Fair Medical Debt Reporting Act (2023) <a href="https://newyork.public.law/laws/n.y._public_health_law_section_4926" target="_blank" rel="noopener">bars them from reporting medical debt</a>. Hospitals must <a href="https://newyork.public.law/laws/n.y._public_health_law_section_2807-k" target="_blank" rel="noopener">waive charges below 200% FPL</a> and give discounts up to 400%. <a href="/guides/medical-debt-laws-new-york/">Full New York guide →</a></p>

<h3>California (SB 1061, 2024)</h3>
<p>California <a href="https://california.public.law/codes/civil_code_section_1785.27" target="_blank" rel="noopener">bars medical providers and collectors from reporting medical debt</a> to credit bureaus. A debt that is knowingly reported becomes void. Collectors <a href="https://california.public.law/codes/code_of_civil_procedure_section_337" target="_blank" rel="noopener">cannot sue after the 4-year limit</a> on a written contract. <a href="/guides/medical-debt-laws-california/">Full California guide →</a></p>

<h3>Colorado (HB 23-1126, 2023)</h3>
<p>Colorado <a href="https://leg.colorado.gov/bills/hb23-1126" target="_blank" rel="noopener">bars credit bureaus from listing medical debt</a>. Separate laws <a href="https://leg.colorado.gov/bills/sb23-093" target="_blank" rel="noopener">cap medical debt interest at 3%</a> and give <a href="https://colorado.public.law/statutes/crs_25.5-3-501" target="_blank" rel="noopener">discounted hospital care up to 250% FPL</a>. <a href="/guides/medical-debt-laws-colorado/">Full Colorado guide →</a></p>

<h3>Minnesota (Debt Fairness Act, 2024)</h3>
<p>Minnesota <a href="https://www.revisor.mn.gov/statutes/cite/332C.03" target="_blank" rel="noopener">bans reporting medical debt to credit bureaus</a>. One spouse is no longer <a href="https://www.revisor.mn.gov/statutes/cite/519.05" target="_blank" rel="noopener">responsible for the other’s medical debt</a>. <a href="/guides/medical-debt-laws-minnesota/">Full Minnesota guide →</a></p>

<h3>Nevada (hospital debt rules)</h3>
<p>Nevada gives hospitals <a href="https://www.leg.state.nv.us/nrs/nrs-011.html" target="_blank" rel="noopener">4 years to sue</a>. Collection agencies must <a href="https://www.leg.state.nv.us/nrs/nrs-649.html" target="_blank" rel="noopener">mail a notice 60 days before collecting</a> a medical debt. Nevada does not ban credit reporting of medical debt. <a href="/guides/medical-debt-laws-nevada/">Full Nevada guide →</a></p>

<h2>Your Rights Under Federal Law (All States)</h2>

<h3>FDCPA (Fair Debt Collection Practices Act)</h3>
<p>No matter what state you live in, the FDCPA protects you from harassment by third-party debt collectors. They cannot call before 8 AM or after 9 PM, cannot use abusive language, and must stop contacting you if you send a written cease-and-desist letter. <a href="/guides/fdcpa-rights-medical-debt-collectors/">Full FDCPA guide →</a></p>

<h3>Right to Debt Validation</h3>
<p>You have 30 days after you receive the collector's validation notice to send a letter that disputes the debt and asks for proof. The notice shows the end date. If you dispute in time, the collector must stop collecting until it sends verification. <a href="/guides/debt-validation-letter-medical-debt/">Free debt validation letter template →</a></p>

<h3>Credit reports</h3>
<p><a href="https://www.consumerfinance.gov/archive/blog/medical-debt-anything-already-paid-or-under-500-should-no-longer-be-on-your-credit-report/" target="_blank" rel="noopener">The three credit bureaus choose not to report</a> paid medical collections, medical collections under $500, or unpaid ones less than a year old. A January 2025 CFPB rule would have kept most medical debt off credit reports, but <a href="https://www.consumerfinance.gov/rules-policy/final-rules/prohibition-on-creditors-and-consumer-reporting-agencies-concerning-medical-information-regulation-v/" target="_blank" rel="noopener">a federal court struck it down on July 11, 2025</a>.</p>

<h3>No Surprises Act</h3>
<p>Federal law bans surprise bills from out-of-network providers at in-network facilities for emergency care and certain non-emergency services. This applies in all 50 states. <a href="/guides/no-surprises-act-explained/">Full No Surprises Act guide →</a></p>

<h2>Steps to Take If You're Facing Medical Debt Collection</h2>
<ol>
<li><strong>Check the statute of limitations</strong> in your state (table above). If the SOL has expired, you likely cannot be successfully sued.</li>
<li><strong>Request debt validation</strong> within 30 days of receiving the collector's validation notice. Use our <a href="/guides/debt-validation-letter-medical-debt/">free validation letter template</a>.</li>
<li><strong>Apply for charity care</strong> at the hospital if you haven't already. Nonprofit hospitals must have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a>, and must <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">pause lawsuits and credit reporting</a> while they review a complete application.</li>
<li><strong>Negotiate a settlement</strong>. Medical debt collectors often accept 20–50 cents on the dollar for settled accounts. Get any agreement in writing before paying. <a href="/guides/settle-medical-debt-collections/">Settlement guide →</a></li>
<li><strong>Know your wage garnishment rights</strong> in your state (table above). If you live in Texas, Pennsylvania, New York, Florida (head of family), or North Carolina, your wages may be fully protected.</li>
<li><strong>Check your credit report</strong> for errors. If medical debt appears after state or federal law bars it, you can dispute it directly with the credit bureau. <a href="/guides/medical-debt-credit-report-2026/">Medical debt credit report guide →</a></li>
</ol>
"""

register(_SLUG, {
    "title": "Medical Debt Laws by State: A Complete 2026 Guide (Statute of Limitations, Garnishment & Rights)",
    "meta_description": "Look up medical debt laws in your state: statute of limitations, wage garnishment rules, credit reporting protections, and recent law changes. 25 states covered.",
    "published": "2026-04-16",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Medical Debt",
    "faqs": [
        {"q": "What is the statute of limitations on medical debt?", "a": "The statute of limitations on medical debt varies by state, ranging from 2 years (Arkansas) to 10 years (Rhode Island, and written contracts in Illinois). New York, Virginia, Maryland and North Carolina use 3 years. After the SOL expires, a collector can no longer successfully sue you to collect the debt, though they may still attempt to contact you."},
        {"q": "Can my wages be garnished for medical debt?", "a": "It depends on your state. Texas and Pennsylvania protect wages from medical debt. New York protects them from hospital and doctor bills. Florida protects heads of family up to $750 a week, and North Carolina protects recent pay your family needs. Other states cap garnishment at 10–25% of take-home pay. Federal law caps it at 25% nationwide, and states can only be stricter."},
        {"q": "Does medical debt affect my credit score?", "a": "Recent rule changes have reduced medical debt's impact on credit. Since 2023, the three major credit bureaus no longer report medical debt under $500. At least 14 states, including California, Colorado, Minnesota and New York, have passed laws that bar medical debt reporting. A federal court struck down a nationwide ban in July 2025."},
        {"q": "What should I do if a debt collector contacts me about medical debt?", "a": "First, send a debt validation letter within 30 days of receiving the validation notice. A timely written dispute makes the collector pause until it sends verification. Then check whether the statute of limitations has expired in your state. Apply for hospital charity care if you haven't already. Consider negotiating a lump-sum settlement for 20–50 cents on the dollar."},
    ],
    "body": _BODY,
})
