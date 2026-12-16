"""Guide: Ohio Hospital Billing Rights."""

from guides import register, _embed

register("ohio-hospital-billing-rights", {
    "title": "Ohio Hospital Billing Rights: Charity Care",
    "meta_description": "Ohio hospitals must give free basic care to residents at or below the poverty line. Learn the wage limits, 6-year debt limit and surprise bill rules.",
    "published": "2026-02-22",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Do Ohio hospitals have to provide charity care?",
            "a": "Yes, for patients with very low income. Under Ohio Revised Code § 5168.14, hospitals that get state Hospital Care Assurance Program (HCAP) funds must give free basic, medically necessary hospital care to Ohio residents who are not on Medicaid and whose income is at or below the federal poverty line. If you earn more, tax-exempt hospitals must still have a written Financial Assistance Policy under federal section 501(r). You have 240 days from the first bill after you leave the hospital to apply.",
        },
        {
            "q": "Can Ohio hospitals garnish my wages for medical debt?",
            "a": "Yes, but with limits. A creditor must win a court judgment first. Under Ohio Revised Code § 2329.66, garnishment cannot exceed 25% of disposable income or the amount by which weekly disposable earnings exceed 30 times the federal minimum wage ($217.50/week), whichever is less. Your home is also protected from a forced sale over a health care debt, though a lien can be collected when the home is sold. Negotiate or apply for financial assistance before a lawsuit is filed.",
        },
        {
            "q": "What is Ohio's statute of limitations on medical debt?",
            "a": "It is 6 years for most medical debt. Ohio gives a creditor 6 years to sue over a consumer transaction, whether or not it was in writing (ORC § 2305.07). Written contracts also have a 6-year limit (ORC § 2305.06). For consumer debt, the clock starts 30 days after your last charge or last payment, whichever is later. If you are sued after that, raise the time limit in your written answer.",
        },
        {
            "q": "How do I file a complaint about an Ohio hospital billing error?",
            "a": "Start with a written dispute to the hospital's billing or patient financial services department. Ask for an itemized bill and an explanation of each charge. For surprise bills and insurance disputes, contact the Ohio Department of Insurance. For unfair collection practices, contact the Ohio Attorney General. For federal surprise billing problems, call the No Surprises Help Desk at 1-800-985-3059.",
        },
        {
            "q": "What billing rights do Ohio hospital patients have?",
            "a": "Ohio hospitals must post their prices, including a list for common services or an online price estimator (ORC §§ 3727.32 to 3727.34). Ohio law also bans surprise bills above your in-network share for emergency care and for out-of-network care you did not choose at an in-network facility (ORC § 3902.51). If you are uninsured or paying on your own, federal law gives you a written good faith estimate for scheduled care.",
        },
    ],
    "body": f"""
<p class="lead">Ohio law requires <a href="https://codes.ohio.gov/ohio-revised-code/section-5168.14" target="_blank" rel="noopener">free basic hospital care</a> for many residents at or below the poverty line. State and federal rules also limit surprise bills, wage garnishment and collection lawsuits. These rules can reduce your bill if you know how to use them.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charity-care">Ohio charity care: free care and federal rules</a></li>
        <li><a href="#patients-bill-of-rights">Ohio billing rights: prices, estimates and surprise bills</a></li>
        <li><a href="#wage-garnishment">Ohio wage garnishment rules for medical debt</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on Ohio medical debt</a></li>
        <li><a href="#bill-example">Annotated Ohio outpatient surgery bill</a></li>
        <li><a href="#hopd-vs-asc">Hospital outpatient vs. ASC billing: a costly distinction</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charity-care">1. Ohio charity care: free care and federal rules</h2>

<p><strong>Free care under state law.</strong> Ohio&rsquo;s Hospital Care Assurance Program (HCAP) pays hospitals that treat low-income patients. Under <a href="https://codes.ohio.gov/ohio-revised-code/section-5168.14" target="_blank" rel="noopener">ORC &sect; 5168.14</a>, a hospital that gets this money must give free basic, medically necessary hospital care to you if all of these are true:</p>

<ul>
    <li>You live in Ohio</li>
    <li>You are not on Medicaid</li>
    <li>Your income is at or below the federal poverty line</li>
</ul>

<p>Your first bill and the first follow-up must tell you about this free care in writing. The hospital can ask you to apply for Medicaid first.</p>

<p><strong>Federal section 501(r) rules</strong> can help if you earn more. They apply to tax-exempt hospitals and require:</p>

<ul>
    <li>A <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written Financial Assistance Policy (FAP)</a> that is widely publicized. The rule sets no income limit, so each hospital picks its own</li>
    <li>Charges to qualifying patients limited to the <strong>amounts generally billed (AGB)</strong> to insured patients &mdash; often 30&ndash;60% below chargemaster prices</li>
    <li>Applications accepted for at least <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days</a> after the first bill sent once you leave the hospital</li>
    <li>No extraordinary collection actions (lawsuits, wage garnishment, liens) for at least 120 days after that bill, and not before telling you about financial assistance</li>
    <li>Annual reporting of charity care spending on <strong>IRS Form 990 Schedule H</strong></li>
</ul>

<p><strong>Ohio Attorney General.</strong> State law lets the Attorney General <a href="https://codes.ohio.gov/ohio-revised-code/section-109.24" target="_blank" rel="noopener">investigate how charitable trusts use their property</a>. This is general oversight of charities. It does not set billing rules or decide single bills.</p>

<div class="key-takeaway">
    <strong>See how much charity care your Ohio hospital reports.</strong> IRS Form 990 Schedule H is a public document. Search your hospital&rsquo;s name at <a href="/hospitals/">BillKarma&rsquo;s hospital directory</a> to see reported charity care figures and financial assistance policy details.
</div>

<h2 id="patients-bill-of-rights">2. Ohio billing rights: prices, estimates and surprise bills</h2>

<p>Your billing rights in Ohio come from several laws:</p>

<ul>
    <li><strong>Posted prices.</strong> Since April 3, 2025, <a href="https://codes.ohio.gov/ohio-revised-code/section-3727.32" target="_blank" rel="noopener">Ohio law (ORC &sect; 3727.32)</a> says hospitals must post a file with all standard charges. They must also post a consumer-friendly price list for common services or an online price estimator.</li>
    <li><strong>No surprise bills.</strong> Under <a href="https://codes.ohio.gov/ohio-revised-code/section-3902.51" target="_blank" rel="noopener">ORC &sect; 3902.51</a>, you pay only in-network cost-sharing for emergency care. This includes out-of-network <strong>emergency ambulance</strong> care. The same limit applies to out-of-network care you did not choose at an in-network facility. These rules apply to state-regulated health plans.</li>
    <li><strong>Federal protection.</strong> The No Surprises Act gives similar rights to people in self-funded employer plans. It does not cover ground ambulances.</li>
    <li><strong>Estimates.</strong> If you are uninsured or paying on your own, federal law gives you a written good faith estimate before scheduled care.</li>
</ul>

<p>We did not find an Ohio statute that gives every hospital patient a right to an itemized bill. Ask for one anyway, in writing. If the problem is a surprise bill, contact the <a href="https://insurance.ohio.gov/consumers/surprise-billing" target="_blank" rel="noopener">Ohio Department of Insurance</a>.</p>

<h2 id="wage-garnishment">3. Ohio wage garnishment rules for medical debt</h2>

<p>Ohio allows wage garnishment for medical debt after a court judgment, subject to specific limits. Under <a href="https://codes.ohio.gov/ohio-revised-code/section-2329.66" target="_blank" rel="noopener">ORC &sect; 2329.66</a>, the maximum garnishment is the <em>lesser</em> of:</p>

<ul>
    <li>25% of your disposable earnings per pay period, or</li>
    <li>The amount by which your weekly disposable earnings exceed 30 times the federal minimum wage ($217.50)</li>
</ul>

<table>
    <thead>
        <tr><th>Weekly Disposable Income</th><th>Maximum Weekly Garnishment</th></tr>
    </thead>
    <tbody>
        <tr><td>$217.50 or less</td><td>$0 (fully exempt)</td></tr>
        <tr><td>$300</td><td>$82.50 (amount above $217.50)</td></tr>
        <tr><td>$500</td><td>$125.00 (25% of $500)</td></tr>
        <tr><td>$800</td><td>$200.00 (25% of $800)</td></tr>
        <tr><td>$1,200</td><td>$300.00 (25% of $1,200)</td></tr>
    </tbody>
</table>

<p>Ohio also protects your home. <strong>Your home cannot be sold by force to pay a health care debt.</strong> But a creditor can get a lien, and the lien can be collected when the home is sold or transferred. Part of the home&rsquo;s value is protected then too. Bank accounts and other property that is not exempt can still be taken.</p>

{_embed(mode="markup", title="How does your Ohio hospital bill compare to Medicare rates?", subtitle="Enter a CPT code and billed amount to see the Medicare benchmark and identify overcharges.")}

<h2 id="statute-of-limitations">4. Statute of limitations on Ohio medical debt</h2>

<p>Ohio gives a creditor <strong>6 years</strong> to sue over most medical debt:</p>

<ul>
    <li><strong>Consumer transactions:</strong> 6 years, whether or not the deal was in writing (<a href="https://codes.ohio.gov/ohio-revised-code/section-2305.07" target="_blank" rel="noopener">ORC &sect; 2305.07</a>)</li>
    <li><strong>Written contracts:</strong> 6 years (<a href="https://codes.ohio.gov/ohio-revised-code/section-2305.06" target="_blank" rel="noopener">ORC &sect; 2305.06</a>)</li>
</ul>

<p>For consumer debt, the clock starts 30 days after your last charge or your last payment, whichever is later. That means a payment can move the start date. If a collector sues after the limit, file a written Answer and raise the time limit as a defense.</p>

<div class="key-takeaway">
    <strong>Old Ohio medical debt in collections?</strong> Use our <a href="/calculator">free calculator</a> to verify whether the original charges were accurate before deciding whether to pay, negotiate, or assert the statute of limitations defense.
</div>

<h2 id="bill-example">5. Annotated Ohio outpatient surgery bill</h2>

<p>Ohio outpatient surgery bills frequently contain four categories of errors. Here is an annotated example from an Ohio hospital outpatient department (HOPD):</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Ohio Health System Outpatient Surgery Center &mdash; Date of Service: 02/03/2026</div>
    <div class="line-item flagged">
        <span>Facility Fee &mdash; Hospital Outpatient Department (HOPD) Rate &mdash; Revenue Code 0490 &nbsp; &#9888; <em>The procedure was performed in a freestanding ambulatory surgery center (ASC) that is billed under the hospital&rsquo;s license. ASC facility fees are substantially lower than HOPD rates &mdash; for this procedure, the Medicare ASC rate is $1,840 vs. the HOPD rate of $3,620. If the facility is truly a freestanding ASC, the HOPD rate may be incorrect.</em></span>
        <span>$3,620.00</span>
    </div>
    <div class="line-item error">
        <span>Surgical Supply Kit &mdash; 99070 (Billed Separately) &nbsp; &#10060; <em>Surgical supply kit billed as a separate line item. CMS bundling rules require most surgical supplies to be included in the procedure facility fee. Separate billing for a supply kit that is integral to the procedure is not permitted and should be removed.</em></span>
        <span>$480.00</span>
    </div>
    <div class="line-item error">
        <span>Anesthesia &mdash; Units &times; Base + Time (00810) &mdash; Billed twice (two separate charges same date) &nbsp; &#10060; <em>Duplicate anesthesia charge &mdash; same CPT code, same date, same provider. One charge should be removed. This is a common data entry error in hospital billing systems.</em></span>
        <span>$1,240.00</span>
    </div>
    <div class="line-item error">
        <span>88305 &mdash; Surgical Pathology (Dr. Chen, Pathology Associates LLC) &nbsp; &#10060; <em>Out-of-network pathologist balance bill from pathology group not employed by the hospital. Under the No Surprises Act, ancillary providers at in-network facilities cannot balance bill without prior written consent. Contest immediately.</em></span>
        <span>$860.00</span>
    </div>
    <div class="line-item">
        <span>27447 &mdash; Total Knee Replacement (surgeon fee &mdash; separate bill)</span>
        <span>$6,200.00</span>
    </div>
    <div class="line-item">
        <span>73721 &mdash; MRI Knee without Contrast (pre-op)</span>
        <span>$1,800.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$14,200.00</span>
    </div>
    <div class="line-total">
        <span>IDENTIFIED ERRORS (HOPD vs. ASC rate, unbundled supply kit, duplicate anesthesia, NSA balance bill)</span>
        <span>Up to &minus;$4,400.00</span>
    </div>
</div>

<h2 id="hopd-vs-asc">6. Hospital outpatient vs. ASC billing: a costly distinction</h2>

<p>One of the most significant billing issues in Ohio outpatient care is the difference between <strong>Hospital Outpatient Department (HOPD)</strong> rates and <strong>Ambulatory Surgery Center (ASC)</strong> rates. Medicare pays substantially more for procedures performed in a hospital outpatient department than in a freestanding ASC, even when the clinical care is identical.</p>

<p>Why it matters to patients:</p>

<ul>
    <li><strong>HOPD rates</strong> include a hospital facility fee that can be 2&ndash;3 times the ASC rate for the same procedure</li>
    <li>If your insurer uses Medicare rates as a benchmark, the difference flows directly to your coinsurance and deductible</li>
    <li>Some hospitals have acquired freestanding surgery centers but continue to bill at the higher HOPD rate under the hospital&rsquo;s CMS certification &mdash; patients should verify which rate applies to their specific location</li>
</ul>

<table>
    <thead>
        <tr><th>Procedure</th><th>Medicare HOPD Rate (2026 est.)</th><th>Medicare ASC Rate (2026 est.)</th><th>Patient Coinsurance Difference (20%)</th></tr>
    </thead>
    <tbody>
        <tr><td>Knee arthroscopy (29881)</td><td>$2,640</td><td>$1,340</td><td>$260 more at HOPD</td></tr>
        <tr><td>Colonoscopy (45378)</td><td>$1,120</td><td>$620</td><td>$100 more at HOPD</td></tr>
        <tr><td>Cataract surgery (66984)</td><td>$1,900</td><td>$1,100</td><td>$160 more at HOPD</td></tr>
        <tr><td>Carpal tunnel release (64721)</td><td>$1,580</td><td>$890</td><td>$138 more at HOPD</td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <strong>Ohio hospital bill with unexpected charges?</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we identify HOPD vs. ASC billing discrepancies, unbundled supply charges, duplicate anesthesia, and No Surprises Act violations, then generate a dispute letter citing the rules that apply.
</div>

<h2 id="case-studies">7. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case Study 1: $18,000 outpatient surgery bill reduced by $14,000 at Cleveland Clinic</h3>
    <p><strong>Situation:</strong> An Ohio patient underwent elective gallbladder removal at Cleveland Clinic. Total billed: <strong>$18,000</strong>. The patient was self-employed with an income of $52,000 per year (a family of three, approximately 240% FPL). He had a high-deductible plan with a $6,500 deductible and owed the full surgical bill out of pocket.</p>
    <p><strong>Action:</strong> The patient applied to Cleveland Clinic&rsquo;s financial assistance program. Cleveland Clinic&rsquo;s policy (publicly available on its website) offers discounts for patients up to 400% FPL on a sliding scale. At 240% FPL, the patient qualified for a 78% reduction.</p>
    <p><strong>Outcome:</strong> Financial assistance applied a $14,040 reduction. <strong>Final bill: $3,960.</strong> Savings: $14,040.</p>
</div>

<div class="case-study">
    <h3>Case Study 2: $2,400 HOPD facility fee disputed &mdash; procedure was performed at independent ASC</h3>
    <p><strong>Situation:</strong> A Columbus patient had an outpatient knee procedure billed under a hospital outpatient department facility fee of $3,620. The procedure was physically performed at a facility located five miles from the main hospital campus, in a building not attached to the hospital.</p>
    <p><strong>Action:</strong> The patient requested the facility&rsquo;s CMS certification number from the billing department and verified through the CMS Provider Enrollment lookup that the specific location was certified as an ASC, not as an HOPD. He submitted a written dispute citing the incorrect facility type and the Medicare ASC vs. HOPD rate differential.</p>
    <p><strong>Outcome:</strong> The hospital corrected the billing to reflect the ASC rate. The facility fee was reduced from $3,620 to $1,220. <strong>Savings: $2,400.</strong></p>
</div>

<div class="case-study">
    <h3>Case Study 3: Time limit defense dismissed $7,200 Ohio medical debt lawsuit</h3>
    <p><strong>Situation:</strong> An Akron patient was sued by a medical debt collector for $7,200 on a hospital bill from January 2015. The collector filed the lawsuit in January 2025 &mdash; ten years after the original service date. The patient&rsquo;s last payment had been made in March 2016.</p>
    <p><strong>Action:</strong> The patient filed a written Answer and raised Ohio&rsquo;s 6-year time limit for consumer debt. The last payment was in March 2016. The lawsuit was filed in January 2025, almost nine years later. The time limit had run out.</p>
    <p><strong>Outcome:</strong> The collector did not contest the SOL defense. The court dismissed the case. <strong>Amount saved: $7,200.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Do Ohio hospitals have to provide charity care?</h3>
        <p>Yes, for patients with very low income. Under <a href="https://codes.ohio.gov/ohio-revised-code/section-5168.14" target="_blank" rel="noopener">ORC &sect; 5168.14</a>, hospitals that get HCAP funds must give free basic, medically necessary care to Ohio residents at or below the poverty line who are not on Medicaid. If you earn more, tax-exempt hospitals must have a written financial assistance policy under federal rules. Each hospital sets its own income limits, and you have 240 days from the first bill after you leave to apply.</p>
    </div>

    <div class="faq-item">
        <h3>Can Ohio hospitals garnish my wages for medical debt?</h3>
        <p>Yes, after a court judgment. Under ORC &sect; 2329.66, the maximum garnishment is the lesser of 25% of disposable income or the amount above 30 times the federal minimum wage ($217.50/week). A court judgment is required first &mdash; collectors cannot garnish wages without one. Your home is protected from forced sale over a health care debt, though a lien can be collected when you sell. Applying for financial assistance or negotiating a payment plan before a lawsuit is filed prevents reaching the judgment stage.</p>
    </div>

    <div class="faq-item">
        <h3>What is Ohio&rsquo;s statute of limitations on medical debt?</h3>
        <p>It is 6 years for most medical debt, under ORC &sect;&sect; 2305.06 and 2305.07. For consumer debt, the clock starts 30 days after your last charge or last payment, whichever is later. If you are sued after that, raise the time limit in your written response. Never ignore a lawsuit summons. A court can rule against you if you do not respond, even if the time limit has passed.</p>
    </div>

    <div class="faq-item">
        <h3>How do I file a complaint about an Ohio hospital billing error?</h3>
        <p>Submit a written dispute to the hospital&rsquo;s billing department, citing the specific line items in error and supporting documentation. If unresolved, contact the Ohio Department of Insurance for surprise bills and insurance disputes, or the Ohio Attorney General for unfair collection practices. Document every communication in writing and keep copies of all bills, letters, and responses.</p>
    </div>

    <div class="faq-item">
        <h3>What billing rights do Ohio hospital patients have?</h3>
        <p>Ohio hospitals must post their prices (ORC &sect; 3727.32). Surprise bills above your in-network share are banned for emergency care and for out-of-network care you did not choose at an in-network facility (ORC &sect; 3902.51). If you are uninsured, federal law gives you a written estimate before scheduled care. Residents at or below the poverty line may get free basic hospital care (ORC &sect; 5168.14).</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://codes.ohio.gov/ohio-revised-code/section-5168.14" target="_blank" rel="noopener">ORC &sect; 5168.14: Free Care for Residents at or Below the Poverty Line</a></li>
    <li><a href="https://codes.ohio.gov/ohio-revised-code/section-3727.32" target="_blank" rel="noopener">ORC &sect; 3727.32: Hospital Price Lists</a></li>
    <li><a href="https://codes.ohio.gov/ohio-revised-code/section-3902.51" target="_blank" rel="noopener">ORC &sect; 3902.51: Surprise Billing</a></li>
    <li><a href="https://codes.ohio.gov/ohio-revised-code/section-2329.66" target="_blank" rel="noopener">ORC &sect; 2329.66: Wage and Home Exemptions</a></li>
    <li><a href="https://codes.ohio.gov/ohio-revised-code/section-2305.06" target="_blank" rel="noopener">ORC &sect; 2305.06: Time Limit on Written Contracts</a></li>
    <li><a href="https://charitable.ohioago.gov/" target="_blank" rel="noopener">Ohio Attorney General: Charitable Ohio</a></li>
    <li><a href="https://codes.ohio.gov/ohio-revised-code/section-2305.07" target="_blank" rel="noopener">ORC &sect; 2305.07: Time Limit on Consumer Transactions</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital Financial Assistance Policies</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS &mdash; No Surprises Act: Balance Billing Protections for Patients</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
</ul>
""",
})
