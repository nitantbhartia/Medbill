"""Guide: North Dakota Medical Billing Rights."""

from guides import register, _embed

register("north-dakota-medical-billing", {
    "title": "North Dakota Medical Billing Laws & Rights (2026)",
    "meta_description": "Federal law bans most surprise bills in North Dakota, and Medicaid covers adults up to 138% FPL. Learn the 6-year debt limit and wage garnishment rules.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Does North Dakota have surprise billing protections?",
            "a": "Yes, mainly through the federal No Surprises Act, in effect since January 2022. It limits you to in-network cost-sharing for emergency care and for most out-of-network providers at in-network facilities. North Dakota law adds protection for air ambulance bills under state-regulated health plans. File complaints with the ND Insurance Department at insurance.nd.gov or the federal help desk at 1-800-985-3059.",
        },
        {
            "q": "How do I apply for charity care at a North Dakota hospital?",
            "a": "Request a financial assistance application from the hospital's financial counseling office. Tax-exempt hospitals must have a written financial assistance policy under federal 501(r) rules. Bring proof of income (pay stubs or tax return) and proof of ND residency. You have 240 days from the first bill after you leave the hospital to apply.",
        },
        {
            "q": "Does North Dakota have Medicaid expansion?",
            "a": "Yes. North Dakota has expanded Medicaid. It covers adults ages 19–64 with household income at or below 138% of the federal poverty level — approximately $20,120 for a single person in 2026. Apply through the ND Health and Human Services at hhs.nd.gov.",
        },
        {
            "q": "What is the statute of limitations on medical debt in North Dakota?",
            "a": "Under NDCC §28-01-16, a creditor has 6 years to sue on a contract in North Dakota, written or not. After that, raise the time limit in your answer if you are sued. A payment, or a new promise to pay that you put in writing and sign, can restart this clock.",
        },
        {
            "q": "How much of my wages can be garnished for a medical debt in North Dakota?",
            "a": "Less than under federal law. North Dakota caps garnishment at the lesser of 25% of your disposable weekly earnings or the amount above 40 times the federal minimum wage. The cap drops by another $20 for each dependent who lives with you, if you give your employer a signed list. Social Security benefits are generally protected.",
        },
    ],
    "body": f"""
<p class="lead">North Dakota hospital list prices can be several times what Medicare pays. The federal No Surprises Act bans most surprise bills, Medicaid covers adults up to 138% FPL, and tax-exempt hospitals must have a financial assistance policy. Here&rsquo;s what every North Dakota patient needs to know.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">North Dakota surprise billing protections</a></li>
        <li><a href="#charity-care">Charity care: who qualifies and how to apply</a></li>
        <li><a href="#real-bill">Annotated North Dakota hospital bill</a></li>
        <li><a href="#major-hospitals">ND hospital prices and financial help</a></li>
        <li><a href="#complaints">How to file a complaint in North Dakota</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on medical debt</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. North Dakota surprise billing protections</h2>

<p>The <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">federal No Surprises Act</a> has protected North Dakota patients since January 1, 2022. We did not find a broader North Dakota law on surprise hospital bills. State law does cover <a href="https://ndlegis.gov/cencode/t26-1c47.pdf" target="_blank" rel="noopener">air ambulances (NDCC &sect; 26.1-47-09)</a>. If you have a state-regulated health plan, the plan&rsquo;s payment counts as in-network and as full payment for an out-of-network air ambulance.</p>

<p>Key protections:</p>

<ul>
    <li><strong>Emergency services</strong>: No balance billing from any out-of-network provider for emergency care, regardless of facility network status.</li>
    <li><strong>Non-emergency services at in-network facilities</strong>: You owe only in-network cost-sharing for most out-of-network care. Ancillary providers (anesthesiologists, radiologists, lab services) cannot ask you to give up this protection.</li>
    <li><strong>Good Faith Estimates</strong>: Uninsured or self-pay patients must receive a written cost estimate before scheduled services.</li>
    <li><strong>Independent Dispute Resolution</strong>: Payment disputes between insurers and providers are settled between them, not passed on to you.</li>
    <li><strong>Ground ambulance</strong>: The federal law does not cover ground ambulance bills.</li>
</ul>

<div class="key-takeaway">
    <strong>Received a surprise bill from a North Dakota hospital?</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we automatically flag balance billing violations and charges that look too high.
</div>

<h2 id="charity-care">2. Charity care: who qualifies and how to apply</h2>

<p>Every tax-exempt hospital must have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a> and make it widely known. That is a federal rule. It sets no income limit, so each hospital picks its own, and it does not cover for-profit hospitals. We did not find a North Dakota statute that requires free hospital care at a set income. The discounts below are typical, not required.</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single Person (2026)</th><th>Family of Four (2026)</th><th>Typical Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 100% FPL</td><td>Under $14,580</td><td>Under $30,000</td><td>100% (free care)</td></tr>
        <tr><td>100&ndash;138% FPL</td><td>$14,580&ndash;$20,120</td><td>$30,000&ndash;$41,400</td><td>100% (Medicaid eligible)</td></tr>
        <tr><td>138&ndash;200% FPL</td><td>$20,120&ndash;$29,160</td><td>$41,400&ndash;$60,000</td><td>75&ndash;100% discount</td></tr>
        <tr><td>200&ndash;300% FPL</td><td>$29,160&ndash;$43,740</td><td>$60,000&ndash;$90,000</td><td>25&ndash;75% discount</td></tr>
        <tr><td>Over 300% FPL</td><td>Over $43,740</td><td>Over $90,000</td><td>Varies by hospital policy</td></tr>
    </tbody>
</table>

<p><strong>How to apply:</strong> Contact the hospital&rsquo;s financial counseling or patient accounts office and request the &ldquo;Financial Assistance Application.&rdquo; You will typically need:</p>

<ul>
    <li>Two recent pay stubs or most recent federal tax return</li>
    <li>Proof of North Dakota residency (utility bill, lease, or ND driver&rsquo;s license)</li>
    <li>Your itemized hospital bill</li>
    <li>Documentation of any government benefits or other income sources</li>
</ul>

<p>Apply before you pay if you can. You have <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days from the first bill after you leave the hospital</a>. A tax-exempt hospital must wait at least 120 days from that bill before steps such as a lawsuit, garnishment or credit reporting. It must pause those steps while it reviews a complete application.</p>

<h2 id="real-bill">3. Annotated North Dakota hospital bill</h2>

<p>Here&rsquo;s a sample ER bill from a Fargo-area hospital for a patient treated for a broken wrist. The patient had in-network coverage but the orthopedic specialist was out-of-network.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Sanford Medical Center Fargo &mdash; Date of Service: 01/22/2026</div>
    <div class="line-item">
        <span>99283 &mdash; Emergency Department Level 3 visit (facility)</span>
        <span>$2,640</span>
    </div>
    <div class="line-item">
        <span>73100 &mdash; X-ray wrist, two views</span>
        <span>$480</span>
    </div>
    <div class="line-item flagged">
        <span>29075 &mdash; Cast application, forearm (out-of-network orthopedist) &nbsp; &#9888; <em>Potential balance bill violation &mdash; verify provider was out-of-network at in-network facility</em></span>
        <span>$1,840</span>
    </div>
    <div class="line-item flagged">
        <span>J3010 &mdash; Fentanyl citrate injection &nbsp; &#9888; <em>Charged $310; Medicare allowable $2.50 &mdash; markup 124x</em></span>
        <span>$310</span>
    </div>
    <div class="line-item error">
        <span>73100 &mdash; X-ray wrist (duplicate) &nbsp; &#10060; <em>Billed twice &mdash; same date, same code</em></span>
        <span>$480</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$5,750</span>
    </div>
</div>

<p>This bill has three problems: a potential balance billing violation from the out-of-network orthopedist, a 124&times; markup on a common pain medication, and a duplicate imaging charge. Disputing all three could reduce this bill by $2,000&ndash;$2,800.</p>

{_embed(mode="markup", title="Is your North Dakota hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="major-hospitals">4. ND hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<div class="key-takeaway">
    <strong>Comparing North Dakota hospitals?</strong> Use our <a href="/hospitals/">hospital directory</a> to see billing transparency grades, markup levels, and charity care availability for every ND hospital before scheduling a procedure.
</div>

<h2 id="complaints">5. How to file a complaint in North Dakota</h2>

<p>North Dakota has multiple agencies handling different types of billing complaints. Match your issue to the right agency:</p>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing / balance billing</td><td>ND Insurance Department</td><td>insurance.nd.gov &mdash; 1-800-247-0560</td></tr>
        <tr><td>Insurance claim denial</td><td>ND Insurance Department</td><td>File online at insurance.nd.gov</td></tr>
        <tr><td>Charity care denial</td><td>The hospital</td><td>Ask for the reason in writing, then appeal in writing</td></tr>
        <tr><td>Medicaid billing errors</td><td>ND Medicaid</td><td>hhs.nd.gov/healthcare/medicaid</td></tr>
        <tr><td>Hospital billing fraud</td><td>ND AG / HHS OIG</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
    </tbody>
</table>

<p>When filing a complaint, include your itemized bill, any written correspondence with the hospital or insurer, your EOB (Explanation of Benefits), and a clear timeline of what occurred.</p>

<h2 id="statute-of-limitations">6. Statute of limitations on medical debt</h2>

<p>Under <a href="https://ndlegis.gov/cencode/t28c01.pdf" target="_blank" rel="noopener">NDCC &sect; 28-01-16</a>, a creditor has <strong>6 years</strong> to sue on a contract in North Dakota. This covers written and unwritten contracts. After that, a court should dismiss the case if you raise the time limit in your answer.</p>

<p>Key points to understand:</p>

<ul>
    <li>The clock starts when the creditor first had the right to sue, which is usually when the bill went unpaid.</li>
    <li>A payment can restart the clock. So can a new promise to pay, but only if it is in writing and signed by you (NDCC &sect; 28-01-36).</li>
    <li>The SOL prevents a lawsuit but does not erase the debt &mdash; collectors can still contact you.</li>
    <li>If a creditor wins in court, it can take part of your pay. North Dakota caps this at <a href="https://ndlegis.gov/cencode/t32c09-1.pdf" target="_blank" rel="noopener">the lesser of 25% of disposable weekly earnings or the amount above 40 times the federal minimum wage</a>, minus $20 for each dependent living with you. Give your employer a signed list of dependents within 10 days of the notice.</li>
</ul>

<div class="key-takeaway">
    <strong>Being contacted by a medical debt collector in North Dakota?</strong> Know your rights under the federal Fair Debt Collection Practices Act (FDCPA). You can request debt validation in writing within 30 days of first contact, and collectors must cease contact if you send a written cease-and-desist letter.
</div>

<h2 id="case-studies">7. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Fargo patient resolves out-of-network lab billing under No Surprises Act</h3>
    <p>A Fargo patient had a scheduled outpatient procedure at an in-network hospital. The hospital sent lab samples to an out-of-network laboratory, which billed the patient $1,100 beyond her in-network deductible. Under the federal No Surprises Act, ancillary services at in-network facilities cannot generate balance bills without prior written consent.</p>
    <p>The patient filed a complaint with the ND Insurance Department. The department confirmed the violation and required reprocessing at in-network rates. <strong>Total savings: $1,100.</strong></p>
</div>

<div class="case-study">
    <h3>Bismarck resident qualifies for retroactive Medicaid after hospitalization</h3>
    <p>An uninsured Bismarck resident earning $16,800/year (115% FPL) was hospitalized for three days following a car accident, resulting in a $22,400 bill. A hospital social worker identified Medicaid eligibility. The patient applied for ND Medicaid and was enrolled retroactively to the date of hospitalization.</p>
    <p>Medicaid covered the full hospitalization cost. <strong>Total bill eliminated: $22,400.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does North Dakota have surprise billing protections?</h3>
        <p>Yes, mainly through the federal No Surprises Act. It limits you to in-network cost-sharing for emergency care and for most out-of-network care at in-network facilities. State law adds protection for air ambulance bills. File complaints with the ND Insurance Department at insurance.nd.gov or call the federal help desk at 1-800-985-3059.</p>
    </div>
    <div class="faq-item">
        <h3>How do I apply for charity care at a North Dakota hospital?</h3>
        <p>Contact the hospital&rsquo;s financial counseling office and request a financial assistance application. Bring proof of income and ND residency. You have 240 days from the first bill after you leave the hospital to apply.</p>
    </div>
    <div class="faq-item">
        <h3>Does North Dakota have Medicaid expansion?</h3>
        <p>Yes. <a href="https://www.hhs.nd.gov/healthcare/medicaid-expansion" target="_blank" rel="noopener">Medicaid Expansion</a> covers adults ages 19&ndash;64 with income at or below 138% FPL (approximately $20,120/year for a single person). Apply through ND Health and Human Services at hhs.nd.gov.</p>
    </div>
    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in North Dakota?</h3>
        <p>Under NDCC &sect; 28-01-16, it is 6 years. If you are sued after that, raise the time limit in your written answer. A payment, or a signed written promise to pay, can restart the clock.</p>
    </div>
    <div class="faq-item">
        <h3>How much can a creditor garnish from my wages in North Dakota?</h3>
        <p>North Dakota law is <a href="https://ndlegis.gov/cencode/t32c09-1.pdf" target="_blank" rel="noopener">stronger than the federal limit</a>. A creditor can take the lesser of 25% of disposable weekly earnings or the amount above 40 times the federal minimum wage. The cap drops by $20 for each dependent who lives with you. Social Security benefits are generally protected.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://ndlegis.gov/cencode/t28c01.pdf" target="_blank" rel="noopener">NDCC Chapter 28-01: Time Limits on Lawsuits</a></li>
    <li><a href="https://ndlegis.gov/cencode/t32c09-1.pdf" target="_blank" rel="noopener">NDCC Chapter 32-09.1: Garnishment</a></li>
    <li><a href="https://ndlegis.gov/cencode/t26-1c47.pdf" target="_blank" rel="noopener">NDCC Chapter 26.1-47: Air Ambulance Rules</a></li>
    <li><a href="https://www.hhs.nd.gov/healthcare/medicaid-expansion" target="_blank" rel="noopener">ND Health and Human Services: Medicaid Expansion</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital Financial Assistance Policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and Collections</a></li>
    <li><a href="https://www.insurance.nd.gov/consumers" target="_blank" rel="noopener">North Dakota Insurance Department: Consumers</a></li>
    <li><a href="https://www.hhs.nd.gov/healthcare/medicaid" target="_blank" rel="noopener">ND Health and Human Services: Medicaid Program</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Consumer Resources</a></li>
    <li><a href="https://www.cms.gov/priorities/key-initiatives/hospital-price-transparency" target="_blank" rel="noopener">CMS: Hospital Price Transparency</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
</ul>
""",
})
