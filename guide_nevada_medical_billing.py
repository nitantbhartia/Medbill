"""Guide: Nevada Medical Billing Rights."""

from guides import register, _embed

register("nevada-medical-billing", {
    "title": "Nevada Medical Billing Rights: What Patients Can Do",
    "meta_description": "Nevada bans surprise emergency bills and makes big hospitals cut bills 30% for many uninsured inpatients. Learn your rights and how to dispute a bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Patient Rights",
    "faqs": [
        {
            "q": "Does Nevada have surprise billing protections?",
            "a": "Yes. A 2019 Nevada law (NRS 439B.745) says out-of-network providers cannot collect more than your in-network cost-sharing for medically necessary emergency care. The federal No Surprises Act adds protection for most out-of-network care at in-network facilities. File complaints with the Nevada Division of Insurance at doi.nv.gov.",
        },
        {
            "q": "How do I apply for charity care at a Nevada hospital?",
            "a": "Ask the hospital's financial assistance office for an application. You'll need proof of income (pay stubs, tax return, or bank statements) and proof of Nevada residency. Each hospital sets its own income limits. Federal rules require every tax-exempt hospital to have a written financial assistance policy. Nevada law adds a discount: major hospitals must cut the bill by at least 30% for uninsured inpatients who do not qualify for public coverage and who set up payment arrangements within 30 days of the notice (NRS 439B.260).",
        },
        {
            "q": "What is the federal poverty level for Nevada charity care in 2026?",
            "a": "In 2026, 200% FPL is $29,160 for a single person and $60,000 for a family of four. Nevada law does not set these as charity care limits. Each hospital picks its own, so ask for its written policy. Many use 200% FPL as a cutoff for free care.",
        },
        {
            "q": "How do I file a complaint about a Nevada hospital bill?",
            "a": "For surprise billing and insurance disputes, contact the Nevada Division of Insurance at doi.nv.gov or call 1-888-872-3234. For disputes over hospital charges or payment arrangements, contact the state's Office for Consumer Health Assistance, which includes the Bureau for Hospital Patients. For Medicaid issues, contact Nevada Medicaid, now part of the Nevada Health Authority, at nvha.nv.gov.",
        },
        {
            "q": "Are Nevada hospital prices publicly available?",
            "a": "Yes. Under CMS hospital price transparency rules (effective 2021), all Nevada hospitals must post machine-readable price files and a consumer-friendly price list online. You can also use BillKarma's hospital directory to compare Nevada hospital billing grades and markup levels before scheduling a procedure.",
        },
    ],
    "body": f"""
<p class="lead">Nevada hospital list prices can be several times what Medicare pays. But Nevada patients have real legal tools: <a href="https://www.leg.state.nv.us/nrs/nrs-439b.html" target="_blank" rel="noopener">Nevada law</a> bans surprise bills for emergency care, major hospitals must give many uninsured inpatients at least 30% off, and a state office helps with hospital billing disputes. Here&rsquo;s what every Nevada patient needs to know.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">Nevada surprise billing protections</a></li>
        <li><a href="#charity-care">Charity care: who qualifies and how to apply</a></li>
        <li><a href="#real-bill">Annotated Nevada hospital bill</a></li>
        <li><a href="#major-hospitals">Nevada hospital prices and financial help</a></li>
        <li><a href="#complaints">How to file a complaint in Nevada</a></li>
        <li><a href="#payment-plans">Payment plans and financial assistance</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. Nevada surprise billing protections</h2>

<p>Nevada passed its surprise billing law in 2019, ahead of the federal No Surprises Act. <a href="https://www.leg.state.nv.us/nrs/nrs-439b.html" target="_blank" rel="noopener">NRS 439B.745</a> says an out-of-network provider cannot collect more than your in-network copay, coinsurance or deductible for medically necessary emergency services.</p>

<p>How state and federal protections fit together:</p>

<ul>
    <li><strong>Emergency services (Nevada law)</strong>: No balance billing. The state law does not apply at critical access hospitals or to policies sold outside Nevada, but the federal act still can.</li>
    <li><strong>Non-emergency services (federal law)</strong>: At an in-network facility, the No Surprises Act limits most out-of-network bills. Anesthesiologists, radiologists and other ancillary providers cannot ask you to waive it.</li>
    <li><strong>Payment disputes</strong>: If a provider and insurer disagree, Nevada law sends them to arbitration (NRS 439B.754). The cost does not pass to you.</li>
    <li><strong>Good faith estimates (federal law)</strong>: Uninsured and self-pay patients must get a written estimate before scheduled care.</li>
</ul>

<div class="key-takeaway">
    <strong>Got a surprise bill from a Nevada hospital?</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we automatically flag balance billing violations and out-of-network charges that exceed what Nevada law allows.
</div>

<h2 id="charity-care">2. Charity care: who qualifies and how to apply</h2>

<p>Every tax-exempt hospital must have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written, public financial assistance policy</a> under IRS 501(r) rules. The rules do not set an income limit, so each hospital picks its own. Nevada law adds these rules:</p>

<ul>
    <li><strong>30% discount at major hospitals:</strong> <a href="https://www.leg.state.nv.us/nrs/nrs-439b.html" target="_blank" rel="noopener">NRS 439B.260</a> says a major hospital must cut the bill by at least 30% for an inpatient who has no insurance, does not qualify for public coverage, and makes reasonable payment arrangements within 30 days of the notice. A major hospital has 200 or more beds, alone or with its sister hospitals in the county, and is not run by the government.</li>
    <li><strong>Written notice:</strong> When you leave, the hospital must give you written notice of this discount and of any other discount policies it has (<a href="https://www.leg.state.nv.us/nrs/nrs-449a.html" target="_blank" rel="noopener">NRS 449A.118</a>).</li>
    <li><strong>Some free inpatient care:</strong> In counties with two or more hospitals, hospitals with more than 100 beds must give a set amount of free care each year to very low-income inpatients (NRS 439B.300 to 439B.320). The income limits are far below 200% FPL.</li>
</ul>

<p>The table shows typical hospital policies, not state rules:</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single Person (2026)</th><th>Family of Four (2026)</th><th>Typical Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 100% FPL</td><td>Under $14,580</td><td>Under $30,000</td><td>100% (free care)</td></tr>
        <tr><td>100&ndash;200% FPL</td><td>$14,580&ndash;$29,160</td><td>$30,000&ndash;$60,000</td><td>100% at most hospitals</td></tr>
        <tr><td>200&ndash;250% FPL</td><td>$29,160&ndash;$36,450</td><td>$60,000&ndash;$75,000</td><td>50&ndash;75% discount</td></tr>
        <tr><td>250&ndash;300% FPL</td><td>$36,450&ndash;$43,740</td><td>$75,000&ndash;$90,000</td><td>25&ndash;50% discount</td></tr>
        <tr><td>Over 300% FPL</td><td>Over $43,740</td><td>Over $90,000</td><td>Varies by hospital policy</td></tr>
    </tbody>
</table>

<p><strong>How to apply:</strong> Contact the hospital&rsquo;s financial counseling or patient accounts department. Ask specifically for the &ldquo;Financial Assistance Application&rdquo; or &ldquo;Charity Care Application.&rdquo; You will need:</p>

<ul>
    <li>Proof of income (two recent pay stubs, most recent tax return, or Social Security benefit letter)</li>
    <li>Proof of Nevada residency (utility bill, lease, or state ID)</li>
    <li>Your itemized hospital bill</li>
</ul>

<p>Apply before paying anything. Once you pay, hospitals are not required to retroactively apply assistance. Most Nevada hospitals process applications within 10&ndash;14 business days.</p>

<h2 id="real-bill">3. Annotated Nevada hospital bill</h2>

<p>Here&rsquo;s a sample ER bill from a Las Vegas&ndash;area hospital for a patient treated for kidney stones. The patient had a high-deductible plan with an out-of-network anesthesiologist.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Desert Regional Medical Center &mdash; Date of Service: 03/08/2026</div>
    <div class="line-item">
        <span>99284 &mdash; Emergency Department Level 4 visit (facility)</span>
        <span>$3,240</span>
    </div>
    <div class="line-item">
        <span>74177 &mdash; CT abdomen/pelvis with contrast</span>
        <span>$4,850</span>
    </div>
    <div class="line-item flagged">
        <span>00910 &mdash; Anesthesia (out-of-network provider) &nbsp; &#9888; <em>Potential balance bill violation &mdash; verify provider was out-of-network at in-network facility</em></span>
        <span>$2,100</span>
    </div>
    <div class="line-item flagged">
        <span>J0696 &mdash; Ketorolac injection (per dose) &nbsp; &#9888; <em>Charged $340; Medicare allowable $4.20 &mdash; markup 81x</em></span>
        <span>$340</span>
    </div>
    <div class="line-item error">
        <span>99284 &mdash; Emergency Department Level 4 (duplicate) &nbsp; &#10060; <em>Billed twice &mdash; same date, same code</em></span>
        <span>$3,240</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$13,770</span>
    </div>
</div>

<p>This bill has three issues: a potential balance billing violation from the out-of-network anesthesiologist (limited by the No Surprises Act), a 81&times; markup on a common pain medication, and a duplicate ER facility charge. Disputing all three could reduce this bill by $5,000&ndash;$6,500.</p>

{_embed(mode="markup", title="Is your Nevada hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="major-hospitals">4. Nevada hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<div class="key-takeaway">
    <strong>Choosing a Nevada hospital?</strong> Check our <a href="/hospitals/">hospital directory</a> &mdash; it shows billing transparency grades, markup levels, and charity care availability for every Nevada hospital so you can compare before you schedule.
</div>

<h2 id="complaints">5. How to file a complaint in Nevada</h2>

<p>Nevada has multiple agencies handling different types of billing complaints. Match your issue to the right agency:</p>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing / balance billing</td><td>Nevada Division of Insurance</td><td>doi.nv.gov &mdash; 1-888-872-3234</td></tr>
        <tr><td>Insurance claim denial</td><td>Nevada Division of Insurance</td><td>File online at doi.nv.gov</td></tr>
        <tr><td>Hospital charges, discounts or payment arrangements</td><td>Office for Consumer Health Assistance (Bureau for Hospital Patients)</td><td>1-888-333-1597 &mdash; <a href="https://adsd.nv.gov/programs/OCHA/" target="_blank" rel="noopener">adsd.nv.gov/programs/OCHA</a></td></tr>
        <tr><td>Medicaid billing errors</td><td>Nevada Medicaid (Nevada Health Authority)</td><td>nvha.nv.gov</td></tr>
        <tr><td>Hospital billing fraud</td><td>Nevada AG / HHS OIG</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
    </tbody>
</table>

<p>When filing a complaint, include your itemized bill, any written correspondence with the hospital, your insurance EOB (Explanation of Benefits), and a clear timeline of what happened. Most Nevada DOI complaints are acknowledged within 5 business days.</p>

<h2 id="payment-plans">6. Payment plans and financial assistance</h2>

<p>If you don&rsquo;t qualify for full charity care, ask about the 30% discount in NRS 439B.260 and set up payments within 30 days of the notice. If you and a major hospital cannot agree on fair payments, the Bureau for Hospital Patients can step in.</p>

<p>Nevada also limits hospital collections (<a href="https://www.leg.state.nv.us/nrs/nrs-449a.html" target="_blank" rel="noopener">NRS 449A.159</a>). If you have insurance or may qualify for public coverage, the hospital must wait for that decision before it collects more than your copay or deductible. Collection and interest cannot start until at least 30 days after you are mailed a bill for your share. Interest is capped at the prime rate plus 2%, and the hospital cannot add collection fees. Under IRS 501(r), nonprofit hospitals must also pause lawsuits, wage garnishment and credit reporting while a financial assistance application is pending.</p>

<p>Nevada Medicaid covers adults up to 138% FPL. The <a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">expansion started in January 2014</a>. It can also <a href="https://www.dss.nv.gov/programs/Medicaid/general-medical-information/2-general-information-2fmc/" target="_blank" rel="noopener">go back up to 3 months</a> before the month you apply, if you had medical care then and would have qualified. Federal law cuts this to 1 month for expansion adults who apply on or after January 1, 2027. Apply through the Nevada Division of Social Services at dss.nv.gov.</p>

<div class="key-takeaway">
    <strong>Not sure what your bill should cost?</strong> Use our <a href="/calculator">free calculator</a> to look up what Medicare pays for any procedure on your Nevada hospital bill &mdash; then use that as your baseline for negotiation.
</div>

<h2 id="case-studies">7. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Las Vegas ER balance bill overturned under Nevada law</h3>
    <p>A patient treated at a Las Vegas in-network hospital received a $2,800 bill from an out-of-network emergency physician. Under NRS 439B.745, out-of-network providers of emergency care cannot bill beyond the patient&rsquo;s in-network cost-sharing. The patient filed a complaint with the Nevada Division of Insurance.</p>
    <p>The DOI confirmed the violation and required the provider to reprocess the claim at the in-network rate. <strong>Total savings: $2,400.</strong></p>
</div>

<div class="case-study">
    <h3>Reno patient approved for Renown Health charity care</h3>
    <p>An uninsured Reno resident earning $22,000/year (151% FPL) received a $14,200 bill after a three-day hospitalization for pneumonia. After submitting two pay stubs and a utility bill, the patient applied for Renown&rsquo;s financial assistance program, which covers 100% for patients under 200% FPL.</p>
    <p>The application was approved in 11 days. <strong>Total bill eliminated: $14,200.</strong></p>
</div>

<div class="case-study">
    <h3>Surprise anesthesia bill resolved through arbitration</h3>
    <p>A Las Vegas patient received a scheduled knee surgery at an in-network facility. The anesthesiologist was out-of-network and billed $4,100 beyond the patient&rsquo;s in-network cost-sharing. The patient&rsquo;s insurer and the anesthesiologist were required to settle the payment through the federal independent dispute resolution process.</p>
    <p>The arbitrator sided with the insurer&rsquo;s payment rate. <strong>Patient liability reduced to in-network copay: savings of $3,650.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does Nevada have surprise billing protections?</h3>
        <p>Yes. A 2019 Nevada law (NRS 439B.745) says out-of-network providers cannot collect more than your in-network cost-sharing for medically necessary emergency care. The federal No Surprises Act adds protection for most out-of-network care at in-network facilities. File complaints with the Nevada Division of Insurance at doi.nv.gov.</p>
    </div>
    <div class="faq-item">
        <h3>How do I apply for charity care at a Nevada hospital?</h3>
        <p>Ask the hospital&rsquo;s financial assistance office for an application. Bring proof of income and Nevada residency. Each hospital sets its own income limits in a written policy. Nevada law also makes major hospitals cut the bill by at least 30% for many uninsured inpatients who set up payments within 30 days of the notice (NRS 439B.260).</p>
    </div>
    <div class="faq-item">
        <h3>What is the federal poverty level for Nevada charity care in 2026?</h3>
        <p>In 2026, 200% FPL is $29,160 for a single person and $60,000 for a family of four. Nevada law does not set these as charity care limits. Each hospital picks its own, so ask for its written policy.</p>
    </div>
    <div class="faq-item">
        <h3>How do I file a complaint about a Nevada hospital bill?</h3>
        <p>For surprise billing and insurance disputes, contact the Nevada Division of Insurance at doi.nv.gov or 1-888-872-3234. For disputes over hospital charges or payment arrangements, contact the <a href="https://adsd.nv.gov/programs/OCHA/" target="_blank" rel="noopener">Office for Consumer Health Assistance</a>. For Medicaid billing errors, contact Nevada Medicaid at nvha.nv.gov.</p>
    </div>
    <div class="faq-item">
        <h3>Are Nevada hospital prices publicly available?</h3>
        <p>Yes. Under CMS hospital price transparency rules, all Nevada hospitals must post machine-readable price files and a consumer-friendly price list online. You can also use BillKarma&rsquo;s <a href="/hospitals/">hospital directory</a> to compare Nevada hospital billing grades and markup levels before scheduling a procedure.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.leg.state.nv.us/nrs/nrs-439b.html" target="_blank" rel="noopener">NRS 439B.700 to 439B.760: Nevada limits on out-of-network emergency billing</a></li>
    <li><a href="https://doi.nv.gov/Consumers/" target="_blank" rel="noopener">Nevada Division of Insurance: Consumers</a></li>
    <li><a href="https://www.leg.state.nv.us/nrs/nrs-439b.html" target="_blank" rel="noopener">NRS 439B.260: 30% discount for uninsured inpatients at major hospitals</a></li>
    <li><a href="https://www.leg.state.nv.us/nrs/nrs-449a.html" target="_blank" rel="noopener">NRS 449A.118 and 449A.159: Discount notices and hospital collection limits</a></li>
    <li><a href="https://www.leg.state.nv.us/nrs/nrs-232.html" target="_blank" rel="noopener">NRS 232.462: Bureau for Hospital Patients</a></li>
    <li><a href="https://adsd.nv.gov/programs/OCHA/" target="_blank" rel="noopener">Nevada Office for Consumer Health Assistance</a></li>
    <li><a href="https://www.nvha.nv.gov/" target="_blank" rel="noopener">Nevada Health Authority (Nevada Medicaid)</a></li>
    <li><a href="https://www.cms.gov/priorities/key-initiatives/hospital-price-transparency" target="_blank" rel="noopener">CMS: Hospital Price Transparency</a></li>
    <li><a href="https://www.kff.org/private-insurance/surprise-medical-bills-new-protections-for-consumers-take-effect-in-2022/" target="_blank" rel="noopener">KFF: Surprise Medical Bills: New Protections for Consumers</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
</ul>
""",
})
