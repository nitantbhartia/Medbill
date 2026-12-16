"""Guide: South Carolina Medical Billing Laws."""

from guides import register, _embed

register("south-carolina-medical-billing", {
    "title": "South Carolina Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "South Carolina has not expanded Medicaid. Learn who qualifies, how hospital financial aid works, the 3-year limit on debt lawsuits, and how wages are protected.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Are South Carolina hospitals required to offer charity care?",
            "a": "Nonprofit hospitals must have a written financial assistance policy under a federal tax rule, section 501(r). The rule does not set an income limit, so each hospital chooses its own. You have at least 240 days from the first bill after discharge to apply. We did not find a South Carolina statute that makes general hospitals give free care based on income. For-profit hospitals are not covered by the federal rule, but many offer help. Ask the billing department for the application right after your first bill.",
        },
        {
            "q": "What is the statute of limitations on medical debt in South Carolina?",
            "a": "South Carolina has a 3-year statute of limitations on most medical debt under SC Code § 15-3-530. The clock usually starts when the debt becomes due. Once the time runs out, you can raise it as a defense if you are sued. A payment or a signed, written promise can restart the clock. Check the dates before paying any old medical debt.",
        },
        {
            "q": "Does South Carolina protect patients from surprise medical bills?",
            "a": "The main protection is federal. The South Carolina Department of Insurance says the state does not have its own no surprise billing law. The federal No Surprises Act limits you to in-network cost-sharing for most emergency care and for most out-of-network care at in-network facilities. It covers job-based plans and plans you buy yourself. It does not cover ground ambulances. If you get a surprise bill, call the federal help desk at 1-800-985-3059.",
        },
        {
            "q": "What is the Medicaid income limit in South Carolina?",
            "a": "South Carolina has not expanded Medicaid, so there is no general income limit for adults. Most adults without children, a disability, or another qualifying reason cannot get full Medicaid, even with very low income. The main limits are 62% of the Federal Poverty Level (FPL) for parents and caretakers of a dependent child (about $1,411 a month for a family of three), 194% FPL for pregnant women, and 208% FPL for children under 19. People who are 65 or older, blind, or disabled have separate rules. Apply through scdhhs.gov.",
        },
        {
            "q": "Can a South Carolina hospital garnish my wages for medical debt?",
            "a": "In general, no. SC Code § 15-39-410 says a debtor's earnings for personal work cannot be used to pay a judgment, and § 15-39-420 bars garnishing those earnings. But a hospital can still sue you, win a judgment, and go after other property, such as money in a bank account or real estate that is not exempt. Never ignore a collections lawsuit. If you do not respond, the court can enter a default judgment against you.",
        },
    ],
    "body": f"""
<p class="lead">South Carolina is home to <strong>over 130 licensed hospitals</strong>. The state has <strong>not expanded Medicaid</strong>, so many low-income adults cannot get it. That makes hospital financial assistance very important. This guide explains who qualifies for Medicaid, how to ask a hospital for help, and how state law limits debt collection.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charity-care">Hospital charity care in South Carolina</a></li>
        <li><a href="#medicaid">South Carolina Medicaid (SC Healthy Connections)</a></li>
        <li><a href="#surprise-billing">Surprise billing protections (No Surprises Act)</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on medical debt</a></li>
        <li><a href="#debt-collection">Debt collection and wage garnishment rules</a></li>
        <li><a href="#how-to-dispute">How to dispute a South Carolina hospital bill</a></li>
        <li><a href="#bill-example">Annotated South Carolina hospital bill</a></li>
        <li><a href="#case-study">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charity-care">1. Hospital charity care in South Carolina</h2>

<p>We did not find a South Carolina statute that makes general hospitals give free care based on income. The main rule is federal. Under section 501(r) of the tax code, every <strong>nonprofit hospital</strong> must follow <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">these rules</a>:</p>

<ul>
    <li><strong>Written policy.</strong> The hospital must have a written financial assistance policy. It must say who qualifies, what help is offered, and how to apply.</li>
    <li><strong>Public posting.</strong> The policy and application must be free on the hospital&rsquo;s website and on paper if you ask.</li>
    <li><strong>Time to apply.</strong> You have <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">at least 240 days from the first bill after discharge</a>. The hospital must wait at least 120 days before steps such as suing you or reporting the debt to a credit bureau.</li>
    <li><strong>No set income limit.</strong> Each hospital decides how low your income must be.</li>
</ul>

<p>For-profit hospitals are not covered by this rule. Many still offer help, so ask.</p>

<p>Typical income thresholds at South Carolina nonprofit hospitals (thresholds vary by hospital — always check the specific hospital&rsquo;s policy):</p>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>138% FPL</th><th>200% FPL (common free care threshold)</th><th>300% FPL (common discount threshold)</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$15,650</td><td>$21,597</td><td>$31,300</td><td>$46,950</td></tr>
        <tr><td>2 people</td><td>$21,150</td><td>$29,187</td><td>$42,300</td><td>$63,450</td></tr>
        <tr><td>3 people</td><td>$26,650</td><td>$36,777</td><td>$53,300</td><td>$79,950</td></tr>
        <tr><td>4 people</td><td>$32,150</td><td>$44,367</td><td>$64,300</td><td>$96,450</td></tr>
        <tr><td>5 people</td><td>$37,650</td><td>$51,957</td><td>$75,300</td><td>$112,950</td></tr>
        <tr><td>6 people</td><td>$43,150</td><td>$59,547</td><td>$86,300</td><td>$129,450</td></tr>
    </tbody>
</table>

<p><em>These are common cutoffs, not legal limits. South Carolina Medicaid uses different limits, listed below. FPL figures reflect 2026 HHS guidelines. Confirm current thresholds at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a>.</em></p>

<div class="key-takeaway">
    <strong>Always apply for charity care before paying.</strong> Under federal rules, every nonprofit hospital in South Carolina must have a financial assistance policy. <a href="/charity-care">Use BillKarma&rsquo;s free eligibility tool</a> to see if you qualify and get a pre-filled application for your hospital.
</div>

<h2 id="medicaid">2. South Carolina Medicaid (SC Healthy Connections)</h2>

<p><strong>South Carolina has not expanded Medicaid.</strong> <a href="https://www.medicaid.gov/medicaid/national-medicaid-chip-program-information/medicaid-childrens-health-insurance-program-basic-health-program-eligibility-levels" target="_blank" rel="noopener">Federal Medicaid data</a> lists no expansion for adults in the state. Having a low income is not enough. You must also fit one of the covered groups. Most adults without children or a disability do not qualify for full Medicaid, no matter how low their income is.</p>

<p>The program is called SC Healthy Connections. The South Carolina Department of Health and Human Services (SCDHHS) runs it. These are <a href="https://www.scdhhs.gov/members/program-eligibility-and-income-limits" target="_blank" rel="noopener">its income limits</a> for the main groups:</p>

<table>
    <thead>
        <tr><th>Who can qualify</th><th>Income limit</th></tr>
    </thead>
    <tbody>
        <tr><td>Parents and caretakers with a dependent child at home</td><td>62% FPL (about $1,411 a month for a family of three)</td></tr>
        <tr><td>Pregnant women</td><td>194% FPL</td></tr>
        <tr><td>Children under 19</td><td>208% FPL</td></tr>
        <tr><td>People 65 or older, blind, or disabled</td><td>Separate income and asset rules</td></tr>
    </tbody>
</table>

<ul>
    <li><strong>Past bills.</strong> If you qualify, Medicaid can cover care from up to 3 months before the month you apply. <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">Federal law</a> shortens this to 2 months for these groups starting January 1, 2027. You must have met the rules when you got the care.</li>
    <li><strong>If you do not fit a group.</strong> Ask the hospital for financial assistance. You can also check <a href="https://www.healthcare.gov" target="_blank" rel="noopener">healthcare.gov</a> for a marketplace plan.</li>
    <li><strong>How to apply.</strong> Apply at <a href="https://www.scdhhs.gov" target="_blank" rel="noopener">scdhhs.gov</a> or at a local SCDHHS county office.</li>
</ul>

{_embed(mode="markup", title="Compare your South Carolina hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare rates.", height="420")}

<h2 id="surprise-billing">3. Surprise billing protections (the No Surprises Act)</h2>

<p>The South Carolina Department of Insurance says <a href="https://doi.sc.gov/DocumentCenter/View/13692/FAQs-No-Surprises-Act-2022" target="_blank" rel="noopener">the state does not have its own no surprise billing law</a>. Your protection comes from the federal No Surprises Act, which started on January 1, 2022. It covers job-based plans and plans you buy yourself.</p>

<table>
    <thead>
        <tr><th>Situation</th><th>What the federal No Surprises Act does</th></tr>
    </thead>
    <tbody>
        <tr><td>Emergency care</td><td>You pay only in-network cost-sharing, even at an out-of-network hospital</td></tr>
        <tr><td>Non-emergency care at an in-network facility</td><td>Most out-of-network providers cannot balance bill you. Ancillary providers, such as anesthesiologists and radiologists, cannot ask you to waive this.</td></tr>
        <tr><td>Air ambulance</td><td>Covered. No balance billing.</td></tr>
        <tr><td>Ground ambulance</td><td>Not covered</td></tr>
        <tr><td>No insurance, or paying cash</td><td>Providers must give you a Good Faith Estimate before scheduled care</td></tr>
        <tr><td>Where to get help</td><td>Call the No Surprises Help Desk at 1-800-985-3059</td></tr>
    </tbody>
</table>

<p>If you receive a surprise bill from an out-of-network anesthesiologist, radiologist, or other ancillary provider at an in-network hospital, you likely have the right to dispute it under the NSA. <a href="/scan">Upload your bill to BillKarma</a> to check for NSA violations automatically.</p>

<div class="guide-cta-inline">
    <p><strong>Did you get a surprise bill in South Carolina?</strong> <a href="/scan">Scan your bill free &mdash; takes under 2 minutes.</a></p>
</div>

<h2 id="statute-of-limitations">4. Statute of limitations on medical debt in South Carolina</h2>

<p><a href="https://www.scstatehouse.gov/code/t15c003.php" target="_blank" rel="noopener">South Carolina Code &sect;&nbsp;15-3-530</a> sets a <strong>3-year statute of limitations</strong> on most medical debts. We did not find a separate time limit for medical debt.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>SC Statute of Limitations</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Medical bill (open account)</td><td>3 years</td><td>Applies to most hospital and physician bills without a signed contract</td></tr>
        <tr><td>Written contract (signed payment plan)</td><td>3 years</td><td>SC Code § 15-3-530 applies to both written and oral contracts</td></tr>
        <tr><td>Court judgment</td><td>10 years</td><td><a href="https://www.scstatehouse.gov/code/t15c039.php" target="_blank" rel="noopener">SC Code &sect; 15-39-30</a> gives a creditor 10 years to enforce a judgment, with no renewal. Never ignore a summons.</td></tr>
    </tbody>
</table>

<p><strong>What resets the SOL in South Carolina:</strong></p>
<ul>
    <li>A payment toward the debt, even a small one, can restart the 3-year clock.</li>
    <li>A signed, written promise or acknowledgment can restart the clock.</li>
    <li>The SOL may be tolled (paused) if the debtor is absent from South Carolina for an extended period.</li>
</ul>

<p>Use our <a href="/statute-of-limitations">SOL lookup tool</a> to check your specific debt before making any payment or communicating with a collector about old medical bills.</p>

<h2 id="debt-collection">5. Debt collection and wage garnishment rules</h2>

<p>South Carolina patients facing medical debt collection have rights under both state and federal law:</p>

<h3>Wage garnishment limits</h3>
<p>South Carolina protects wages better than federal law does:</p>
<ul>
    <li><strong>Wages are protected.</strong> Under <a href="https://www.scstatehouse.gov/code/t15c039.php" target="_blank" rel="noopener">SC Code &sect;&nbsp;15-39-410</a>, a court can order that your property go toward a judgment, but not your earnings for your own work. Section 15-39-420 bars garnishing those earnings.</li>
    <li><strong>Other property is not fully safe.</strong> A creditor that sues and wins can try to reach money in a bank account or real estate. <a href="https://www.scstatehouse.gov/code/t15c041.php" target="_blank" rel="noopener">SC Code &sect;&nbsp;15-41-30</a> lists what is exempt, including part of the value of your home.</li>
    <li><strong>A judgment comes first.</strong> A creditor must sue you and win before it can take property. Answer every lawsuit on time.</li>
</ul>

<h3>Federal Fair Debt Collection Practices Act (FDCPA)</h3>
<p>The FDCPA prohibits third-party debt collectors from using abusive, deceptive, or unfair practices. Medical debt collectors cannot: call before 8 a.m. or after 9 p.m., use threatening or obscene language, falsely claim to be attorneys or government agencies, or threaten lawsuits they do not intend to file. File complaints with the <a href="https://www.consumerfinance.gov/complaint/" target="_blank" rel="noopener">CFPB</a> or the <a href="https://www.scag.gov/" target="_blank" rel="noopener">South Carolina Attorney General</a>.</p>

<h2 id="how-to-dispute">6. How to dispute a South Carolina hospital bill</h2>

<h3>Step 1: Request an itemized bill</h3>
<p>Call the hospital billing department and request a fully itemized statement listing every CPT code, revenue code, service description, quantity, and unit price. Starting January 1, 2027, <a href="https://www.scstatehouse.gov/code/t44c007.php" target="_blank" rel="noopener">SC Code &sect;&nbsp;44-7-327</a> requires hospitals and other listed facilities to give you an itemized bill when they ask for payment. Until then, ask for one. Put the request in writing by email or certified mail.</p>

<h3>Step 2: Check for billing errors</h3>
<p>Common errors include: duplicate charges, charges for services not rendered, upcoded procedure codes (billing a more complex procedure than was actually performed), and unbundling (breaking a single procedure into multiple smaller codes to inflate the total). Our <a href="/calculator">Medicare rate calculator</a> shows you the benchmark for every CPT code on your bill.</p>

<h3>Step 3: Apply for charity care if eligible</h3>
<p>If your income is at or below 200&ndash;300% FPL (thresholds vary by hospital), apply for financial assistance. Ask the billing department for the application form. A nonprofit hospital must give it to you for free.</p>

<h3>Step 4: Negotiate the balance</h3>
<p>If you do not qualify for full charity care, you can negotiate a reduced lump-sum settlement. Hospitals routinely accept 40&ndash;60 cents on the dollar for self-pay patients who can pay promptly. Always get any settlement agreement in writing before sending payment.</p>

<h3>Step 5: File a complaint if needed</h3>
<ul>
    <li><strong>Charity care denial:</strong> Ask the hospital for a written reason and an appeal. If a nonprofit hospital breaks the federal 501(r) rules, you can report it to the <a href="https://www.irs.gov/charities-non-profits/irs-complaint-process-tax-exempt-organizations" target="_blank" rel="noopener">IRS</a></li>
    <li><strong>Surprise billing:</strong> File with the <a href="https://doi.sc.gov/" target="_blank" rel="noopener">SC Department of Insurance</a></li>
    <li><strong>No Surprises Act violations:</strong> Contact the <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS No Surprises Help Desk</a> at 1-800-985-3059</li>
    <li><strong>Debt collection abuse:</strong> File with the <a href="https://www.consumerfinance.gov/complaint/" target="_blank" rel="noopener">CFPB</a> or <a href="https://www.scag.gov/" target="_blank" rel="noopener">SC Attorney General</a></li>
</ul>

<div class="key-takeaway">
    <strong>Always dispute in writing.</strong> Send dispute letters and charity care applications by certified mail with return receipt. Keep copies of everything. A paper trail is your strongest protection if the dispute escalates.
</div>

<h2 id="bill-example">7. Annotated South Carolina hospital bill</h2>

<p>The following example shows a common pattern in South Carolina hospital bills: an inflated ER charge, an ancillary provider surprise bill, and charges far above Medicare benchmarks.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Palmetto Regional Medical Center &mdash; Emergency Department &mdash; Date of Service: 03/14/2026</div>
    <div class="line-item error">
        <span>99285 &mdash; Emergency Department Visit, Level 5 &nbsp; &#10060; <em>Level 5 ED requires a high-severity presenting problem. If your visit involved a straightforward complaint (e.g., minor laceration, ear infection), a 99283 or 99284 is likely more appropriate. Request your visit notes and compare to AMA E&amp;M guidelines.</em></span>
        <span>$1,850.00</span>
    </div>
    <div class="line-item flagged">
        <span>71046 &mdash; Chest X-ray, 2 views &nbsp; &#9888; <em>Medicare pays approximately $41 for this code. At $380, this is a 9.3&times; markup over Medicare. While not automatically illegal, this supports a charity care or negotiation request.</em></span>
        <span>$380.00</span>
    </div>
    <div class="line-item">
        <span>93010 &mdash; Electrocardiogram (ECG), interpretation only</span>
        <span>$210.00</span>
    </div>
    <div class="line-item">
        <span>85025 &mdash; Complete Blood Count (CBC) with differential</span>
        <span>$195.00</span>
    </div>
    <div class="line-item error">
        <span>Separate bill from Coastal Radiology Associates (out-of-network) &nbsp; &#10060; <em>If this radiologist interpreted your X-ray at an in-network ER, this is likely a surprise bill prohibited by the federal No Surprises Act. You should not owe more than your in-network cost-sharing.</em></span>
        <span>$640.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$3,275.00</span>
    </div>
</div>

<p><strong>How to address each issue:</strong></p>
<ul>
    <li><strong>Upcoded ER visit ($1,850):</strong> Request the medical chart notes from your visit. If the documentation doesn&rsquo;t support a Level 5 complexity, dispute the code and cite the AMA E&amp;M guidelines.</li>
    <li><strong>Chest X-ray at 9.3&times; Medicare ($380):</strong> Use this markup as leverage when negotiating a charity care application or lump-sum settlement.</li>
    <li><strong>Out-of-network radiology surprise bill ($640):</strong> Write a dispute letter citing the federal No Surprises Act. The radiologist interpreted images at an in-network facility — you owe only your in-network cost-sharing amount, not the balance.</li>
</ul>

<h2 id="case-study">8. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study: $11,400 ER bill reduced to $0 through SC charity care &mdash; Columbia</h3>
    <p><strong>Situation:</strong> A 34-year-old uninsured construction worker in Columbia visited the ER after a workplace injury. He received X-rays, wound care, and pain management, resulting in an $11,400 bill from a Prisma Health nonprofit hospital.</p>
    <p><strong>Patient profile:</strong> Single, annual income $28,000 &mdash; approximately 179% FPL. Below the hospital&rsquo;s 200% FPL threshold for free care.</p>
    <p><strong>Action:</strong> The patient did not know about charity care and began making $200/month payments. After two payments, he uploaded the bill to BillKarma. The system identified his likely charity care eligibility and flagged that his recent payments had reset the 3-year SOL clock. BillKarma generated a charity care application pre-filled with the hospital&rsquo;s specific income thresholds.</p>
    <p><strong>Result:</strong> The hospital approved the application, wrote off the remaining $11,000 balance, and refunded the two $200 payments already made. The patient&rsquo;s total liability was reduced to zero.</p>
    <p><strong>Savings: $11,400.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: $2,800 surprise anesthesiology bill eliminated &mdash; Charleston</h3>
    <p><strong>Situation:</strong> A Charleston patient underwent outpatient gallbladder surgery at an in-network hospital. The surgeon and facility were in-network. Six weeks later, the patient received a $2,800 bill from an out-of-network anesthesiologist&rsquo;s group. Insurance paid $900 and the group balance-billed the patient $1,900.</p>
    <p><strong>Action:</strong> The patient disputed the balance bill under the federal No Surprises Act, noting that the anesthesiologist was an ancillary provider at an in-network facility with no advance consent obtained.</p>
    <p><strong>Result:</strong> The anesthesiology group withdrew the balance bill within 30 days. The patient owed only their in-network coinsurance of $150.</p>
    <p><strong>Savings: $1,900.</strong></p>
</div>

<div class="key-takeaway">
    <strong>Know your 3-year clock.</strong> If your bill is approaching 3 years old and you have not made any payments or acknowledged the debt in writing, a collector may not be able to win a lawsuit against you. Use our <a href="/statute-of-limitations">SOL lookup tool</a> to check your specific debt.
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Are South Carolina hospitals required to offer charity care?</h3>
        <p>Nonprofit hospitals must have a written financial assistance policy under federal section 501(r). It sets no income limit, so each hospital chooses its own. We did not find a South Carolina statute that makes general hospitals give free care based on income. Always ask the billing department for an application.</p>
    </div>
    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in South Carolina?</h3>
        <p>It is 3 years for most medical debts under SC Code &sect;&nbsp;15-3-530. The clock usually starts when the debt becomes due. A payment or a signed, written promise can restart it. After 3 years, you can raise the time limit as a defense if you are sued.</p>
    </div>
    <div class="faq-item">
        <h3>Does South Carolina protect patients from surprise medical bills?</h3>
        <p>The main protection is the federal No Surprises Act. The state insurance department says South Carolina does not have its own no surprise billing law. The federal law limits you to in-network cost-sharing for most emergency care and for most out-of-network care at in-network facilities. For help, call 1-800-985-3059 or contact the <a href="https://doi.sc.gov/" target="_blank" rel="noopener">SC Department of Insurance</a>.</p>
    </div>
    <div class="faq-item">
        <h3>What is the Medicaid income limit in South Carolina?</h3>
        <p>South Carolina has not expanded Medicaid, so most adults without children or a disability do not qualify for full coverage. Limits are 62% FPL for parents and caretakers (about $1,411 a month for a family of three), 194% FPL for pregnant women, and 208% FPL for children under 19. People 65 or older, blind, or disabled have separate rules. Apply through <a href="https://www.scdhhs.gov" target="_blank" rel="noopener">scdhhs.gov</a>.</p>
    </div>
    <div class="faq-item">
        <h3>Can a South Carolina hospital sue me for an old medical bill?</h3>
        <p>Only if the debt is within the 3-year statute of limitations. After 3 years without payment or written acknowledgment, you can ask the court to dismiss the case because it was filed too late. However, debt collectors may still contact you after the SOL expires. If sued on a time-barred debt, file an answer asserting the SOL as an affirmative defense — the court will not raise it on your behalf.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://www.scstatehouse.gov/code/t44c007.php" target="_blank" rel="noopener">SC Code &sect; 44-7-327: Itemized billing</a></li>
    <li><a href="https://www.scstatehouse.gov/code/t15c003.php" target="_blank" rel="noopener">SC Code &sect; 15-3-530: Statute of Limitations on Civil Actions</a></li>
    <li><a href="https://www.scstatehouse.gov/code/t15c039.php" target="_blank" rel="noopener">SC Code Title 15, Chapter 39: Judgments, executions and earnings</a></li>
    <li><a href="https://www.scstatehouse.gov/code/t15c041.php" target="_blank" rel="noopener">SC Code &sect; 15-41-30: Exempt property</a></li>
    <li><a href="https://doi.sc.gov/DocumentCenter/View/13692/FAQs-No-Surprises-Act-2022" target="_blank" rel="noopener">SC Department of Insurance: No Surprises Act questions and answers</a></li>
    <li><a href="https://www.scdhhs.gov/members/program-eligibility-and-income-limits" target="_blank" rel="noopener">SC DHHS: Program eligibility and income limits</a></li>
    <li><a href="https://www.medicaid.gov/medicaid/national-medicaid-chip-program-information/medicaid-childrens-health-insurance-program-basic-health-program-eligibility-levels" target="_blank" rel="noopener">Medicaid.gov: Medicaid eligibility levels by state</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">42 U.S.C. 1396a: Medicaid coverage before the application month</a></li>
    <li><a href="https://www.scdhhs.gov/members/getting-started" target="_blank" rel="noopener">SC DHHS: Getting Started With Medicaid</a></li>
    <li><a href="https://doi.sc.gov/consumers" target="_blank" rel="noopener">South Carolina Department of Insurance: Consumer Services</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
</ul>
""",
})
