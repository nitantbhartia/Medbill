"""Guide: Delaware Medical Billing Laws & Patient Rights."""

from guides import register, _embed

register("delaware-medical-billing", {
    "title": "Delaware Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Delaware bars hospitals from garnishing wages for medical debt and limits surprise bills. Learn your rights, new 2027 charity care rules, and how to dispute.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "How long does a hospital have to sue me for a medical debt in Delaware?",
            "a": "Usually 3 years. Delaware's time limit for most contract debts is 3 years under 10 Del. C. § 8106, counted from when the right to sue arises. We did not find a separate time limit for medical debt. A payment or a written promise to pay may restart the clock, so talk to a lawyer before you pay an old bill.",
        },
        {
            "q": "Does Delaware have surprise billing protections?",
            "a": "Yes. For state-regulated health plans, 18 Del. C. § 3349 bars out-of-network providers from balance billing you for emergency care. Section 3370A bars it for non-emergency care at an in-network facility unless you got written notice and signed a consent first. The federal No Surprises Act also applies, including to self-funded employer plans. File complaints with the Delaware Department of Insurance at 1-800-282-8611.",
        },
        {
            "q": "What is Delaware's charity care requirement?",
            "a": "Starting January 1, 2027, 16 Del. C. § 9962 requires most Delaware hospitals to give free medically necessary care to state residents at or below 300% of the federal poverty level. The minimum discount is 75% from 300% to 350% and 50% from 350% to 400%. Until then, nonprofit hospitals set their own income limits under federal 501(r) rules. Ask the billing office for the financial assistance policy.",
        },
        {
            "q": "How much can a creditor garnish from my paycheck in Delaware?",
            "a": "For debt owed to a hospital, nothing. The Medical Debt Protection Act, 6 Del. C. § 2505J, bars hospitals and their collectors from garnishing your wages or bank account. For other debts, 10 Del. C. § 4913 exempts 85% of wages, so a creditor can take at most 15%. On $800 a week, that is $120.",
        },
        {
            "q": "Does Delaware have Medicaid expansion?",
            "a": "Yes. Delaware expanded Medicaid under the ACA, covering adults up to 138% of the federal poverty level. In 2026, that is approximately $20,783 for a single person. Delaware's Medicaid program is called Diamond State Health Plan. Apply through the Delaware DHSS at benefits.delaware.gov or call 1-866-843-7212.",
        },
    ],
    "body": f"""
<p class="lead">Delaware bars hospitals and their collectors from garnishing your wages for medical debt. State law also limits surprise bills, and new charity care rules start on January 1, 2027. Here&rsquo;s what every Delaware patient needs to know to protect themselves from inflated medical bills.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">Delaware surprise billing protections</a></li>
        <li><a href="#charity-care">Charity care: who qualifies and how to apply</a></li>
        <li><a href="#real-bill">Annotated Delaware hospital bill</a></li>
        <li><a href="#major-hospitals">Delaware hospital prices and financial help</a></li>
        <li><a href="#complaints">How to file a complaint in Delaware</a></li>
        <li><a href="#garnishment">Wage garnishment and debt collection rules</a></li>
        <li><a href="#sol">Statute of limitations on medical debt</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. Delaware surprise billing protections</h2>

<p>Delaware&rsquo;s surprise billing rules are in the state insurance code, at <a href="https://delcode.delaware.gov/title18/c033/sc01/index.html" target="_blank" rel="noopener">18 Del. C. &sect;&sect; 3349 and 3370A</a>. They cover state-regulated health plans. The federal No Surprises Act adds similar protections and also covers self-funded employer plans.</p>

<p>Key protections under Delaware law and the federal act:</p>

<ul>
    <li><strong>Emergency services</strong>: Under &sect; 3349, an out-of-network provider may not balance bill you for emergency care.</li>
    <li><strong>Non-emergency services at in-network facilities</strong>: Under &sect; 3370A, out-of-network providers cannot balance bill you unless you got a written disclosure and signed a consent before the service. Under federal law, providers such as anesthesiologists and radiologists cannot ask you to sign away this protection.</li>
    <li><strong>Cost estimate requirement</strong>: Uninsured or self-pay patients must receive a Good Faith Estimate before scheduled services. If the final bill exceeds the estimate by more than $400, you can initiate a dispute.</li>
    <li><strong>Arbitration</strong>: If your insurer and a provider disagree on payment, they can go to arbitration. That dispute does not fall on you.</li>
</ul>

<div class="key-takeaway">
    <strong>Got a surprise bill from a Delaware hospital?</strong> <a href="/scan">Upload your bill to BillKarma</a>. We flag charges that look like balance billing so you can dispute them.
</div>

<h2 id="charity-care">2. Charity care: who qualifies and how to apply</h2>

<p>Delaware is changing its charity care rules. A new law, <a href="https://delcode.delaware.gov/title16/c099/sc07/index.html" target="_blank" rel="noopener">16 Del. C. &sect; 9962</a>, sets minimum help for Delaware residents <strong>starting January 1, 2027</strong>. It covers medically necessary hospital care. It does not cover hospitals that provide only psychiatric, rehabilitation or long-term acute care.</p>

<table>
    <thead>
        <tr><th>Household Income (% FPL)</th><th>Minimum Help From January 1, 2027</th></tr>
    </thead>
    <tbody>
        <tr><td>At or below 300% FPL</td><td>Free care</td></tr>
        <tr><td>Above 300% to 350% FPL</td><td>At least 75% off</td></tr>
        <tr><td>Above 350% to 400% FPL</td><td>At least 50% off</td></tr>
        <tr><td>Higher incomes with large hospital bills</td><td>At least 50% off under the hospital&rsquo;s medical hardship policy, which must reach at least 500% FPL</td></tr>
    </tbody>
</table>

<p><strong>For care before that date:</strong> Federal rules require each nonprofit hospital to have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a> and to publicize it. The federal rules do not set an income limit, so each hospital sets its own. An older state law, <a href="https://delcode.delaware.gov/title16/c093/index.html" target="_blank" rel="noopener">16 Del. C. &sect; 9311</a>, requires some facilities to give charity care in amounts set by a state board, but it does not list income limits for patients.</p>

<p><strong>How to apply:</strong> Contact the hospital&rsquo;s financial counseling department. Request the &ldquo;Financial Assistance Application&rdquo; or &ldquo;Charity Care Application.&rdquo; Bring:</p>

<ul>
    <li>Two recent pay stubs or most recent federal tax return</li>
    <li>Proof of Delaware residency (utility bill, lease, or state ID)</li>
    <li>Your itemized hospital bill</li>
    <li>Any documentation of unusual expenses (medical costs, childcare, etc.)</li>
</ul>

<p>Apply before paying anything. Nonprofit hospitals must accept applications for at least <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days after the first bill</a> that follows your discharge. Once you send a complete application, they must pause lawsuits, credit reporting and other extraordinary collection until they decide.</p>

<h2 id="real-bill">3. Annotated Delaware hospital bill</h2>

<p>Here&rsquo;s a sample ER bill from a Wilmington-area hospital for a patient treated for a broken wrist. The patient had in-network coverage but received bills from an out-of-network radiologist.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; ChristianaCare Wilmington Hospital &mdash; Date of Service: 01/22/2026</div>
    <div class="line-item">
        <span>99283 &mdash; Emergency Department Level 3 visit (facility)</span>
        <span>$2,180</span>
    </div>
    <div class="line-item">
        <span>73100 &mdash; X-ray wrist, 2 views</span>
        <span>$520</span>
    </div>
    <div class="line-item flagged">
        <span>73100 &mdash; X-ray wrist, radiology read (out-of-network) &nbsp; &#9888; <em>Potential balance bill &mdash; out-of-network radiologist in an emergency; 18 Del. C. &sect; 3349 may apply</em></span>
        <span>$890</span>
    </div>
    <div class="line-item flagged">
        <span>J2001 &mdash; Lidocaine injection &nbsp; &#9888; <em>Charged $410; Medicare allowable $3.20 &mdash; markup 128×</em></span>
        <span>$410</span>
    </div>
    <div class="line-item error">
        <span>99283 &mdash; Emergency Department Level 3 (duplicate charge) &nbsp; &#10060; <em>Billed twice &mdash; same date, same code</em></span>
        <span>$2,180</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$6,180</span>
    </div>
</div>

<p>This bill has three issues: a possible balance bill from the out-of-network radiologist, a 128&times; markup on lidocaine, and a duplicate ER facility charge. Disputing all three could reduce this bill by $3,000&ndash;$3,500.</p>

{_embed(mode="markup", title="Is your Delaware hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="major-hospitals">4. Delaware hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<div class="key-takeaway">
    <strong>Choosing a Delaware hospital?</strong> Check our <a href="/hospitals/">hospital directory</a> for billing transparency grades, markup levels, and charity care availability at every Delaware hospital.
</div>

<h2 id="complaints">5. How to file a complaint in Delaware</h2>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing / balance billing</td><td>Delaware Department of Insurance</td><td><a href="https://insurance.delaware.gov/services/filecomplaint/" target="_blank" rel="noopener">File a complaint</a> or call 1-800-282-8611</td></tr>
        <tr><td>Insurance claim denial</td><td>Delaware Department of Insurance</td><td><a href="https://insurance.delaware.gov/services/filecomplaint/" target="_blank" rel="noopener">File a complaint</a> or call 1-800-282-8611</td></tr>
        <tr><td>Charity care or medical debt collection</td><td>Delaware Attorney General</td><td>attorneygeneral.delaware.gov</td></tr>
        <tr><td>Medicaid billing errors</td><td>Delaware DHSS / Division of Medicaid</td><td>dhss.delaware.gov/dhss/dmma</td></tr>
        <tr><td>Hospital billing fraud</td><td>HHS OIG</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
    </tbody>
</table>

<p>Include your itemized bill, EOB, and a written timeline with any complaint.</p>

<h2 id="garnishment">6. Wage garnishment and debt collection rules</h2>

<p>Delaware&rsquo;s <a href="https://delcode.delaware.gov/title6/c025j/index.html" target="_blank" rel="noopener">Medical Debt Protection Act (6 Del. C. ch. 25J)</a> gives you strong protection against hospital debt. It covers hospitals, including for-profit ones, and their debt collectors:</p>

<ul>
    <li><strong>No garnishment:</strong> They may not garnish your wages or bank account, or foreclose on your home.</li>
    <li><strong>No interest or late fees</strong> on medical debt.</li>
    <li><strong>Payment plans:</strong> If you owe $500 or more, they must offer a plan. Payments cannot top 5% of your gross monthly income.</li>
    <li><strong>Waiting period:</strong> They must wait 120 days after the first bill, and give you 30 days&rsquo; notice, before any other extraordinary collection step.</li>
    <li><strong>No credit reporting:</strong> Medical debt may not be reported to credit bureaus.</li>
    <li><strong>Insurance appeals:</strong> They must pause collection while your appeal is pending and for 60 days after.</li>
</ul>

<p>A doctor&rsquo;s office that is not part of a hospital system may not be covered by the garnishment ban. For other debts, <a href="https://delcode.delaware.gov/title10/c049/sc01/index.html" target="_blank" rel="noopener">10 Del. C. &sect; 4913</a> exempts 85% of your wages. That means a creditor with a court judgment can take no more than <strong>15%</strong>, compared with the federal cap of 25% of disposable earnings.</p>

<h2 id="sol">7. Statute of limitations on medical debt</h2>

<p>Under <a href="https://delcode.delaware.gov/title10/c081/index.html" target="_blank" rel="noopener">10 Del. C. &sect; 8106</a>, the time limit to sue on most contract debts in Delaware is <strong>3 years</strong>. The clock starts when the right to sue arises, usually when the bill goes unpaid. We did not find a separate time limit for medical debt. After 3 years, you can raise the time limit as a defense if you are sued.</p>

<p>A payment or a written promise to pay may restart the clock. If you are contacted about an old medical debt, contact Delaware Volunteer Legal Services at dvls.org or the Consumer Financial Protection Bureau at consumerfinance.gov before taking any action.</p>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Wilmington patient overturns an ER balance bill</h3>
    <p>A patient treated at Christiana Hospital&rsquo;s in-network ER received a $1,900 balance bill from an out-of-network emergency physician. The patient had a state-regulated health plan. Under 18 Del. C. &sect; 3349, an out-of-network provider may not balance bill an insured patient for emergency care.</p>
    <p>The patient filed a complaint with the Delaware Department of Insurance. The physician group then reprocessed the claim at the in-network rate. <strong>Total savings: $1,650.</strong></p>
</div>

<div class="case-study">
    <h3>Dover family approved for Bayhealth charity care</h3>
    <p>An uninsured Dover family of three earning $52,000/year (approximately 221% FPL) received a $28,000 bill after a hospitalization at Bayhealth Kent General. The family applied for financial assistance and submitted two months of pay stubs and a prior-year tax return.</p>
    <p>Bayhealth&rsquo;s sliding-scale program provided a 55% discount for patients at 200&ndash;250% FPL. The application was approved in 12 days. <strong>Bill reduced from $28,000 to $12,600.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long does a hospital have to sue me for a medical debt in Delaware?</h3>
        <p>Usually 3 years, under 10 Del. C. &sect; 8106. The clock starts when the right to sue arises. We did not find a separate time limit for medical debt. A payment or written promise to pay may restart the clock, so talk to a lawyer before acting on old debts.</p>
    </div>
    <div class="faq-item">
        <h3>Does Delaware have surprise billing protections?</h3>
        <p>Yes. For state-regulated plans, 18 Del. C. &sect; 3349 bars balance billing for emergency care. Section 3370A bars it for non-emergency care at in-network facilities unless you got written notice and signed a consent first. The federal No Surprises Act also applies. File complaints with the Delaware Department of Insurance at 1-800-282-8611.</p>
    </div>
    <div class="faq-item">
        <h3>What is Delaware's charity care requirement?</h3>
        <p>Starting January 1, 2027, 16 Del. C. &sect; 9962 requires most Delaware hospitals to give free medically necessary care to residents at or below 300% FPL, at least 75% off up to 350% FPL, and at least 50% off up to 400% FPL. Until then, nonprofit hospitals set their own limits under federal 501(r) rules. Ask the billing office for the policy before paying anything.</p>
    </div>
    <div class="faq-item">
        <h3>How much can a creditor garnish from my paycheck in Delaware?</h3>
        <p>For debt owed to a hospital, nothing. Under 6 Del. C. &sect; 2505J, hospitals and their collectors may not garnish your wages or bank account. For other debts, 10 Del. C. &sect; 4913 exempts 85% of your wages, so a creditor with a court judgment can take at most 15%.</p>
    </div>
    <div class="faq-item">
        <h3>Does Delaware have Medicaid expansion?</h3>
        <p>Yes. Delaware expanded Medicaid under the ACA, covering adults up to 138% FPL &mdash; approximately $20,783 for a single person in 2026. Apply through Diamond State Health Plan at benefits.delaware.gov or call 1-866-843-7212.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://delcode.delaware.gov/title6/c025j/index.html" target="_blank" rel="noopener">6 Del. C. Chapter 25J: Medical Debt Protection Act</a></li>
    <li><a href="https://delcode.delaware.gov/title18/c033/sc01/index.html" target="_blank" rel="noopener">18 Del. C. Chapter 33: balance billing rules (&sect;&sect; 3349 and 3370A)</a></li>
    <li><a href="https://delcode.delaware.gov/title16/c099/sc07/index.html" target="_blank" rel="noopener">16 Del. C. Chapter 99, Subchapter VII: hospital financial assistance (income rules start January 1, 2027)</a></li>
    <li><a href="https://delcode.delaware.gov/title16/c093/index.html" target="_blank" rel="noopener">16 Del. C. &sect; 9311: Charity care</a></li>
    <li><a href="https://delcode.delaware.gov/title10/c049/sc01/index.html" target="_blank" rel="noopener">10 Del. C. &sect; 4913: Wage exemption</a></li>
    <li><a href="https://delcode.delaware.gov/title10/c081/index.html" target="_blank" rel="noopener">10 Del. C. Chapter 81: Delaware Statutes of Limitations</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://insurance.delaware.gov/services/filecomplaint/" target="_blank" rel="noopener">Delaware Department of Insurance: File a Complaint</a></li>
    <li><a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">KFF: State Medicaid expansion decisions</a></li>
    <li><a href="https://dhss.delaware.gov/dmma/" target="_blank" rel="noopener">Delaware Division of Medicaid and Medical Assistance</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Federal Surprise Billing Protections</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
    <li><a href="https://www.cms.gov/priorities/key-initiatives/hospital-price-transparency" target="_blank" rel="noopener">CMS: Hospital Price Transparency</a></li>
</ul>
""",
})
