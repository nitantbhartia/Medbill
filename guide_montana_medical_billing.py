"""Guide: Montana Medical Billing Laws & Patient Rights."""

from guides import register, _embed

register("montana-medical-billing", {
    "title": "Montana Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Montana nonprofit hospitals must have a financial help policy, and debt lawsuits now have a 6-year limit. Learn your rights and how to dispute a bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "How long does a hospital have to sue me for a medical debt in Montana?",
            "a": "A hospital has 6 years to sue on a written contract under MCA §27-2-202. The limit used to be 8 years. A 2025 law cut it to 6 years for lawsuits filed on or after October 1, 2025. Other contracts have a 5-year limit. The clock generally starts when the debt became due. A part payment or a signed, written statement that you owe the debt can restart it (MCA §27-2-409). Consult Montana Legal Services at montanalegalservices.org before acting on any old medical debt.",
        },
        {
            "q": "Does Montana have surprise billing protections?",
            "a": "Yes, mostly under federal law. The No Surprises Act limits you to in-network cost-sharing for emergencies and most out-of-network care at in-network facilities. Montana has its own law for some air ambulance bills (MCA §33-2-2302). For help, call the federal help desk at 1-800-985-3059 or the Montana Commissioner of Securities and Insurance at 1-800-332-6148.",
        },
        {
            "q": "Does Montana have Medicaid expansion?",
            "a": "Yes. Montana expanded Medicaid in January 2016 through the HELP (Health and Economic Livelihood Partnership) Act, covering adults up to 138% of the federal poverty level. In 2026, that is approximately $20,783 for a single person. Montana Medicaid (Healthy Montana Kids Plus and adult expansion) is administered by the Department of Public Health and Human Services. Apply at dphhs.mt.gov/MontanaHealthcarePrograms or call 1-800-362-8312.",
        },
        {
            "q": "What is a Critical Access Hospital (CAH) and why do they charge more in Montana?",
            "a": "A Critical Access Hospital (CAH) is a rural hospital that has received special Medicare designation for having fewer than 25 inpatient beds, being more than 35 miles from another hospital, and providing 24/7 emergency services. Montana has many CAHs due to its rural geography. CAHs receive cost-based Medicare reimbursement rather than standard DRG rates.",
        },
        {
            "q": "How much can a creditor garnish from my paycheck in Montana?",
            "a": "Under MCA §25-13-614, a creditor can take the lesser of 25% of your disposable weekly earnings or the amount above 30 times the federal minimum wage. A hospital must first sue you and obtain a court judgment before any garnishment can occur. Montana also has protections for certain property, including homestead exemptions. Contact Montana Legal Services at montanalegalservices.org for free legal help if you are facing wage garnishment for medical debt.",
        },
    ],
    "body": f"""
<p class="lead">Montana hospital list prices can be several times what Medicare pays. Montana patients have federal surprise billing protections, a HELP Act Medicaid expansion since 2016, and required financial assistance policies at nonprofit hospitals. The time limit to sue on a written contract is now 6 years, down from 8. Here&rsquo;s everything Montana patients need to know.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">Surprise billing protections in Montana</a></li>
        <li><a href="#charity-care">Charity care: who qualifies and how to apply</a></li>
        <li><a href="#real-bill">Annotated Montana hospital bill</a></li>
        <li><a href="#cah">Critical Access Hospitals: why rural Montana bills are higher</a></li>
        <li><a href="#major-hospitals">Montana hospital prices and financial help</a></li>
        <li><a href="#medicaid">Montana Medicaid HELP Act expansion</a></li>
        <li><a href="#complaints">How to file a complaint in Montana</a></li>
        <li><a href="#sol">Statute of limitations and debt collection</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. Surprise billing protections in Montana</h2>

<p>In Montana, your main protection is the federal No Surprises Act. The state law we found is narrower. It covers emergency trips by certain out-of-network air ambulances: your insurer must take on the extra charges, and you owe only your normal cost-sharing (<a href="https://mca.legmt.gov/bills/mca/title_0330/chapter_0020/part_0230/section_0020/0330-0020-0230-0020.html" target="_blank" rel="noopener">MCA §33-2-2302</a>). The federal act works like this:</p>

<ul>
    <li><strong>Emergency services</strong>: You owe only your in-network cost-sharing, even if the hospital or doctor is out-of-network. Ground ambulances are not covered.</li>
    <li><strong>Non-emergency care at in-network facilities</strong>: Most out-of-network providers cannot balance bill you without written notice and your signed consent. Ancillary providers, such as anesthesiologists and radiologists, cannot ask you to waive this protection.</li>
    <li><strong>Good Faith Estimates</strong>: Uninsured or self-pay patients must receive a written cost estimate before scheduled services. Disputes for bills more than $400 above the estimate go through the Patient-Provider Dispute Resolution process.</li>
    <li><strong>Self-insured employer plans</strong>: Covered by the federal NSA, enforced by the U.S. Department of Labor.</li>
</ul>

<p>File No Surprises Act complaints at cms.gov/nosurprises or call 1-800-985-3059. For help with an insurer, contact the Montana Commissioner of Securities and Insurance at csimt.gov or 1-800-332-6148.</p>

<div class="key-takeaway">
    <strong>Got a surprise bill from a Montana hospital?</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we flag balance billing violations, duplicate charges, and line items overpriced relative to Medicare rates, including rural CAH-specific markups.
</div>

<h2 id="charity-care">2. Charity care: who qualifies and how to apply</h2>

<p>Montana law (<a href="https://mca.legmt.gov/bills/mca/title_0500/chapter_0050/part_0010/section_0210/0500-0050-0010-0210.html" target="_blank" rel="noopener">MCA §50-5-121</a>) requires nonprofit hospitals to have a written financial assistance policy, follow it, and make it public. The policy must meet federal and state health department standards. No hospital may transfer you because you cannot pay. The law does not set income limits, so each hospital picks its own. Federal IRS 501(r) rules also apply. The major Montana health systems &mdash; Billings Clinic, SCL Health (Benefis), and Providence Montana &mdash; all offer financial assistance programs.</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single Person (2026)</th><th>Family of Four (2026)</th><th>Typical Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 100% FPL</td><td>Under $15,060</td><td>Under $31,200</td><td>100% (free care)</td></tr>
        <tr><td>100&ndash;200% FPL</td><td>$15,060&ndash;$30,120</td><td>$31,200&ndash;$62,400</td><td>100% at most Montana nonprofits</td></tr>
        <tr><td>200&ndash;300% FPL</td><td>$30,120&ndash;$45,180</td><td>$62,400&ndash;$93,600</td><td>50&ndash;75% discount</td></tr>
        <tr><td>300&ndash;400% FPL</td><td>$45,180&ndash;$60,240</td><td>$93,600&ndash;$124,800</td><td>25&ndash;50% discount (varies)</td></tr>
        <tr><td>Over 400% FPL</td><td>Over $60,240</td><td>Over $124,800</td><td>Negotiate directly; payment plans available</td></tr>
    </tbody>
</table>

<p><strong>How to apply:</strong> Contact the hospital&rsquo;s financial counseling or social services department before making any payments. Ask for the &ldquo;Financial Assistance Application&rdquo; or &ldquo;Charity Care Application.&rdquo; Bring:</p>

<ul>
    <li>Two recent pay stubs or your most recent federal tax return</li>
    <li>Proof of Montana residency (utility bill, lease agreement, or Montana ID)</li>
    <li>Your itemized hospital bill</li>
    <li>Documentation of extraordinary expenses (other medical costs, housing, childcare)</li>
</ul>

<p>Apply before paying anything. Under IRS 501(r), nonprofit hospitals cannot pursue aggressive collection (lawsuits, garnishment, credit reporting) while a financial assistance application is pending. Most Montana hospitals process applications within 10&ndash;21 business days.</p>

<h2 id="real-bill">3. Annotated Montana hospital bill</h2>

<p>Here&rsquo;s a sample ER bill from a Billings hospital for a patient treated for a kidney stone. The patient had in-network commercial insurance.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Billings Clinic &mdash; Date of Service: 02/20/2026</div>
    <div class="line-item">
        <span>99284 &mdash; Emergency Department Level 4 visit (facility)</span>
        <span>$3,480</span>
    </div>
    <div class="line-item">
        <span>74177 &mdash; CT abdomen/pelvis with contrast</span>
        <span>$5,200</span>
    </div>
    <div class="line-item flagged">
        <span>J2175 &mdash; Meperidine (Demerol) injection &nbsp; &#9888; <em>Charged $780; Medicare allowable $1.84 &mdash; markup 424×</em></span>
        <span>$780</span>
    </div>
    <div class="line-item flagged">
        <span>J2550 &mdash; Promethazine injection &nbsp; &#9888; <em>Charged $460; Medicare allowable $0.52 &mdash; markup 885×</em></span>
        <span>$460</span>
    </div>
    <div class="line-item error">
        <span>99284 &mdash; Emergency Department Level 4 (duplicate charge) &nbsp; &#10060; <em>Billed twice &mdash; same date, same code</em></span>
        <span>$3,480</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$13,400</span>
    </div>
</div>

<p>This bill has a duplicate ER charge and two severely inflated medication charges &mdash; promethazine at 885&times; the Medicare allowable is egregious even by hospital billing standards. Disputing the duplicate charge and negotiating the medication markups to reasonable levels could reduce this bill by $4,500&ndash;$5,500.</p>

{_embed(mode="markup", title="Is your Montana hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="cah">4. Critical Access Hospitals: why rural Montana bills are higher</h2>

<p>Montana has more Critical Access Hospitals (CAHs) per capita than most states, reflecting its vast rural geography. A CAH is designated by CMS for rural hospitals with fewer than 25 inpatient beds, located at least 35 miles from another hospital, providing round-the-clock emergency services.</p>

<p>CAHs receive cost-based Medicare reimbursement (101% of allowable costs) rather than standard prospective payment rates. This different payment structure leads to higher charge rates for private patients:</p>

<ul>
    
    
    <li>Some remote Montana CAHs exceed 7&times; Medicare for certain procedures</li>
    <li>Common CAH issues: limited price transparency, fewer financial assistance staff, and patients who live far from any alternative facility</li>
</ul>

<div class="key-takeaway">
    <strong>Received a bill from a rural Montana CAH?</strong> Use our <a href="/hospitals/">hospital directory</a> to look up that hospital&rsquo;s billing grade and financial assistance policy &mdash; rural Montana patients have the same charity care rights as urban patients under IRS 501(r).
</div>

<h2 id="major-hospitals">5. Montana hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<h2 id="medicaid">6. Montana Medicaid HELP Act expansion</h2>

<p>Montana expanded Medicaid in January 2016 under the <a href="https://mca.legmt.gov/bills/mca/title_0530/chapter_0060/part_0130/section_0010/0530-0060-0130-0010.html" target="_blank" rel="noopener">HELP (Health and Economic Livelihood Partnership) Act</a>, covering adults aged 19&ndash;64 up to 138% FPL. In 2025, lawmakers <a href="https://nbcmontana.com/news/local/without-fanfare-gianforte-signs-bill-to-continue-medicaid-expansion-program" target="_blank" rel="noopener">removed the program&rsquo;s end date</a> by passing House Bill 245.</p>

<p>In 2026, 138% FPL thresholds in Montana are approximately:</p>
<ul>
    <li>$20,783 for a single person</li>
    <li>$28,208 for a family of two</li>
    <li>$35,633 for a family of three</li>
    <li>$43,056 for a family of four</li>
</ul>

<p>Apply through Montana DPHHS at dphhs.mt.gov/MontanaHealthcarePrograms, at any county DPHHS office, or by calling 1-800-362-8312. Montana Medicaid can go back up to 3 months before you apply, if you ask for it on your application. From January 1, 2027, <a href="https://dphhs.mt.gov/medicaidchanges" target="_blank" rel="noopener">the limit drops</a> to 1 month for expansion adults and 2 months for most other groups.</p>

<h2 id="complaints">7. How to file a complaint in Montana</h2>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing / balance billing</td><td>Montana Commissioner of Securities &amp; Insurance</td><td>csimt.gov &mdash; 1-800-332-6148</td></tr>
        <tr><td>Insurance claim denial</td><td>Montana CSI</td><td>File online at csimt.gov</td></tr>
        <tr><td>Charity care denial / hospital billing</td><td>Montana DPHHS / Attorney General</td><td>dphhs.mt.gov &mdash; dojmt.gov/consumer</td></tr>
        <tr><td>Medicaid billing errors</td><td>Montana DPHHS / Medicaid</td><td>dphhs.mt.gov/MontanaHealthcarePrograms</td></tr>
        <tr><td>Hospital billing fraud</td><td>HHS OIG</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
    </tbody>
</table>

<p>Include your itemized bill, EOB (if applicable), and a written timeline of events with any complaint. Montana CSI complaints are typically acknowledged within 5&ndash;10 business days.</p>

<h2 id="sol">8. Statute of limitations and debt collection</h2>

<p>Under <a href="https://mca.legmt.gov/bills/mca/title_0270/chapter_0020/part_0020/section_0020/0270-0020-0020-0020.html" target="_blank" rel="noopener">MCA §27-2-202</a>, a creditor has <strong>6 years</strong> to sue on a written contract and 5 years on other contracts. The limit for written contracts used to be 8 years. <a href="https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0174.pdf" target="_blank" rel="noopener">A 2025 law</a> cut it to 6 for lawsuits filed on or after October 1, 2025. Many older web pages still say 8. The clock generally starts when the debt became due, so check the date.</p>

<p><strong>Key considerations:</strong></p>
<ul>
    <li>A part payment, even a small one, can restart the clock (<a href="https://mca.legmt.gov/bills/mca/title_0270/chapter_0020/part_0040/section_0090/0270-0020-0040-0090.html" target="_blank" rel="noopener">MCA §27-2-409</a>).</li>
    <li>A signed, written statement that you owe the debt can also restart it.</li>
    <li>Wage garnishment is capped at the lesser of 25% of disposable weekly earnings or the amount above 30 times the federal minimum wage (<a href="https://mca.legmt.gov/bills/mca/title_0250/chapter_0130/part_0060/section_0140/0250-0130-0060-0140.html" target="_blank" rel="noopener">MCA §25-13-614</a>).</li>
    <li>Montana&rsquo;s homestead exemption was $350,000 in 2021 and rises 4% each year (<a href="https://mca.legmt.gov/bills/mca/title_0700/chapter_0320/part_0010/section_0040/0700-0320-0010-0040.html" target="_blank" rel="noopener">MCA §70-32-104</a>). That works out to about $425,800 in 2026.</li>
    <li>Hospitals must obtain a court judgment before garnishing wages or placing liens on property.</li>
</ul>

<p>Contact Montana Legal Services Association at montanalegalservices.org (1-800-666-6899) for free legal help if you are facing collection, garnishment, or need help understanding an old debt.</p>

<h2 id="case-studies">9. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Billings patient disputes 885× promethazine markup</h3>
    <p>A Billings patient with commercial insurance received a $13,400 ER bill that included $460 for a single promethazine injection &mdash; 885 times the Medicare allowable of $0.52. After uploading the bill to BillKarma and identifying the markup, the patient sent a written dispute to Billings Clinic billing, citing the Medicare rate, the 885&times; markup, and requesting an itemized cost justification.</p>
    <p>The hospital reduced the promethazine charge to a reasonable cost-based amount. Combined with correction of a duplicate ER charge, <strong>total bill reduction: $4,680.</strong></p>
</div>

<div class="case-study">
    <h3>Rural Montana CAH patient applies for HELP Act Medicaid after hospitalization</h3>
    <p>An uninsured Havre resident earning $19,500/year (approximately 130% FPL) was hospitalized for two days at Northern Montana Hospital (a CAH) after a diabetic emergency and received a $26,000 bill. A hospital financial counselor recommended applying for Montana Medicaid under the HELP Act expansion.</p>
    <p>The patient applied through DPHHS and qualified under Medicaid expansion. Because the application was submitted within 90 days of the hospitalization, Medicaid was approved retroactively and the entire bill was covered. <strong>Total bill covered: $26,000.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long does a hospital have to sue me for a medical debt in Montana?</h3>
        <p>A hospital has 6 years to sue on a written contract under MCA §27-2-202. It was 8 years until a 2025 law changed it for lawsuits filed on or after October 1, 2025. A part payment or a signed, written statement that you owe the debt can restart the clock. Contact Montana Legal Services at montanalegalservices.org for free help with old debts.</p>
    </div>
    <div class="faq-item">
        <h3>Does Montana have surprise billing protections?</h3>
        <p>Yes, mostly under the federal No Surprises Act. It covers emergencies and most out-of-network care at in-network facilities. Montana&rsquo;s own law covers some air ambulance bills (MCA §33-2-2302). Call the federal help desk at 1-800-985-3059 or the Montana Commissioner of Securities and Insurance at 1-800-332-6148.</p>
    </div>
    <div class="faq-item">
        <h3>Does Montana have Medicaid expansion?</h3>
        <p>Yes. Montana expanded Medicaid in January 2016 under the HELP Act, covering adults up to 138% FPL &mdash; approximately $20,783 for a single person in 2026. Coverage can go back up to 3 months. From January 1, 2027, that drops to 1 month for expansion adults. Apply at dphhs.mt.gov/MontanaHealthcarePrograms or call 1-800-362-8312.</p>
    </div>
    <div class="faq-item">
        <h3>What is a Critical Access Hospital and why do they charge more?</h3>
        <p>Critical Access Hospitals are rural hospitals with fewer than 25 beds, more than 35 miles from another hospital, with 24/7 emergency services. Montana has many CAHs due to its rural geography. They receive cost-based Medicare reimbursement and tend to charge private patients more. CAH patients have the same charity care rights as urban patients.</p>
    </div>
    <div class="faq-item">
        <h3>How much can a creditor garnish from my paycheck in Montana?</h3>
        <p>A creditor can take the lesser of 25% of disposable weekly earnings or the amount above 30 times the federal minimum wage (MCA §25-13-614). A hospital must first obtain a court judgment before garnishing. Montana&rsquo;s homestead exemption protects about $425,800 of home value in 2026. Contact Montana Legal Services at montanalegalservices.org for free help if facing garnishment.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://mca.legmt.gov/bills/mca/title_0270/chapter_0020/part_0020/section_0020/0270-0020-0020-0020.html" target="_blank" rel="noopener">MCA §27-2-202: Time limit to sue on contracts</a></li>
    <li><a href="https://mca.legmt.gov/bills/mca/title_0500/chapter_0050/part_0010/section_0210/0500-0050-0010-0210.html" target="_blank" rel="noopener">MCA §50-5-121: Hospital financial assistance policies</a></li>
    <li><a href="https://mca.legmt.gov/bills/mca/title_0330/chapter_0020/part_0230/section_0020/0330-0020-0230-0020.html" target="_blank" rel="noopener">MCA §33-2-2302: Air ambulance bills</a></li>
    <li><a href="https://mca.legmt.gov/bills/mca/title_0250/chapter_0130/part_0060/section_0140/0250-0130-0060-0140.html" target="_blank" rel="noopener">MCA §25-13-614: Wage garnishment limits</a></li>
    <li><a href="https://mca.legmt.gov/bills/mca/title_0700/chapter_0320/part_0010/section_0040/0700-0320-0010-0040.html" target="_blank" rel="noopener">MCA §70-32-104: Homestead exemption amount</a></li>
    <li><a href="https://dphhs.mt.gov/medicaidchanges" target="_blank" rel="noopener">Montana DPHHS: Changes to Medicaid</a></li>
    <li><a href="https://csimt.gov/your-insurance/" target="_blank" rel="noopener">Montana Commissioner of Securities and Insurance: Your Insurance</a></li>
    <li><a href="https://dphhs.mt.gov/MontanaHealthcarePrograms/medicaid" target="_blank" rel="noopener">Montana DPHHS: Medicaid and HELP Act Expansion Information</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Federal Surprise Billing Protections</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
</ul>
""",
})
