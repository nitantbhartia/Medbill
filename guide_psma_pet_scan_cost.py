"""Guide: PSMA PET Scan Cost: Why the Tracer Is Billed Separately."""

from guides import register

register("psma-pet-scan-cost", {
    "title": "PSMA PET Scan Cost: Pylarify Bills and What to Check",
    "meta_description": "A PSMA PET scan bill has three parts: the scan, the tracer and the reading. See how Pylarify is billed per millicurie, Medicare's 2026 fee and 2027 rules.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Procedure Costs",
    "faqs": [
        {
            "q": "Is a PSMA PET scan the same as a regular PET scan?",
            "a": "The scanner is the same. The tracer is different. A standard cancer PET uses a sugar-based tracer called FDG. A PSMA PET uses a tracer that attaches to a protein found on prostate cancer cells. The PSMA tracer is billed as its own line and can be the largest charge on the bill.",
        },
        {
            "q": "Is Pylarify cheaper than Illuccix or Posluma?",
            "a": "You can’t tell from one number, because the number of units billed per scan can differ by tracer. On one Medicare contractor’s 2026 fee list, Pylarify is $722.20 per unit, Posluma $782.47 and Illuccix $1,236.67. Your doctor and the imaging site usually choose the tracer based on what the site stocks.",
        },
        {
            "q": "Can I get a price before the scan?",
            "a": "Yes. Ask the imaging site for a written estimate that lists the scan code, the tracer code and number of units, and the reading fee. If you’re uninsured or paying yourself, ask for a good faith estimate.",
        },
        {
            "q": "My insurer paid for the scan but denied the tracer. What should I do?",
            "a": "Ask the insurer for the denial reason in writing. Common causes are a missing prior authorization for the tracer code or a unit count the insurer questions. Ask the imaging site to correct and resubmit, and appeal if the denial stands. The scan can’t be done without the tracer, which is a strong point in an appeal.",
        },
    ],
    "body": """
<p class="lead">A PSMA PET scan with Pylarify is billed in three parts: the scan itself, the radioactive tracer and the doctor who reads the images. The tracer is often the largest line. One Medicare contractor&rsquo;s 2026 fee for Pylarify is $722.20 per millicurie, and a standard dose is about 9 millicuries.</p>

<p>We can&rsquo;t give one national price, because hospitals and imaging centers set their own charges and insurers negotiate their own rates. What this guide can do is show how the bill is built so you can check yours.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#what-it-is">What the scan is for</a></li>
        <li><a href="#three-lines">The three lines on the bill</a></li>
        <li><a href="#medicare-math">What Medicare&rsquo;s numbers look like</a></li>
        <li><a href="#hospital-2027">At a hospital in 2027: the tracer stays a separate payment</a></li>
        <li><a href="#before">Questions to ask before the scan</a></li>
        <li><a href="#after">Checks to run on the bill afterward</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="what-it-is">What the scan is for</h2>

<p>PSMA stands for prostate-specific membrane antigen, a protein on prostate cancer cells. <a href="https://www.pylarify.com/" target="_blank" rel="noopener">Pylarify&rsquo;s label</a> covers PET imaging in men with prostate cancer in two situations: suspected spread before a first definitive treatment, and suspected return of the cancer based on a rising PSA blood level.</p>

<h2 id="three-lines">The three lines on the bill</h2>

<table>
    <thead><tr><th>Line</th><th>Code you may see</th><th>What it is</th></tr></thead>
    <tbody>
        <tr><td>The scan</td><td>CPT 78815 (skull base to mid-thigh) or 78816 (whole body)</td><td>Use of the PET/CT scanner and staff</td></tr>
        <tr><td>The tracer</td><td>A9595 for Pylarify, A9596 for Illuccix, A9608 for Posluma</td><td>The radioactive drug injected before the scan</td></tr>
        <tr><td>The reading</td><td>The same scan code from a radiology or nuclear medicine group, often on a separate bill</td><td>The doctor&rsquo;s interpretation and report</td></tr>
    </tbody>
</table>

<p>The tracer code is billed in units. For Pylarify, <a href="https://www.cms.gov/files/document/r13983cp.pdf" target="_blank" rel="noopener">CMS defines one unit of A9595</a> as one millicurie, a measure of radioactivity. A newer version, Pylarify TruVu, has had its own code, A9613, since October 2026, also billed per millicurie. The <a href="https://medicaid.ncdhhs.gov/blog/2023/03/27/piflufolastat-f18-injection-intravenous-use-pylarifyr-hcpcs-code-a9595-piflufolastat-f-18-diagnostic" target="_blank" rel="noopener">recommended dose is 9 millicuries</a>, with an acceptable range of 8 to 10. So a Pylarify line should usually show 8, 9 or 10 units.</p>

<div class="key-takeaway">
    <h3>Check the unit count first</h3>
    <p>A tracer line with far more than 10 units of A9595 is worth a question. <a href="/scan">Upload the bill for a free check</a> of each line against Medicare rates.</p>
</div>

<h2 id="medicare-math">What Medicare&rsquo;s numbers look like</h2>

<p>Noridian, one of the contractors that processes Medicare claims, publishes a <a href="https://med.noridianmedicare.com/web/jeb/fees-news/fee-schedules/radiopharmaceutical-fees" target="_blank" rel="noopener">radiopharmaceutical fee schedule</a> for doctor&rsquo;s offices and imaging centers. As of December 15, 2026, it lists $722.20 for A9595 effective January 1, 2026. It notes that a listed fee does not guarantee coverage.</p>

<div class="bill-example">
<p><strong>Example (using that fee, tracer only).</strong> A Medicare patient gets a 9-millicurie dose at an independent imaging center.</p>
<table>
    <thead><tr><th>Step</th><th>Amount</th></tr></thead>
    <tbody>
        <tr><td>9 units &times; $722.20</td><td>$6,499.80</td></tr>
        <tr><td>Patient&rsquo;s 20% coinsurance, after the Part B deductible</td><td>$1,299.96</td></tr>
    </tbody>
</table>
<p>The scan and the reading are billed on top of this, each with its own 20%. A Medigap or other secondary plan may cover some or all of the coinsurance.</p>
</div>

<p>The 20% figure comes from <a href="https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests" target="_blank" rel="noopener">Medicare&rsquo;s page on diagnostic tests</a>, which lists PET scans among them. It adds that at a hospital outpatient department you pay the hospital a copayment that may be more than 20%, though in most cases not more than the Part A hospital deductible.</p>

<p>Is the scan covered at all? Medicare has no single national rule for PSMA PET. Its <a href="https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?NCDId=211" target="_blank" rel="noopener">national PET policy</a> leaves uses not named in a national decision to the regional contractors. Ask the imaging site whether your diagnosis meets the local contractor&rsquo;s policy before you go.</p>

<h2 id="hospital-2027">At a hospital in 2027: the tracer stays a separate payment</h2>

<p>For years Medicare folded the cost of diagnostic tracers into its payment for the scan at hospital outpatient departments. <a href="https://www.cms.gov/newsroom/fact-sheets/cy-2025-medicare-hospital-outpatient-prospective-payment-system-and-ambulatory-surgical-center-0" target="_blank" rel="noopener">CMS said</a> that amount might not cover certain high-cost tracers, so starting in 2025 it began paying separately for those above a per-day cost threshold.</p>

<p>The threshold started at $630. According to the <a href="https://www.hfma.org/wp-content/uploads/2026/11/510160-CY-2027-OPPS-ASC-Final-Rule-Summary.pdf" target="_blank" rel="noopener">Healthcare Financial Management Association&rsquo;s summary</a> of the 2027 final rule, it is $635 for 2027, and Medicare bases the payment on hospitals&rsquo; average reported cost for each tracer. At the fee listed above, a single 9-millicurie Pylarify dose is well over that threshold.</p>

<p>For patients, it means a hospital&rsquo;s Medicare claim for a PSMA PET shows the tracer as its own paid line, with its own coinsurance. CMS said the change should address challenges patients faced in getting scans that use higher-cost tracers.</p>

<div class="key-takeaway">
    <h3>Hospital or imaging center?</h3>
    <p>The same scan can be billed very differently depending on where it&rsquo;s done. Our <a href="/guides/pet-scan-cost/">PET scan cost guide</a> compares settings, and <a href="/hospitals/">hospital pages</a> show how local hospitals price care.</p>
</div>

<h2 id="before">Questions to ask before the scan</h2>

<ol>
    <li><strong>&ldquo;Is prior authorization approved for both the scan code and the tracer code?&rdquo;</strong> Get the authorization number. See <a href="/guides/prior-authorization/">how prior authorization works</a>.</li>
    <li><strong>&ldquo;Which tracer will you use, and how many units will you bill?&rdquo;</strong></li>
    <li><strong>&ldquo;Is the reading doctor in my network?&rdquo;</strong> The reader often bills separately.</li>
    <li><strong>&ldquo;Is this location billed as a hospital outpatient department?&rdquo;</strong> If yes, ask what the facility charge will be.</li>
    <li><strong>&ldquo;Can I have a written estimate of my share?&rdquo;</strong></li>
</ol>

<h2 id="after">Checks to run on the bill afterward</h2>

<ul>
    <li><strong>Tracer units.</strong> Compare the units with the dose in your imaging report. Reports usually state the millicuries injected.</li>
    <li><strong>One tracer line.</strong> The tracer should be charged once per scan.</li>
    <li><strong>Scan code matches the scan.</strong> A skull-base-to-mid-thigh scan is 78815. Whole body is 78816.</li>
    <li><strong>One scan charge and one reading charge.</strong> The hospital and the reading doctor may each use the same code, which is normal. Two facility charges for the same scan is not.</li>
    <li><strong>The insurer&rsquo;s statement agrees.</strong> Match each line to your explanation of benefits before paying.</li>
</ul>

<p>If something doesn&rsquo;t match, ask for an <a href="/guides/how-to-get-itemized-hospital-bill/">itemized bill</a> and question the line in writing.</p>

<div class="key-takeaway">
    <h3>A large bill during cancer care</h3>
    <p>Many hospitals discount or forgive bills based on income, and the limits are higher than most people expect. Try the <a href="/calculator">free financial assistance calculator</a>, and see our guide to <a href="/guides/cancer-treatment-billing/">cancer treatment billing</a>.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Is a PSMA PET scan the same as a regular PET scan?</h3>
        <p>The scanner is the same. The tracer is different. A standard cancer PET uses a sugar-based tracer called FDG. A PSMA PET uses a tracer that attaches to a protein found on prostate cancer cells. The PSMA tracer is billed as its own line and can be the largest charge on the bill.</p>
    </div>
    <div class="faq-item">
        <h3>Is Pylarify cheaper than Illuccix or Posluma?</h3>
        <p>You can’t tell from one number, because the number of units billed per scan can differ by tracer. On one Medicare contractor’s 2026 fee list, Pylarify is $722.20 per unit, Posluma $782.47 and Illuccix $1,236.67. Your doctor and the imaging site usually choose the tracer based on what the site stocks.</p>
    </div>
    <div class="faq-item">
        <h3>Can I get a price before the scan?</h3>
        <p>Yes. Ask the imaging site for a written estimate that lists the scan code, the tracer code and number of units, and the reading fee. If you’re uninsured or paying yourself, ask for a good faith estimate.</p>
    </div>
    <div class="faq-item">
        <h3>My insurer paid for the scan but denied the tracer. What should I do?</h3>
        <p>Ask the insurer for the denial reason in writing. Common causes are a missing prior authorization for the tracer code or a unit count the insurer questions. Ask the imaging site to correct and resubmit, and appeal if the denial stands. The scan can’t be done without the tracer, which is a strong point in an appeal.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/files/document/r13983cp.pdf" target="_blank" rel="noopener">CMS &mdash; October 2026 Ambulatory Surgical Center Update (PDF), HCPCS Descriptors</a></li>
    <li><a href="https://med.noridianmedicare.com/web/jeb/fees-news/fee-schedules/radiopharmaceutical-fees" target="_blank" rel="noopener">Noridian Medicare &mdash; Radiopharmaceutical Fee Schedule (JE Part B)</a></li>
    <li><a href="https://medicaid.ncdhhs.gov/blog/2023/03/27/piflufolastat-f18-injection-intravenous-use-pylarifyr-hcpcs-code-a9595-piflufolastat-f-18-diagnostic" target="_blank" rel="noopener">NC Medicaid &mdash; Pylarify HCPCS Code A9595 Billing Guidelines</a></li>
    <li><a href="https://www.pylarify.com/" target="_blank" rel="noopener">Lantheus &mdash; Pylarify Indication</a></li>
    <li><a href="https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests" target="_blank" rel="noopener">Medicare.gov &mdash; Diagnostic Non-Laboratory Tests</a></li>
    <li><a href="https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?NCDId=211" target="_blank" rel="noopener">CMS &mdash; National Coverage Determination 220.6, PET Scans</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/cy-2025-medicare-hospital-outpatient-prospective-payment-system-and-ambulatory-surgical-center-0" target="_blank" rel="noopener">CMS &mdash; CY 2025 Hospital Outpatient Final Rule Fact Sheet</a></li>
    <li><a href="https://www.hfma.org/wp-content/uploads/2026/11/510160-CY-2027-OPPS-ASC-Final-Rule-Summary.pdf" target="_blank" rel="noopener">HFMA &mdash; CY 2027 OPPS/ASC Final Rule Summary (PDF)</a></li>
    <li><a href="https://www.siemens-healthineers.com/en-us/molecular-imaging/radiopharma/mi-pet-source/reimbursement" target="_blank" rel="noopener">Siemens Healthineers &mdash; PET Reimbursement Codes</a></li>
</ul>
""",
})
