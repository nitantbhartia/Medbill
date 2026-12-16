"""Guide: Arkansas Medical Billing Laws."""

from guides import register, _embed

register("arkansas-medical-billing", {
    "title": "Arkansas Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Nonprofit Arkansas hospitals must have a charity care policy under federal law. Learn ARHOME Medicaid, the 2-year limit on medical debt, and more.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Are Arkansas hospitals required to offer charity care?",
            "a": "Yes, for nonprofit hospitals, under federal law. Section 501(r) of the tax code requires every tax-exempt hospital to have a written financial assistance policy and to publicize it. We did not find an Arkansas statute that adds its own requirement. Each hospital sets its own income limit. You can apply up to 240 days after your first bill.",
        },
        {
            "q": "What is Arkansas Works and does Arkansas have Medicaid expansion?",
            "a": "Yes. Arkansas expanded Medicaid through a waiver program called Arkansas Works (later Arkansas Health and Opportunity for Me, or ARHOME), which covers adults earning up to 138% of the Federal Poverty Level. Arkansas uses Medicaid dollars to buy private health insurance for most people in the program. As of 2026, hundreds of thousands of Arkansans receive coverage through the program. Apply at access.arkansas.gov.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Arkansas?",
            "a": "Two years. Arkansas has a special rule for medical bills, Arkansas Code § 16-56-106(b). A doctor, hospital or other medical provider must sue within 2 years of the date of service or of your most recent partial payment, whichever is later. A 2021 act would have made it 5 years, but only if a federal bill became law by January 1, 2026. A payment can restart the 2 years, so check the dates before you pay an old bill.",
        },
        {
            "q": "How much can a creditor garnish from my wages in Arkansas for medical debt?",
            "a": "Arkansas limits wage garnishment to 25% of disposable earnings under the federal Consumer Credit Protection Act, or the amount you earn above 30 times the federal minimum wage each week, whichever is less. A creditor must first obtain a court judgment before garnishing wages. Social Security, unemployment, and workers' compensation are exempt from garnishment.",
        },
        {
            "q": "Does Arkansas protect patients from surprise medical bills?",
            "a": "Yes. The federal No Surprises Act covers emergency care and most out-of-network care at in-network facilities. Ancillary providers, like anesthesiologists, cannot ask you to waive it. The federal law leaves out ground ambulances, but Arkansas Act 597 of 2023 covers them for state-regulated health plans: the insurer's payment counts as payment in full, apart from your normal cost-sharing. Report federal violations to CMS at 1-800-985-3059 or file with the Arkansas Insurance Department.",
        },
    ],
    "body": f"""
<p class="lead">Arkansas is a predominantly rural state with <strong>over 85 licensed hospitals</strong>, many of them critical access facilities serving low-income populations. Arkansas expanded Medicaid through its ARHOME program and federal law requires its nonprofit hospitals to have a charity care policy. Arkansas also gives medical providers only 2 years to sue over a bill, one special rule many patients never hear about. Federal law caps wage garnishment. This guide explains every tool available.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charity-care">Charity care at Arkansas nonprofit hospitals</a></li>
        <li><a href="#medicaid">Arkansas Medicaid expansion (ARHOME)</a></li>
        <li><a href="#surprise-billing">Surprise billing protections (No Surprises Act)</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on medical debt (2 years)</a></li>
        <li><a href="#debt-collection">Debt collection and wage garnishment</a></li>
        <li><a href="#how-to-dispute">How to dispute an Arkansas hospital bill</a></li>
        <li><a href="#bill-example">Annotated Arkansas hospital bill</a></li>
        <li><a href="#case-study">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charity-care">1. Charity care at Arkansas nonprofit hospitals</h2>

<p>We did not find an Arkansas statute that requires hospitals to offer charity care. The duty comes from <strong>federal tax law</strong>: section 501(r) applies to every tax-exempt (nonprofit) hospital in Arkansas. <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">The federal rules</a> require:</p>

<ul>
    <li><strong>A written policy.</strong> It must say who qualifies, whether care is free or discounted, and how to apply.</li>
    <li><strong>Public notice.</strong> The policy, a plain-language summary and the application must be free on the hospital&rsquo;s website and on paper if you ask.</li>
    <li><strong>Time to apply.</strong> You have <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days from the first bill after discharge</a>. The hospital must wait at least 120 days before steps such as suing you or reporting the debt to a credit bureau.</li>
    <li><strong>No set income limit.</strong> Each hospital chooses its own cutoff, so read your hospital&rsquo;s policy.</li>
</ul>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>138% FPL (Medicaid)</th><th>200% FPL (typical free care)</th><th>300% FPL (typical discount limit)</th></tr>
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

<p><em>FPL figures reflect 2026 HHS guidelines. Verify at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a>. Individual hospital thresholds vary &mdash; always request the specific hospital&rsquo;s policy.</em></p>

<div class="key-takeaway">
    <strong>Always ask for the charity care application first.</strong> Under federal law, every nonprofit hospital must have one available. <a href="/charity-care">Use BillKarma&rsquo;s free eligibility tool</a> to check your household&rsquo;s status and get a pre-filled application.
</div>

<h2 id="medicaid">2. Arkansas Medicaid expansion (ARHOME)</h2>

<p>Arkansas expanded Medicaid through a Section 1115 waiver program. Originally called Arkansas Works and later renamed Arkansas Health and Opportunity for Me (ARHOME), the program provides Medicaid coverage to adults earning up to <strong>138% of the Federal Poverty Level</strong>.</p>

<p>Key ARHOME details:</p>
<ul>
    <li><strong>Income threshold:</strong> Adults (age 19&ndash;64) with income at or below 138% FPL qualify. Approximately $20,783 single / $44,367 family of four in 2026.</li>
    <li><strong>Private plan model:</strong> ARHOME <a href="https://humanservices.arkansas.gov/divisions-shared-services/medical-services/healthcare-programs/arhome/" target="_blank" rel="noopener">uses Medicaid dollars to buy private health insurance</a> for most members. Some people, such as those who are medically frail, stay in regular Medicaid.</li>
    <li><strong>New rules coming:</strong> The state says new community engagement and work rules launch in full on January 1, 2027.</li>
    <li><strong>Retroactive coverage:</strong> For adults in the expansion group, coverage can reach back only <a href="https://www.law.cornell.edu/regulations/arkansas/016-28-21-Ark-Code-R-007" target="_blank" rel="noopener">30 days before you apply</a>. Most other Medicaid groups can get up to 3 months. Apply right after a hospital visit if you were uninsured.</li>
    <li><strong>Apply:</strong> <a href="https://access.arkansas.gov" target="_blank" rel="noopener">access.arkansas.gov</a> or call 1-855-372-1084.</li>
</ul>

{_embed(mode="markup", title="Compare your Arkansas hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare.", height="420")}

<h2 id="surprise-billing">3. Surprise billing protections (No Surprises Act)</h2>

<p>Most protection in Arkansas comes from the <strong>federal No Surprises Act</strong> (effective January 1, 2022). A state law adds protection for ground ambulance bills.</p>

<p>NSA protections for Arkansas patients:</p>
<ul>
    <li><strong>Emergency services:</strong> In-network cost-sharing only, regardless of which providers treat you in an ER.</li>
    <li><strong>Non-emergency ancillary providers at in-network facilities:</strong> Out-of-network anesthesiologists, radiologists, pathologists, and similar providers at in-network hospitals cannot balance bill you, and cannot ask you to waive this protection.</li>
    <li><strong>Good Faith Estimates:</strong> Uninsured patients are entitled to written cost estimates before scheduled services costing $400 or more.</li>
    <li><strong>Air ambulance:</strong> No balance billing for out-of-network air ambulance services.</li>
    <li><strong>Ground ambulance (Arkansas law):</strong> The federal act does not cover ground ambulances. <a href="https://www.arkleg.state.ar.us/Acts/FTPDocument?path=%2FACTS%2F2023R%2FPublic%2F&file=597.pdf&ddBienniumSession=2023%2F2023R" target="_blank" rel="noopener">Arkansas Act 597 of 2023</a> does for health plans regulated by the state. The insurer must pay at least a set rate, and that payment is payment in full. You owe only your copay, coinsurance and deductible. Medicaid and state or local government employee plans are not included.</li>
</ul>

<p>Report NSA violations to the <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS No Surprises Help Desk</a> at 1-800-985-3059 or to the <a href="https://insurance.arkansas.gov/consumers/" target="_blank" rel="noopener">Arkansas Insurance Department</a>.</p>

<div class="guide-cta-inline">
    <p><strong>Did you receive a surprise bill in Arkansas?</strong> <a href="/scan">Scan your bill free &mdash; takes under 2 minutes.</a></p>
</div>

<h2 id="statute-of-limitations">4. Statute of limitations on medical debt in Arkansas (2 years)</h2>

<p>Arkansas has a special rule just for medical bills. Under Arkansas Code &sect;&nbsp;16-56-106(b), a doctor or other medical provider cannot sue to collect after <strong>2 years</strong> from the date of service or from your most recent partial payment, whichever is later.</p>

<p>You may see a 5-year figure elsewhere. <a href="https://www.arkleg.state.ar.us/Acts/FTPDocument?path=%2FACTS%2F2021R%2FPublic%2F&file=1032.pdf&ddBienniumSession=2021%2F2021R" target="_blank" rel="noopener">Act 1032 of 2021</a> would have changed 2 years to 5, but only if a federal bill, H.R. 5330 of the 116th Congress, became law by January 1, 2026. That Congress ended in January 2021, so the bill could no longer pass.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Arkansas SOL</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Charges for medical services</td><td>2 years</td><td>AR Code &sect; 16-56-106(b); from the date of service or the last partial payment, whichever is later</td></tr>
        <tr><td>Separate loan, medical credit card or signed payment contract</td><td>May be longer</td><td>A collector may argue that a different limit applies, so ask a lawyer or legal aid</td></tr>
    </tbody>
</table>

<p><strong>What resets the Arkansas SOL:</strong></p>
<ul>
    <li>A partial payment. The 2 years are counted from your most recent one.</li>
    <li>Signing a new payment agreement may also give the collector a new claim. Read it closely before you sign.</li>
</ul>

<p>Use our <a href="/statute-of-limitations">SOL lookup tool</a> to check the status of any specific debt before paying a collector.</p>

<h2 id="debt-collection">5. Debt collection and wage garnishment in Arkansas</h2>

<p><a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">Federal law</a> limits wage garnishment to <strong>25% of disposable earnings</strong>, or the amount you earn above 30 times the federal minimum wage each week, whichever is less. The Arkansas Constitution also protects some property:</p>

<ul>
    <li><strong>Personal property (<a href="https://www.sos.arkansas.gov/uploads/elections/Arkansas_Election_Laws_and_Constitution_2025_Edition.pdf" target="_blank" rel="noopener">AR Const. Art. 9</a>, &sect;&sect; 1&ndash;2):</strong> $500 of belongings if you are married or the head of a family, or $200 if you are not, plus clothing.</li>
    <li><strong>Homestead (AR Const. Art. 9, &sect;&sect; 3&ndash;5):</strong> If you are married or the head of a family, your home on up to a quarter acre in a city or town, or up to 80 acres outside one, is protected no matter what it is worth. Larger lots (up to 1 acre in town or 160 acres outside) are protected only up to $2,500 in value. Mortgages, taxes and some liens are exceptions.</li>
    <li><strong>Exempt income:</strong> Social Security, unemployment, and workers&rsquo; compensation are exempt from garnishment.</li>
    <li><strong>Judgment required first.</strong> A creditor has to sue you and win before it can garnish wages. Always answer a collections lawsuit by the deadline in the court papers.</li>
</ul>

<h2 id="how-to-dispute">6. How to dispute an Arkansas hospital bill</h2>

<h3>Step 1: Request an itemized bill</h3>
<p>Request a fully itemized statement by certified mail or email, listing every CPT code, revenue code, service description, date, quantity, and unit price. We did not confirm an Arkansas law on itemized bills, but <a href="https://www.law.cornell.edu/cfr/text/45/164.524" target="_blank" rel="noopener">federal privacy rules</a> give you the right to copies of your billing records, usually within 30 days.</p>

<h3>Step 2: Check ARHOME Medicaid eligibility</h3>
<p>Before paying anything, check whether you qualify for ARHOME (up to 138% FPL). Apply at <a href="https://access.arkansas.gov" target="_blank" rel="noopener">access.arkansas.gov</a>. Apply fast: for this group, coverage reaches back only 30 days before the application.</p>

<h3>Step 3: Apply for charity care</h3>
<p>If you don&rsquo;t qualify for Medicaid, apply for financial assistance. Gather pay stubs, prior-year tax return, and bank statements. Submit with certified mail and keep copies of everything.</p>

<h3>Step 4: Benchmark charges and dispute errors</h3>
<p>Use our <a href="/calculator">Medicare rate calculator</a> to identify inflated charges.</p>

<h3>Step 5: File complaints if needed</h3>
<ul>
    <li><strong>Hospital licensing complaints:</strong> <a href="https://www.healthy.arkansas.gov/programs-services/topics/health-facility-services" target="_blank" rel="noopener">Arkansas Department of Health, Health Facility Services</a></li>
    <li><strong>Insurance and surprise billing:</strong> <a href="https://insurance.arkansas.gov/consumers/" target="_blank" rel="noopener">Arkansas Insurance Department</a></li>
    <li><strong>No Surprises Act:</strong> <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS Help Desk</a> (1-800-985-3059)</li>
    <li><strong>Debt collection abuse:</strong> <a href="https://www.consumerfinance.gov/complaint/" target="_blank" rel="noopener">CFPB</a> or <a href="https://arkansasag.gov/divisions/public-protection/" target="_blank" rel="noopener">Arkansas Attorney General Consumer Protection</a></li>
</ul>

<div class="key-takeaway">
    <strong>Arkansas&rsquo;s 2-year limit on medical bills is powerful protection.</strong> After 2 years from the service or your last partial payment, you can use the time limit as a defense in court. You still have to answer the lawsuit and raise it. Use our <a href="/statute-of-limitations">free SOL tool</a> to check your debt before making any payment.
</div>

<h2 id="bill-example">7. Annotated Arkansas hospital bill</h2>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Natural State Medical Center &mdash; Inpatient Admission &mdash; Date of Service: 01/15/2026</div>
    <div class="line-item error">
        <span>99233 &mdash; Subsequent Hospital Care, High Complexity, billed 4 consecutive days &nbsp; &#10060; <em>Daily subsequent hospital care requires separate documentation for each day. If the provider notes are templated or copied day-to-day without new clinical information, these charges may not be individually supportable. Request the daily physician notes.</em></span>
        <span>$1,420.00 (&times;4 days)</span>
    </div>
    <div class="line-item flagged">
        <span>80053 &mdash; Comprehensive Metabolic Panel, billed daily &times; 4 &nbsp; &#9888; <em>Medicare pays approximately $14 for each CMP. At $275 per panel &times; 4 days = $1,100, this is $1,044 above Medicare rates for this single test. Verify whether daily CMPs were medically necessary throughout the admission.</em></span>
        <span>$1,100.00</span>
    </div>
    <div class="line-item">
        <span>93306 &mdash; Echocardiogram, complete with Doppler</span>
        <span>$2,400.00</span>
    </div>
    <div class="line-item">
        <span>71046 &mdash; Chest X-ray, 2 views</span>
        <span>$390.00</span>
    </div>
    <div class="line-item">
        <span>Room and board, semi-private, 4 days</span>
        <span>$9,600.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$20,170.00</span>
    </div>
</div>

<h2 id="case-study">8. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study: $20,000 inpatient bill reduced to $0 through ARHOME and charity care &mdash; Little Rock</h3>
    <p><strong>Situation:</strong> An uninsured Little Rock resident was hospitalized for 4 days with a cardiac event. Total bill: $20,000 from a Baptist Health nonprofit hospital.</p>
    <p><strong>Patient profile:</strong> Married, two children, household income $41,000 (approximately 128% FPL for a family of four). Just within ARHOME Medicaid eligibility.</p>
    <p><strong>Action:</strong> BillKarma identified ARHOME eligibility and guided the patient through the application process. The patient applied within two weeks of discharge.</p>
    <p><strong>Result:</strong> ARHOME approved coverage reaching back 30 days before the application, which included the hospital stay. The hospital billed Medicaid and the patient&rsquo;s balance was zeroed out.</p>
    <p><strong>Savings: $20,000.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: Duplicate daily charges removed &mdash; Fort Smith</h3>
    <p><strong>Situation:</strong> A Fort Smith patient received a $12,400 inpatient bill that included 5 days of daily physician notes billed at the highest complexity level (99233), along with daily comprehensive metabolic panels. BillKarma flagged these as potential documentation issues.</p>
    <p><strong>Action:</strong> The patient requested the complete inpatient medical chart. The notes showed templated physician documentation with minimal daily changes and no new clinical information justifying high-complexity coding. A dispute letter was sent with the specific physician notes attached, citing CMS E&amp;M documentation guidelines.</p>
    <p><strong>Result:</strong> The hospital&rsquo;s coding department reviewed the chart and downgraded 3 of the 5 daily visits from 99233 to 99231 (lowest complexity), reducing the bill by $1,890. The duplicate daily lab charges ($825) were also removed.</p>
    <p><strong>Savings: $2,715.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: $7,600 charity care approval for self-pay surgery &mdash; Fayetteville</h3>
    <p><strong>Situation:</strong> A self-pay Fayetteville resident earning $44,000/year (single adult, 281% FPL) received a $7,600 bill for outpatient knee surgery at a Washington Regional nonprofit hospital.</p>
    <p><strong>Action:</strong> Applied for charity care under the hospital&rsquo;s policy. Income of 281% FPL qualified for a 40% discount under the hospital&rsquo;s sliding-scale policy.</p>
    <p><strong>Result:</strong> Hospital approved $3,040 discount, reducing the balance to $4,560. A 12-month, 0% interest payment plan was arranged.</p>
    <p><strong>Savings: $3,040.</strong></p>
</div>

<div class="key-takeaway">
    <strong>Arkansas ARHOME covers 138% FPL and reaches back 30 days.</strong> If you had a hospital visit while uninsured and your income is under $20,783 (single) or $44,367 (family of four), apply for ARHOME at <a href="https://access.arkansas.gov" target="_blank" rel="noopener">access.arkansas.gov</a> immediately. If the visit was in the 30 days before you apply, coverage may pay the bill.
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Are Arkansas hospitals required to offer charity care?</h3>
        <p>Yes &mdash; nonprofit hospitals are required by federal law (section 501(r)) to have a written charity care policy and to make reasonable efforts to check eligibility before serious collection steps such as a lawsuit. Income thresholds vary by hospital. Always ask the billing department for the financial assistance application immediately after receiving your first bill.</p>
    </div>
    <div class="faq-item">
        <h3>What is Arkansas Works / ARHOME and who qualifies?</h3>
        <p>ARHOME is Arkansas&rsquo;s Medicaid expansion program, covering adults earning up to 138% FPL ($20,783 single / $44,367 family of four in 2026). It buys private insurance for most members. Apply at <a href="https://access.arkansas.gov" target="_blank" rel="noopener">access.arkansas.gov</a>. For this group, coverage can reach back 30 days before you apply.</p>
    </div>
    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in Arkansas?</h3>
        <p>Two years for medical services (AR Code &sect;&nbsp;16-56-106(b)), counted from the date of service or your most recent partial payment, whichever is later. A payment can restart the clock. Use our <a href="/statute-of-limitations">SOL tool</a> before paying old debt.</p>
    </div>
    <div class="faq-item">
        <h3>How much of my wages can be garnished for medical debt in Arkansas?</h3>
        <p>Federal law caps garnishment at 25% of disposable earnings, or the amount above 30 times the federal minimum wage each week, whichever is less. Certain income (Social Security, unemployment, workers&rsquo; comp) is completely exempt. A judgment must be obtained first.</p>
    </div>
    <div class="faq-item">
        <h3>Does Arkansas protect patients from surprise medical bills?</h3>
        <p>Yes. The federal No Surprises Act bars balance bills for emergency services and for out-of-network ancillary care at in-network facilities. Arkansas Act 597 of 2023 also protects you from ground ambulance balance bills if your health plan is regulated by the state. File complaints with CMS at 1-800-985-3059 or the <a href="https://insurance.arkansas.gov/consumers/" target="_blank" rel="noopener">Arkansas Insurance Department</a>.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://www.arkleg.state.ar.us/Acts/FTPDocument?path=%2FACTS%2F2021R%2FPublic%2F&file=1032.pdf&ddBienniumSession=2021%2F2021R" target="_blank" rel="noopener">Arkansas Act 1032 of 2021: Text of &sect; 16-56-106(b) and the 5-year change that did not take effect</a></li>
    <li><a href="https://www.arkleg.state.ar.us/Acts/FTPDocument?path=%2FACTS%2F2023R%2FPublic%2F&file=597.pdf&ddBienniumSession=2023%2F2023R" target="_blank" rel="noopener">Arkansas Act 597 of 2023: Ground ambulance payment</a></li>
    <li><a href="https://www.sos.arkansas.gov/uploads/elections/Arkansas_Election_Laws_and_Constitution_2025_Edition.pdf" target="_blank" rel="noopener">Arkansas Constitution, Article 9: Exemptions (Secretary of State, PDF)</a></li>
    <li><a href="https://www.law.cornell.edu/regulations/arkansas/016-28-21-Ark-Code-R-007" target="_blank" rel="noopener">Arkansas Medical Services Policy Manual: Retroactive eligibility</a></li>
    <li><a href="https://humanservices.arkansas.gov/divisions-shared-services/medical-services/healthcare-programs/arhome/" target="_blank" rel="noopener">Arkansas DHS: ARHOME</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">15 U.S.C. 1673: Federal limit on garnishment</a></li>
    <li><a href="https://access.arkansas.gov" target="_blank" rel="noopener">Arkansas Benefits Portal: Apply for ARHOME Medicaid</a></li>
    <li><a href="https://insurance.arkansas.gov/consumers/" target="_blank" rel="noopener">Arkansas Insurance Department</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://www.healthy.arkansas.gov/programs-services/topics/health-facility-services" target="_blank" rel="noopener">Arkansas Department of Health: Health Facility Services</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
</ul>
""",
})
