"""Guide: Florida Hospital Billing Rights."""

from guides import register, _embed

register("florida-hospital-billing-rights", {
    "title": "Florida Hospital Billing Rights: Wage Garnishment Exemptions",
    "meta_description": "Florida shields many heads of family from wage garnishment for medical debt. Learn the rules, the 3-year hospital debt limit, and how to dispute a bill.",
    "published": "2026-02-22",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Can hospitals garnish my wages for medical debt in Florida?",
            "a": "Only after they sue you and win a judgment. Even then, Florida Statutes § 222.11 protects a head of family, meaning a person who provides more than half of the support for a child or other dependent. If your take-home pay after required deductions is $750 a week or less, all of it is exempt. Above $750 a week, it is still exempt unless you agreed in writing to give up the protection. For everyone else, the federal cap applies: the lesser of 25% of disposable earnings or the amount above 30 times the federal minimum wage per week.",
        },
        {
            "q": "Does Florida require hospitals to provide charity care?",
            "a": "We did not find a Florida statute that makes every hospital give free care at a set income level. Nonprofit hospitals must have a written financial assistance policy under federal 501(r) rules, and each hospital sets its own income limits. Florida Statutes § 395.301 requires licensed facilities to post information about their financial assistance and charity policies on their websites. Section 395.3011 requires them to check whether you qualify before they sue, report to credit bureaus, or sell the debt. That rule covers for-profit hospitals too.",
        },
        {
            "q": "What is Florida's statute of limitations on medical debt?",
            "a": "It depends on who is billing you. For care from a licensed hospital or surgery center, Florida Statutes § 95.11(4) gives 3 years, counted from the date the facility sends the debt to an outside collector. For other bills, such as many doctor bills, the limit is 5 years on a written contract and 4 years on an unwritten one. After the time limit passes, you can raise it as a defense if you are sued. A payment can affect the clock on a written debt, so check the age of the debt before you pay.",
        },
        {
            "q": "How do I file a complaint about a Florida hospital billing error?",
            "a": "It depends on the issue. For balance billing and insurance problems, contact the Florida Department of Financial Services, Division of Consumer Services, at 1-877-693-5236. For complaints about hospital licensing and billing practices, file with the Florida Agency for Health Care Administration (AHCA) at ahca.myflorida.com. For No Surprises Act violations, call the No Surprises Help Desk at 1-800-985-3059. For Medicare billing disputes, contact your Medicare Administrative Contractor (MAC).",
        },
        {
            "q": "What is the head-of-household wage garnishment exemption in Florida?",
            "a": "Florida Statutes § 222.11 protects the wages of a head of family, meaning anyone who provides more than half of the support for a child or other dependent. Disposable earnings of $750 a week or less are fully exempt. Earnings above $750 a week are exempt unless you agreed in writing to waive the protection. To claim it, file a claim of exemption with the court within 20 days after you receive the garnishment notice.",
        },
    ],
    "body": f"""
<p class="lead">Florida offers a strong wage garnishment shield. If you are the head of a family and take home $750 a week or less, <strong>all of your wages are protected</strong>. Above that, they are protected unless you signed a waiver. Combined with surprise billing rules and limits on hospital collections, Florida patients who know their rights can often reduce large hospital bills. Here&rsquo;s how.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charity-care">Charity care at Florida hospitals: who qualifies</a></li>
        <li><a href="#wage-exemption">Florida&rsquo;s head-of-family wage garnishment exemption</a></li>
        <li><a href="#balance-billing">Balance billing protections in Florida</a></li>
        <li><a href="#medicare-billing">Medicare billing errors in Florida: a special concern</a></li>
        <li><a href="#bill-example">Annotated Florida ER bill: Medicare patient</a></li>
        <li><a href="#statute-of-limitations">Florida statute of limitations on medical debt</a></li>
        <li><a href="#how-to-dispute">How to file a complaint or dispute in Florida</a></li>
        <li><a href="#case-studies">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charity-care">1. Charity care at Florida hospitals: who qualifies</h2>

<p>We did not find a Florida statute that makes every hospital give free care at a set income level. What Florida patients do have:</p>

<ul>
    <li><strong>Federal 501(r) rules</strong> for nonprofit hospitals. These hospitals must have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a> and publicize it. Each hospital sets its own income limits.</li>
    <li><strong>Florida collection limits</strong> for all licensed hospitals and surgery centers, including for-profit ones. Under <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0300-0399/0395/Sections/0395.3011.html" target="_blank" rel="noopener">Florida Statutes &sect; 395.3011</a>, they must try to find out if you qualify for assistance before they sue, report you to a credit bureau, or sell the debt. They also cannot do these things while you keep up with an agreed payment plan or wait for a ruling on a grievance.</li>
    <li><strong>Voluntary hardship programs</strong> at many for-profit hospitals. HCA Healthcare (which operates dozens of Florida facilities), Tenet, and other for-profit systems often have internal discount programs&mdash;but you must ask.</li>
    <li><strong>Florida Medicaid</strong>, which <a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">has not been expanded</a> under the Affordable Care Act. Most adults without children or a disability do not qualify, even with very low income. Children, pregnant people, and some parents, seniors and people with disabilities can.</li>
</ul>

<p>For nonprofit hospitals in Florida, the financial assistance process usually works like this:</p>

<table>
    <thead>
        <tr><th>Step</th><th>What to Do</th><th>Deadline</th></tr>
    </thead>
    <tbody>
        <tr><td>Request itemized bill</td><td>Call billing; ask for full line-item statement</td><td>The hospital has 7 days after your request or discharge, whichever is later (<a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0300-0399/0395/Sections/0395.301.html" target="_blank" rel="noopener">&sect; 395.301</a>)</td></tr>
        <tr><td>Ask for Financial Assistance Application</td><td>Request FAP from Patient Financial Services</td><td><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">At least 240 days</a> from the first bill after discharge</td></tr>
        <tr><td>Submit with income documentation</td><td>Tax return, pay stubs, household size</td><td>As early as you can, before collections</td></tr>
        <tr><td>Appeal if denied</td><td>Request denial reason in writing; resubmit with corrections</td><td>Within hospital&rsquo;s appeal window (typically 30&ndash;60 days)</td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <strong>Florida nonprofit hospital?</strong> Check your facility in our <a href="/hospitals/">hospital directory</a> &mdash; we list nonprofit status, Medicare markup rates, and charity care policy details for every major Florida hospital before you apply.
</div>

<h2 id="wage-exemption">2. Florida&rsquo;s head-of-family wage garnishment exemption</h2>

<p><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0200-0299/0222/Sections/0222.11.html" target="_blank" rel="noopener">Florida Statutes &sect; 222.11</a> protects the wages of a &ldquo;head of family.&rdquo; That means a person who provides more than half of the support for a child or other dependent. The statute looks at your disposable earnings, which is your pay after the deductions required by law.</p>

<table>
    <thead>
        <tr><th>Your Situation</th><th>What a Creditor Can Garnish</th></tr>
    </thead>
    <tbody>
        <tr><td>Head of family, $750 a week or less</td><td>Nothing</td></tr>
        <tr><td>Head of family, more than $750 a week</td><td>Nothing, unless you signed a separate written waiver. With a waiver, the federal cap applies.</td></tr>
        <tr><td>Not a head of family</td><td>The <a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">federal cap</a>: the lesser of 25% of disposable earnings or the amount above 30 times the federal minimum wage per week</td></tr>
    </tbody>
</table>

<p>What else to know:</p>

<ul>
    <li><strong>Check what you signed.</strong> A waiver must be in its own document, attached to the contract, in large type.</li>
    <li><strong>Money in the bank:</strong> Exempt wages stay protected for 6 months after they reach your bank account, if you can trace them.</li>
    <li><strong>The deadline:</strong> You must file a <strong>claim of exemption</strong> with the court within <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0077/Sections/0077.041.html" target="_blank" rel="noopener">20 days after you receive the garnishment notice</a>. If you miss it, you may lose the protection for that garnishment.</li>
    <li><strong>Other property:</strong> For hospital and surgery center debt, <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0200-0299/0222/Sections/0222.26.html" target="_blank" rel="noopener">&sect; 222.26</a> also protects up to $10,000 in one vehicle, and up to $10,000 in personal property if you do not claim a homestead.</li>
</ul>

<h2 id="balance-billing">3. Balance billing protections in Florida</h2>

<p>Florida patients are protected from balance billing under both state and federal law:</p>

<ul>
    <li><strong>Florida HMO balance billing ban:</strong> If your HMO is responsible for a covered service, <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0600-0699/0641/Sections/0641.3154.html" target="_blank" rel="noopener">Florida Statutes &sect; 641.3154</a> bars the provider from billing you for it, apart from your normal cost-sharing.</li>
    <li><strong>Florida PPO rules:</strong> For state-regulated PPO plans, <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0600-0699/0627/Sections/0627.64194.html" target="_blank" rel="noopener">&sect; 627.64194</a> limits you to in-network cost-sharing for emergency care. It also covers non-emergency care at an in-network facility when you had no chance to choose an in-network provider.</li>
    <li><strong>No Surprises Act (federal, 2022):</strong> For most plans, including self-funded employer plans, out-of-network providers cannot balance bill you for emergency care. The same is true for most non-emergency care at in-network facilities, unless you signed a valid consent form. Providers such as anesthesiologists and radiologists cannot ask you to sign one.</li>
    <li><strong>Where to complain:</strong> For state-regulated plans, contact the <a href="https://www.myfloridacfo.com/division/consumers/needourhelp" target="_blank" rel="noopener">Florida Division of Consumer Services</a> at 1-877-693-5236. For self-funded employer plans, call the No Surprises Help Desk at 1-800-985-3059.</li>
</ul>

<p>Use our calculator to quickly check whether a charge is within a reasonable range of Medicare rates &mdash; a balance bill that is 3&times; or more over Medicare rates is a strong candidate for dispute:</p>

{_embed(mode="markup", title="Compare your Florida hospital bill to Medicare rates", subtitle="Enter a CPT code and billed amount to see the markup over Medicare.", height="420")}

<h2 id="medicare-billing">4. Medicare billing errors in Florida: a special concern</h2>

<p>Florida has one of the oldest populations in the United States &mdash; and Medicare beneficiaries are disproportionately affected by certain billing errors unique to the Medicare system:</p>

<h3>Observation status misclassification</h3>
<p>Medicare patients are sometimes placed in &ldquo;observation status&rdquo; (an outpatient designation) instead of being admitted as inpatients, even when they spend multiple nights in the hospital. This matters because:</p>
<ul>
    <li>Observation patients owe a <strong>20% Medicare Part B coinsurance</strong> on most charges, rather than the flat Part A inpatient deductible ($1,632 in 2024)</li>
    <li>Observation status means Part A does <strong>not</strong> cover a subsequent skilled nursing facility (SNF) stay &mdash; a potentially catastrophic cost</li>
    <li>Florida hospitals have a financial incentive to classify patients as observation rather than inpatient because of lower Medicare audit risk</li>
</ul>

<p>If you were in the hospital for 2 or more nights and were billed under Part B rather than Part A, ask your physician whether a request for inpatient admission status was submitted. If you were admitted as an inpatient and then switched to observation, you may be able to <a href="/guides/hospital-changed-inpatient-to-observation-appeal/">file a fast appeal</a>. That appeal does not cover stays that were observation the whole time.</p>

<h3>Medicare Part A and Part B cost comparison</h3>

<table>
    <thead>
        <tr><th>Cost Element</th><th>Medicare Part A (Inpatient)</th><th>Medicare Part B (Observation/Outpatient)</th></tr>
    </thead>
    <tbody>
        <tr><td>Daily room charge</td><td>$0 after deductible (days 1&ndash;60)</td><td>20% coinsurance on facility charges</td></tr>
        <tr><td>Deductible / coinsurance</td><td>$1,632 per benefit period (2024)</td><td>$240/year Part B deductible, then 20%</td></tr>
        <tr><td>Subsequent SNF coverage</td><td>Covered after 3-day inpatient stay</td><td>Not covered &mdash; requires new inpatient admission</td></tr>
        <tr><td>Prescription drugs during stay</td><td>Covered under Part A</td><td>Patient pays retail price (unless Part D applies)</td></tr>
    </tbody>
</table>

<h2 id="bill-example">5. Annotated Florida ER bill: Medicare patient</h2>

<p>The following example shows a Florida ER visit for a Medicare patient, with four issues: Part A deductible, Part B physician coinsurance, a balance bill from an out-of-network specialist, and an observation status misclassification on a follow-up stay.</p>

<div class="bill-example">
    <div class="bill-header">Explanation of Benefits &mdash; Sunshine Coast Regional Medical Center &mdash; Date of Service: 01/18/2026</div>
    <div class="line-item">
        <span>DRG 291 &mdash; Heart Failure with Major Complication (Inpatient Day 1) &mdash; Part A</span>
        <span>Medicare paid: $9,840 &nbsp;|&nbsp; Patient Part A deductible: $1,632.00</span>
    </div>
    <div class="line-item">
        <span>99233 &mdash; Subsequent Hospital Care, Attending Physician (Part B)</span>
        <span>Medicare allowed: $180 &nbsp;|&nbsp; Patient coinsurance (20%): $36.00</span>
    </div>
    <div class="line-item flagged">
        <span>99244 &mdash; Office Consultation, Out-of-Network Cardiologist (Part B) &nbsp; &#9888; <em>Specialist was not in-network for Medicare Advantage plan. Balance bill of $840 above allowed amount sent to patient. Medicare Advantage rules may not permit this balance bill. For a Medicare Advantage plan, call your plan and 1-800-MEDICARE.</em></span>
        <span>Medicare allowed: $310 &nbsp;|&nbsp; Balance billed to patient: $840.00</span>
    </div>
    <div class="line-item error">
        <span>Follow-up Stay (Days 3&ndash;4) &mdash; Billed as Observation Status &nbsp; &#10060; <em>Patient was in hospital bed for 2 additional nights after initial admission. Billing records show &ldquo;observation&rdquo; rather than inpatient. Triggers Part B coinsurance instead of Part A coverage. Ask whether an inpatient order was changed, and request the Medicare Change of Status Notice.</em></span>
        <span>Part B coinsurance billed to patient: $4,200.00</span>
    </div>
    <div class="line-item">
        <span>85025 &mdash; Complete Blood Count (x2 draws)</span>
        <span>Medicare paid: $22 &nbsp;|&nbsp; Patient coinsurance: $4.40</span>
    </div>
    <div class="line-total">
        <span>TOTAL PATIENT LIABILITY (AS BILLED)</span>
        <span>$6,712.40</span>
    </div>
    <div class="line-total">
        <span>POTENTIAL LIABILITY IF OBSERVATION CORRECTED AND BALANCE BILL REMOVED</span>
        <span>$1,672.40</span>
    </div>
</div>

<p>The $4,200 difference between the &ldquo;as billed&rdquo; amount and the corrected amount comes entirely from the observation status misclassification. The $840 balance bill from the out-of-network cardiologist is separately challengeable under Medicare Advantage rules.</p>

<h2 id="statute-of-limitations">6. Florida statute of limitations on medical debt</h2>

<p>Florida has a separate, shorter time limit for hospital debt. <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0095/Sections/0095.11.html" target="_blank" rel="noopener">Florida Statutes &sect; 95.11</a> sets these limits:</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Florida SOL</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Bill from a licensed hospital or surgery center</td><td>3 years</td><td>Clock starts when the facility sends the debt to an outside collector</td></tr>
        <tr><td>Other medical bill, no written contract</td><td>4 years</td><td>Can apply to a doctor or other provider that bills on its own</td></tr>
        <tr><td>Other medical bill, written contract</td><td>5 years</td><td>Applies if you signed a financial responsibility contract. A part payment can <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0095/Sections/0095.051.html" target="_blank" rel="noopener">pause the clock</a> on a written debt.</td></tr>
        <tr><td>Court judgment</td><td>20 years</td><td>Never ignore a lawsuit summons</td></tr>
    </tbody>
</table>

<p>A Florida judgment can be enforced for 20 years, and a <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0055/Sections/0055.081.html" target="_blank" rel="noopener">judgment lien</a> on real estate can also last up to 20 years. That makes it critical to answer any medical debt lawsuit. If you do not respond, the creditor can win by default and go after non-exempt bank accounts and property.</p>

<h2 id="how-to-dispute">7. How to file a complaint or dispute in Florida</h2>

<ul>
    <li><strong>Balance billing (state-regulated plans):</strong> <a href="https://www.myfloridacfo.com/division/consumers/needourhelp" target="_blank" rel="noopener">Florida Division of Consumer Services</a>, 1-877-693-5236</li>
    <li><strong>Hospital licensing violations (billing practices):</strong> <a href="https://ahca.myflorida.com/" target="_blank" rel="noopener">Florida AHCA</a> &mdash; file at ahca.myflorida.com</li>
    <li><strong>No Surprises Act violations (federal):</strong> CMS Help Desk &mdash; 1-800-985-3059 or cms.gov/nosurprises</li>
    <li><strong>Medicare change from inpatient to observation:</strong> <a href="/guides/hospital-changed-inpatient-to-observation-appeal/">fast appeal</a> through the review organization named on your notice, ideally before you leave the hospital</li>
    <li><strong>Medicare billing dispute (Part A/B):</strong> 1-800-MEDICARE or file a redetermination with your Medicare Administrative Contractor</li>
</ul>

<div class="key-takeaway">
    <strong>Disputing a Florida hospital bill?</strong> <a href="/scan">Upload it to BillKarma</a> &mdash; we identify balance billing violations, Medicare billing errors, and charges above Medicare rates, and generate a dispute letter you can send to the hospital, the state, or CMS.
</div>

<div class="key-takeaway">
    <strong>Medicare patient in Florida?</strong> Use our <a href="/calculator">free calculator</a> to look up the Medicare allowed amount for every procedure on your bill &mdash; and our <a href="/hospitals/">hospital directory</a> to see your facility&rsquo;s ER markup rate, charity care status, and transparency grade before you dispute a single line item.
</div>

<h2 id="case-studies">8. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study 1: Head-of-family exemption blocked $34,000 wage garnishment &mdash; Tampa</h3>
    <p><strong>Situation:</strong> A patient in Tampa accumulated $34,000 in hospital debt from a series of procedures in 2023&ndash;2024. Unable to pay, she ignored the bills. In 2025, the hospital obtained a court judgment and initiated wage garnishment proceedings against her employer.</p>
    <p><strong>Patient profile:</strong> Single mother of two children, sole financial supporter of the household. Earned $48,000/year as a school administrator.</p>
    <p><strong>Action:</strong> A Florida legal aid attorney told the patient about the head-of-family exemption under Florida Statutes &sect; 222.11. She had never signed a waiver. She filed a claim of exemption with the court within the 20-day window. The court granted the exemption, and the wage garnishment was blocked entirely.</p>
    <p><strong>Result:</strong> $0 garnished from wages. The patient subsequently negotiated a lump-sum settlement of $8,500 (25 cents on the dollar) on the $34,000 judgment.</p>
    <p><strong>Savings: $34,000 in garnishment blocked; $25,500 in negotiated reduction.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 2: $5,400 ER balance bill eliminated &mdash; Miami</h3>
    <p><strong>Situation:</strong> A Miami patient with a Florida Blue HMO plan visited a network ER for abdominal pain. The facility was in-network, but the ER physician was employed by a separate group not in the Florida Blue network. After insurance paid, the physician group sent a $5,400 balance bill.</p>
    <p><strong>Action:</strong> The patient sent a written dispute to the physician group citing the No Surprises Act and the Florida HMO balance billing ban in Florida Statutes &sect; 641.3154. The patient also filed a complaint with the Florida Division of Consumer Services.</p>
    <p><strong>Result:</strong> The physician group withdrew the $5,400 bill within 45 days. Patient&rsquo;s liability: $0 above the HMO copay ($150).</p>
    <p><strong>Savings: $5,400.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 3: $4,200 observation status error corrected &mdash; Orlando</h3>
    <p><strong>Situation:</strong> A 72-year-old Medicare beneficiary in Orlando spent 4 days in the hospital after hip replacement surgery. She was classified as &ldquo;observation status&rdquo; for days 3 and 4, triggering a Part B coinsurance bill of $4,200 instead of Part A coverage.</p>
    <p><strong>Action:</strong> Her daughter, reviewing the Explanation of Benefits, noticed the observation status designation on days 3&ndash;4 and contacted the hospital&rsquo;s Medicare billing department. She also filed an appeal through the Florida BFCC-QIO (FMQAI) after discharge, attaching the physician&rsquo;s treatment notes documenting medically necessary continued inpatient care.</p>
    <p><strong>Result:</strong> The BFCC-QIO upheld the appeal and reclassified days 3&ndash;4 as inpatient. The $4,200 Part B coinsurance charge was removed. The patient owed only the standard Part A deductible of $1,632 for the entire stay.</p>
    <p><strong>Savings: $2,568 (difference between observation coinsurance and Part A deductible).</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Can hospitals garnish my wages for medical debt in Florida?</h3>
        <p>Only after a court judgment. Under Florida Statutes &sect; 222.11, if you provide more than half of the support for a child or other dependent and your disposable pay is $750 a week or less, all of it is exempt. Above $750 a week, it is exempt unless you signed a written waiver. For everyone else, garnishment is capped at the lesser of 25% of disposable earnings or the amount above 30 times the federal minimum wage per week.</p>
    </div>

    <div class="faq-item">
        <h3>Does Florida require hospitals to provide charity care?</h3>
        <p>We did not find a Florida statute that makes every hospital give free care at a set income level. Nonprofit hospitals must have a written financial assistance policy under federal 501(r) rules. All licensed hospitals, including for-profit ones, must post information about their assistance policies online (&sect; 395.301) and try to find out if you qualify before they sue or report the debt (&sect; 395.3011).</p>
    </div>

    <div class="faq-item">
        <h3>What is Florida&rsquo;s statute of limitations on medical debt?</h3>
        <p>For a bill from a licensed hospital or surgery center, 3 years from the date the facility sends the debt to an outside collector. For other bills, 5 years on a written contract and 4 years on an unwritten one. A court judgment can be enforced for 20 years, so always respond to a lawsuit.</p>
    </div>

    <div class="faq-item">
        <h3>How do I file a complaint about a Florida hospital billing error?</h3>
        <p>For balance billing and insurance problems, contact the <a href="https://www.myfloridacfo.com/division/consumers/needourhelp" target="_blank" rel="noopener">Florida Division of Consumer Services</a> at 1-877-693-5236. For hospital licensing and general billing complaints, file with the <a href="https://ahca.myflorida.com/" target="_blank" rel="noopener">Florida AHCA</a>. For No Surprises Act violations with self-funded employer plans, call 1-800-985-3059. If Medicare patients are switched from inpatient to observation, the Medicare Change of Status Notice names the review organization to call.</p>
    </div>

    <div class="faq-item">
        <h3>What is the head-of-household wage garnishment exemption in Florida?</h3>
        <p>Florida Statutes &sect; 222.11 protects the wages of anyone who provides more than half of the support for a child or other dependent. Disposable pay of $750 a week or less is fully exempt. Pay above that is exempt unless you signed a written waiver. To claim it, file a claim of exemption with the court within 20 days after you receive the garnishment notice.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0200-0299/0222/Sections/0222.11.html" target="_blank" rel="noopener">Florida Statutes &sect; 222.11: Exemption of wages from garnishment</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0200-0299/0222/Sections/0222.26.html" target="_blank" rel="noopener">Florida Statutes &sect; 222.26: Exemptions for medical debt</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0077/Sections/0077.041.html" target="_blank" rel="noopener">Florida Statutes &sect; 77.041: Claim of exemption and 20-day deadline</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0095/Sections/0095.11.html" target="_blank" rel="noopener">Florida Statutes &sect; 95.11: Time limits for lawsuits</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0095/Sections/0095.051.html" target="_blank" rel="noopener">Florida Statutes &sect; 95.051: When time limits pause</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0000-0099/0055/Sections/0055.081.html" target="_blank" rel="noopener">Florida Statutes &sect; 55.081: Judgment liens</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0300-0399/0395/Sections/0395.301.html" target="_blank" rel="noopener">Florida Statutes &sect; 395.301: Itemized bills and price information</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0300-0399/0395/Sections/0395.3011.html" target="_blank" rel="noopener">Florida Statutes &sect; 395.3011: Billing and collection limits</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0600-0699/0641/Sections/0641.3154.html" target="_blank" rel="noopener">Florida Statutes &sect; 641.3154: HMO balance billing ban</a></li>
    <li><a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0600-0699/0627/Sections/0627.64194.html" target="_blank" rel="noopener">Florida Statutes &sect; 627.64194: PPO surprise billing</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">15 U.S.C. &sect; 1673: Federal garnishment cap</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">KFF: State Medicaid expansion decisions</a></li>
    <li><a href="https://ahca.myflorida.com/" target="_blank" rel="noopener">Florida Agency for Health Care Administration (AHCA): Hospital Regulation and Patient Complaints</a></li>
    <li><a href="https://www.myfloridacfo.com/division/consumers/needourhelp" target="_blank" rel="noopener">Florida Division of Consumer Services: Insurance help and complaints</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
</ul>
""",
})
