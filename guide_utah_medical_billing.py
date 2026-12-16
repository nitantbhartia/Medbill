"""Guide: Utah Medical Billing Laws."""

from guides import register, _embed

register("utah-medical-billing", {
    "title": "Utah Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Learn how Utah hospital charity care works, the 45-day notice before medical debt hits your credit, the 6-year limit on lawsuits, and how to cut your bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Are Utah hospitals required to provide charity care?",
            "a": "Nonprofit hospitals must have a written financial assistance policy under a federal tax rule, section 501(r). The rule sets no income limit, so each hospital chooses its own. We did not find a Utah statute that makes hospitals give free care based on income. For-profit hospitals are not covered by the federal rule, but many offer help. Many Utah nonprofit hospitals give free care at or below 150% of the Federal Poverty Level and discounts up to 200–250% FPL. Ask for the written policy.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Utah?",
            "a": "Utah gives creditors 6 years to sue on a written contract under Utah Code § 78B-2-309. If you signed a financial responsibility form at admission, the bill may count as a written contract. Without a signed contract, the limit is 4 years under § 78B-2-307. We did not find a separate limit for medical debt. A payment or a signed, written acknowledgment can restart the clock.",
        },
        {
            "q": "Does a Utah hospital have to warn me before medical debt hits my credit?",
            "a": "Yes, in most cases. Under Utah Code § 31A-26-313, a health care provider must send you a notice before it makes a report to a credit bureau or uses a collection agency in a way that leads to one. The notice must state the amount you owe and give you at least 45 days to pay. Medicare patients and retirees 65 or older get at least 60 days. A nonprofit hospital that follows the federal 501(r) billing rules is exempt from this state notice, but those rules make it wait at least 120 days.",
        },
        {
            "q": "Did Utah fully expand Medicaid?",
            "a": "Yes. Utah adopted full Medicaid expansion after federal approval on December 23, 2019. It covers adults earning up to 138% of the Federal Poverty Level. If your job offers health insurance, the state may require you to enroll in it, and Medicaid can help pay the premium. To check your eligibility, call 1-844-786-2446 or apply at medicaid.utah.gov.",
        },
        {
            "q": "Does Utah protect patients from surprise medical bills?",
            "a": "Utah patients rely mainly on the federal No Surprises Act, which started on January 1, 2022. It limits you to in-network cost-sharing for most emergency care and for most out-of-network care at in-network facilities. Ancillary providers, such as anesthesiologists and radiologists, cannot ask you to give up this right. Ground ambulances are not covered. We did not find a broad Utah surprise billing law, but Utah Code § 31A-22-627 limits what state-regulated health plans can charge you for out-of-network emergency care.",
        },
    ],
    "body": f"""
<p class="lead">Utah has some of the nation&rsquo;s most dynamic hospital market growth &mdash; the state added more than 15 new hospital facilities in the past decade. Nonprofit hospitals must have a financial assistance policy under federal rules. Utah law makes most providers warn you before medical debt reaches your credit report, and it limits how long creditors have to sue. This guide explains how to use these rules.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charity-care">Hospital charity care in Utah</a></li>
        <li><a href="#hb228">Notice before medical debt hits your credit</a></li>
        <li><a href="#medicaid">Utah Medicaid expansion</a></li>
        <li><a href="#surprise-billing">Surprise billing protections (No Surprises Act)</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on medical debt (4 or 6 years)</a></li>
        <li><a href="#debt-collection">Debt collection and wage garnishment</a></li>
        <li><a href="#how-to-dispute">How to dispute a Utah hospital bill</a></li>
        <li><a href="#bill-example">Annotated Utah hospital bill</a></li>
        <li><a href="#case-study">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charity-care">1. Hospital charity care in Utah</h2>

<p>We did not find a Utah statute that makes hospitals give free care based on income. The main rule is federal. Under section 501(r) of the tax code, every <strong>nonprofit hospital</strong> must follow <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">these rules</a>:</p>

<ul>
    <li><strong>Written policy.</strong> The hospital must have a written financial assistance policy that says who qualifies and how to apply.</li>
    <li><strong>Public notice.</strong> The policy and application must be free on the hospital&rsquo;s website and on paper if you ask.</li>
    <li><strong>Time to apply.</strong> You have <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">at least 240 days from the first bill after discharge</a>. The hospital must wait at least 120 days before steps such as suing you or reporting the debt to a credit bureau.</li>
    <li><strong>No set income limit.</strong> Each hospital chooses its own cutoff. The table shows common ones.</li>
</ul>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>138% FPL (Medicaid)</th><th>150% FPL (common free care threshold)</th><th>250% FPL (common discount limit)</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$15,650</td><td>$21,597</td><td>$23,475</td><td>$39,125</td></tr>
        <tr><td>2 people</td><td>$21,150</td><td>$29,187</td><td>$31,725</td><td>$52,875</td></tr>
        <tr><td>3 people</td><td>$26,650</td><td>$36,777</td><td>$39,975</td><td>$66,625</td></tr>
        <tr><td>4 people</td><td>$32,150</td><td>$44,367</td><td>$48,225</td><td>$80,375</td></tr>
        <tr><td>5 people</td><td>$37,650</td><td>$51,957</td><td>$56,475</td><td>$94,125</td></tr>
        <tr><td>6 people</td><td>$43,150</td><td>$59,547</td><td>$64,725</td><td>$107,875</td></tr>
    </tbody>
</table>

<p><em>FPL thresholds reflect 2026 HHS guidelines. Individual hospital charity care policies vary &mdash; always request your specific hospital&rsquo;s policy in writing. Verify current thresholds at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a>.</em></p>

<div class="key-takeaway">
    <strong>Ask for help even at a for-profit hospital.</strong> The federal rule covers only nonprofit hospitals, but many for-profit hospitals have their own discount programs. <a href="/charity-care">Use BillKarma&rsquo;s eligibility tool</a> to check your household and generate a pre-filled application.
</div>

<h2 id="hb228">2. Notice before medical debt hits your credit</h2>

<p><a href="https://le.utah.gov/xcode/Title31A/Chapter26/31A-26-S313.html" target="_blank" rel="noopener">Utah Code &sect;&nbsp;31A-26-313</a> makes health care providers warn you before they report medical debt to a credit bureau. It also applies before they use a collection agency in a way that leads to a report. The notice must:</p>

<ul>
    <li><strong>Come after insurance.</strong> The provider must first give your insurer time to pay or deny the claim.</li>
    <li><strong>State the amount you owe.</strong></li>
    <li><strong>Give you time to pay.</strong> You get at least 45 days. Medicare patients and retirees 65 or older get at least 60 days.</li>
</ul>

<p>A hospital that follows the <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">federal 501(r) billing rules</a> does not have to send this state notice. Those rules give you more time. The hospital must wait at least 120 days and must tell you about financial assistance first.</p>

<p>Use the notice period to ask for an itemized bill, apply for financial assistance, or set up a payment plan.</p>

{_embed(mode="markup", title="Compare your Utah hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare.", height="420")}

<h2 id="medicaid">3. Utah Medicaid expansion</h2>

<p>Utah expanded Medicaid to cover adults earning up to <strong>138% of the Federal Poverty Level</strong> (approximately $20,783 for a single adult in 2026). <a href="https://medicaid.utah.gov/expansion/" target="_blank" rel="noopener">Federal officials approved the full expansion</a> on December 23, 2019. If your job offers health insurance, you may have to enroll in it, and Medicaid can help pay the premium.</p>

<ul>
    <li><strong>Retroactive coverage:</strong> If you qualify, Medicaid can cover care from up to 3 months before the month you apply. <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">Federal law</a> shortens this starting January 1, 2027, to 1 month for expansion adults and 2 months for other groups.</li>
    <li><strong>Children (CHIP):</strong> Utah Children&rsquo;s Health Insurance Program covers children in households <a href="https://www.medicaid.gov/medicaid/national-medicaid-chip-program-information/medicaid-childrens-health-insurance-program-basic-health-program-eligibility-levels" target="_blank" rel="noopener">up to 200% FPL</a>.</li>
    <li><strong>Apply:</strong> <a href="https://medicaid.utah.gov/apply-medicaid/" target="_blank" rel="noopener">medicaid.utah.gov/apply-medicaid</a> or call 1-844-786-2446.</li>
</ul>

<p>If you had a recent hospital visit while uninsured and your income is under 138% FPL, apply for Medicaid immediately. Retroactive approval can eliminate the entire bill.</p>

<h2 id="surprise-billing">4. Surprise billing protections (No Surprises Act)</h2>

<p>We did not find a broad Utah surprise billing law. State law does limit what <a href="https://le.utah.gov/xcode/Title31A/Chapter22/31A-22-S627.html" target="_blank" rel="noopener">state-regulated health plans</a> can charge you for out-of-network emergency care. For most other cases, Utah patients rely on the <strong>federal No Surprises Act</strong> (effective January 1, 2022):</p>

<ul>
    <li><strong>Emergency services:</strong> You pay only in-network cost-sharing for emergencies, regardless of provider network status.</li>
    <li><strong>In-network facility, out-of-network ancillary provider:</strong> Anesthesiologists, radiologists, pathologists, and other ancillary providers at in-network facilities cannot balance bill you. They cannot ask you to sign away this right.</li>
    <li><strong>Good Faith Estimates:</strong> Uninsured patients must receive a written estimate before scheduled services.</li>
    <li><strong>Air ambulance:</strong> No balance billing for out-of-network air ambulance.</li>
</ul>

<div class="guide-cta-inline">
    <p><strong>Received a surprise bill from an out-of-network provider in Utah?</strong> BillKarma automatically identifies NSA violations and generates a dispute letter. <a href="/scan">Scan your bill free.</a></p>
</div>

<h2 id="statute-of-limitations">5. Statute of limitations on medical debt in Utah (4 or 6 years)</h2>

<p><a href="https://le.utah.gov/xcode/Title78B/Chapter2/78B-2-S309.html" target="_blank" rel="noopener">Utah Code &sect;&nbsp;78B-2-309</a> sets a <strong>6-year limit</strong> on lawsuits over written contracts. If you signed a financial responsibility form at admission, your bill may fall under this limit. <a href="https://le.utah.gov/xcode/Title78B/Chapter2/78B-2-S307.html" target="_blank" rel="noopener">Section 78B-2-307</a> sets a <strong>4-year limit</strong> when there is no written contract. We did not find a separate limit for medical debt.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Utah SOL</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Written contract (signed financial agreement)</td><td>6 years</td><td>May apply to hospital bills with signed admission paperwork</td></tr>
        <tr><td>Open account (no signed contract)</td><td>4 years</td><td>Utah Code § 78B-2-307; applies to some physician or lab bills</td></tr>
        <tr><td>Court judgment</td><td>8 years (renewable)</td><td><a href="https://le.utah.gov/xcode/Title78B/Chapter5/78B-5-S202.html" target="_blank" rel="noopener">Utah Code &sect; 78B-5-202</a>. Respond to every lawsuit to prevent default judgments</td></tr>
    </tbody>
</table>

<p><strong>What restarts the Utah SOL:</strong></p>
<ul>
    <li>A payment on the debt restarts the clock under <a href="https://le.utah.gov/xcode/Title78B/Chapter2/78B-2-S113.html" target="_blank" rel="noopener">Utah Code &sect; 78B-2-113</a>.</li>
    <li>A signed, written acknowledgment or promise to pay also restarts it.</li>
    <li>Check the dates before you make even a small payment on an old bill.</li>
</ul>

<h2 id="debt-collection">6. Debt collection and wage garnishment in Utah</h2>

<p><a href="https://legacy.utcourts.gov/rules/view.php?type=urcp&amp;rule=64D" target="_blank" rel="noopener">Utah court rules</a> follow the federal limit. After a judgment, a creditor may take the lesser of <strong>25% of your disposable earnings</strong> or the amount above 30 times the federal minimum wage each week. Utah also provides:</p>

<ul>
    <li><strong>Homestead exemption.</strong> <a href="https://le.utah.gov/xcode/Title78B/Chapter5/78B-5-S503.html" target="_blank" rel="noopener">Utah Code &sect;&nbsp;78B-5-503</a> protects up to $42,000 of the value of your main home per person, or $84,000 per household.</li>
    <li><strong>Personal property exemptions.</strong> <a href="https://le.utah.gov/xcode/Title78B/Chapter5/78B-5-S505.html" target="_blank" rel="noopener">Utah Code &sect;&nbsp;78B-5-505</a> protects items such as basic appliances, and <a href="https://le.utah.gov/xcode/Title78B/Chapter5/78B-5-S506.html" target="_blank" rel="noopener">&sect;&nbsp;78B-5-506</a> protects up to $3,000 of the value of a motor vehicle.</li>
    <li><strong>Exempt income.</strong> Federal law protects Social Security. Utah law protects disability, illness and unemployment benefits.</li>
    <li><strong>Judgment required first.</strong> No garnishment or property seizure without a court judgment. Always respond to lawsuits.</li>
</ul>

<h2 id="how-to-dispute">7. How to dispute a Utah hospital bill</h2>

<h3>Step 1: Request an itemized bill</h3>
<p>Request a complete itemized statement in writing from the hospital billing department. Ask for every billing code, quantity and price.</p>

<h3>Step 2: Check Medicaid eligibility and apply for charity care</h3>
<p>Verify Medicaid eligibility first (up to 138% FPL). If you don&rsquo;t qualify, apply for the hospital&rsquo;s financial assistance. Nonprofit hospitals must have a policy. Ask for-profit hospitals too.</p>

<h3>Step 3: Identify billing errors</h3>
<p>Use our <a href="/calculator">Medicare rate calculator</a> to benchmark each charge. Look for upcoded E&amp;M visits, duplicate charges, and out-of-network surprise bills.</p>

<h3>Step 4: Negotiate or request a payment plan</h3>
<p>Many hospitals offer payment plans. Request a 0% interest plan in writing.</p>

<h3>Step 5: File complaints if unresolved</h3>
<ul>
    <li><strong>Charity care/hospital complaints:</strong> <a href="https://hslic.utah.gov/" target="_blank" rel="noopener">Utah Department of Health and Human Services, Health Facility Licensing</a></li>
    <li><strong>Insurance complaints:</strong> <a href="https://insurance.utah.gov/complaints/" target="_blank" rel="noopener">Utah Insurance Department</a></li>
    <li><strong>No Surprises Act violations:</strong> <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS Help Desk</a> (1-800-985-3059)</li>
</ul>

<div class="key-takeaway">
    <strong>Watch for the notice.</strong> Most Utah providers must warn you at least 45 days before medical debt can reach your credit report. If a debt shows up and you never got a notice, write to the provider, cite Utah Code &sect;&nbsp;31A-26-313, and keep copies of every letter.
</div>

<h2 id="bill-example">8. Annotated Utah hospital bill</h2>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Wasatch Valley Medical Center &mdash; Outpatient Surgery Center &mdash; Date of Service: 02/14/2026</div>
    <div class="line-item error">
        <span>27130 &mdash; Total Hip Arthroplasty &nbsp; &#10060; <em>Medicare pays approximately $9,000 for this code in an outpatient setting. At $58,000 billed, this is 6.4&times; Medicare. Any patient earning under 250% FPL should apply for charity care before paying a dollar.</em></span>
        <span>$58,000.00</span>
    </div>
    <div class="line-item flagged">
        <span>99213 &mdash; Pre-operative office visit &nbsp; &#9888; <em>If this pre-operative visit occurred on the same day as the surgery, it may not be separately billable. Global surgery packages include pre-operative work within 1 day before the procedure. Verify whether this code is within the global period.</em></span>
        <span>$280.00</span>
    </div>
    <div class="line-item">
        <span>00400 &mdash; Anesthesia for extremity procedures</span>
        <span>$3,600.00</span>
    </div>
    <div class="line-item">
        <span>73721 &mdash; MRI knee without contrast (pre-surgical)</span>
        <span>$2,900.00</span>
    </div>
    <div class="line-item error">
        <span>Separate bill from Mountain West Anesthesia Partners (out-of-network) &nbsp; &#10060; <em>Out-of-network anesthesia at an in-network facility without advance written consent is a potential No Surprises Act violation. Dispute this bill immediately.</em></span>
        <span>$5,200.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$69,980.00</span>
    </div>
</div>

<h2 id="case-study">9. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study: $42,000 surgical bill reduced 80% via Utah charity care &mdash; Salt Lake City</h3>
    <p><strong>Situation:</strong> An uninsured Salt Lake City resident underwent emergency appendectomy surgery at an Intermountain Health nonprofit hospital. Total bill: $42,000.</p>
    <p><strong>Patient profile:</strong> Married couple, two children, household income $58,000 (approximately 180% FPL for a family of four). Above Utah Medicaid limit but within charity care range.</p>
    <p><strong>Action:</strong> BillKarma identified the applicable charity care threshold (100% write-off up to 200% FPL at this specific hospital). The patient applied with documentation.</p>
    <p><strong>Result:</strong> The hospital approved full charity care at 180% FPL, writing off the entire $42,000 balance.</p>
    <p><strong>Savings: $42,000.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: $5,200 anesthesia surprise bill dismissed &mdash; Provo</h3>
    <p><strong>Situation:</strong> A Provo patient had orthopedic surgery at an in-network hospital. The hospital and surgeon were in-network, but the anesthesiologist was out-of-network. No advance written consent was obtained.</p>
    <p><strong>Action:</strong> The patient disputed the $5,200 balance bill under the federal No Surprises Act. A complaint was filed with CMS.</p>
    <p><strong>Result:</strong> CMS confirmed the NSA violation. The anesthesiology group withdrew the balance bill within 30 days. The patient owed only their in-network cost-sharing.</p>
    <p><strong>Savings: $5,200.</strong></p>
</div>

<div class="key-takeaway">
    <strong>Always ask for the financial assistance policy.</strong> Nonprofit hospitals must give it to you for free. For-profit hospitals may have their own programs. <a href="/scan">Upload your bill to BillKarma</a> to check eligibility and get a pre-filled application.
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Are Utah hospitals required to offer charity care?</h3>
        <p>Nonprofit hospitals must have a written financial assistance policy under federal section 501(r). It sets no income limit. We did not find a Utah statute that makes hospitals give free care based on income. For-profit hospitals are not covered by the federal rule, but many offer help. Ask the billing department for the application.</p>
    </div>
    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in Utah?</h3>
        <p>It is 6 years for written contracts under Utah Code &sect;&nbsp;78B-2-309 and 4 years without a signed contract under &sect;&nbsp;78B-2-307. A form you signed at admission may count as a written contract. A payment or a signed, written acknowledgment restarts the clock.</p>
    </div>
    <div class="faq-item">
        <h3>Did Utah fully expand Medicaid?</h3>
        <p>Yes. Utah adopted full Medicaid expansion after federal approval in December 2019. It covers adults up to 138% FPL (approximately $20,783 for a single person in 2026). Apply at <a href="https://medicaid.utah.gov/apply-medicaid/" target="_blank" rel="noopener">medicaid.utah.gov/apply-medicaid</a> or call 1-844-786-2446. Coverage can reach back up to 3 months. Starting January 1, 2027, this drops to 1 month for expansion adults and 2 months for other groups.</p>
    </div>
    <div class="faq-item">
        <h3>Does a Utah hospital have to warn me before medical debt hits my credit?</h3>
        <p>Yes, in most cases. Utah Code &sect;&nbsp;31A-26-313 requires a notice with the amount owed and at least 45 days to pay, or 60 days for Medicare patients and retirees 65 or older. Hospitals that follow the federal 501(r) billing rules are exempt, but they must wait at least 120 days.</p>
    </div>
    <div class="faq-item">
        <h3>Can a Utah hospital garnish my wages for medical debt?</h3>
        <p>Yes, but only after obtaining a court judgment. The limit is the lesser of 25% of disposable earnings or the amount above 30 times the federal minimum wage each week. Never ignore a court summons &mdash; a default judgment will be entered if you do not respond.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://le.utah.gov/xcode/Title31A/Chapter26/31A-26-S313.html" target="_blank" rel="noopener">Utah Code &sect; 31A-26-313: Notice before credit reporting</a></li>
    <li><a href="https://le.utah.gov/xcode/Title78B/Chapter2/78B-2-S309.html" target="_blank" rel="noopener">Utah Code &sect; 78B-2-309: Six-year limit, written contracts</a></li>
    <li><a href="https://le.utah.gov/xcode/Title78B/Chapter2/78B-2-S307.html" target="_blank" rel="noopener">Utah Code &sect; 78B-2-307: Four-year limit, no written contract</a></li>
    <li><a href="https://le.utah.gov/xcode/Title78B/Chapter2/78B-2-S113.html" target="_blank" rel="noopener">Utah Code &sect; 78B-2-113: Payment or acknowledgment</a></li>
    <li><a href="https://le.utah.gov/xcode/Title78B/Chapter5/78B-5-S503.html" target="_blank" rel="noopener">Utah Code &sect; 78B-5-503: Homestead exemption</a></li>
    <li><a href="https://le.utah.gov/xcode/Title78B/Chapter5/78B-5-S505.html" target="_blank" rel="noopener">Utah Code &sect; 78B-5-505: Exempt property</a></li>
    <li><a href="https://legacy.utcourts.gov/rules/view.php?type=urcp&amp;rule=64D" target="_blank" rel="noopener">Utah Rules of Civil Procedure, Rule 64D: Garnishment</a></li>
    <li><a href="https://le.utah.gov/xcode/Title31A/Chapter22/31A-22-S627.html" target="_blank" rel="noopener">Utah Code &sect; 31A-22-627: Emergency care coverage</a></li>
    <li><a href="https://medicaid.utah.gov/expansion/" target="_blank" rel="noopener">Utah Medicaid: Adult expansion</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">42 U.S.C. 1396a: Medicaid coverage before the application month</a></li>
    <li><a href="https://medicaid.utah.gov/apply-medicaid/" target="_blank" rel="noopener">Utah Medicaid: How to Apply</a></li>
    <li><a href="https://insurance.utah.gov/complaints/" target="_blank" rel="noopener">Utah Insurance Department: Complaints</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://hslic.utah.gov/" target="_blank" rel="noopener">Utah DHHS: Health Facility Licensing and Complaints</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
</ul>
""",
})
