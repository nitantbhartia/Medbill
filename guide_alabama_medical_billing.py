"""Guide: Alabama Medical Billing Laws."""

from guides import register, _embed

register("alabama-medical-billing", {
    "title": "Alabama Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Nonprofit Alabama hospitals must have a charity care policy under federal law. Learn the 3- and 6-year debt time limits and the wage garnishment cap.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Are Alabama hospitals required to provide charity care?",
            "a": "Yes, for nonprofit hospitals, under federal law. Section 501(r) of the tax code requires every tax-exempt hospital to have a written financial assistance policy and to publicize it. We did not find an Alabama statute that adds its own requirement. For-profit hospitals are not covered, but many offer discounts. Ask the billing office for the financial assistance application as soon as you get a bill.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Alabama?",
            "a": "It depends on the type of debt. Signed written agreements and settled (stated) accounts have a 6-year limit under Alabama Code § 6-2-34. Open accounts have a 3-year limit under § 6-2-37, counted from the last item on the account or the date it was due. A partial payment made before the limit runs out can restart the clock. A payment made after it has run out does not.",
        },
        {
            "q": "Did Alabama expand Medicaid?",
            "a": "No. Alabama is one of the states that has not expanded Medicaid under the ACA. Alabama Medicaid remains very restrictive: most adults without children are not eligible regardless of income. Parents with dependent children may qualify only if household income is below about 18% of the Federal Poverty Level — roughly $4,400 per year for a family of three. The coverage gap affects hundreds of thousands of low-income Alabamians who earn too much for Medicaid but too little for ACA marketplace subsidies.",
        },
        {
            "q": "How much of my wages can be garnished for medical debt in Alabama?",
            "a": "Alabama follows federal garnishment limits: up to 25% of disposable earnings per week, or the amount by which disposable earnings exceed 30 times the federal minimum wage ($7.25/hour), whichever is less. Alabama Code § 6-10-7 also shields 75% of your wages. A creditor must first sue you and obtain a court judgment before any garnishment can begin. Responding to any collections lawsuit is critical — a default judgment allows immediate garnishment.",
        },
        {
            "q": "Does Alabama have surprise billing protections?",
            "a": "Yes. The federal No Surprises Act covers emergency care and most out-of-network care at in-network facilities. Ancillary providers, like anesthesiologists and radiologists, cannot ask you to waive it. The federal law leaves out ground ambulances, but Alabama Act 2026-349 fills that gap. Since October 1, 2026, ambulance services can bill patients in state-regulated health plans only their in-network cost-sharing for covered services. Report federal violations to CMS at 1-800-985-3059.",
        },
    ],
    "body": f"""
<p class="lead">Alabama has one of the highest rates of uninsured residents in the nation &mdash; approximately <strong>11.5% of Alabamians lacked health coverage in 2025</strong> &mdash; and the state has not expanded Medicaid, leaving a significant coverage gap. Federal law requires nonprofit hospitals to have a charity care policy, but you usually have to ask and apply. This guide covers every protection available to Alabama patients.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charity-care">Charity care at Alabama nonprofit hospitals</a></li>
        <li><a href="#medicaid">Alabama Medicaid: who qualifies</a></li>
        <li><a href="#surprise-billing">Surprise billing protections (No Surprises Act)</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on medical debt</a></li>
        <li><a href="#debt-collection">Debt collection and wage garnishment</a></li>
        <li><a href="#how-to-dispute">How to dispute an Alabama hospital bill</a></li>
        <li><a href="#bill-example">Annotated Alabama hospital bill</a></li>
        <li><a href="#case-study">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charity-care">1. Charity care at Alabama nonprofit hospitals</h2>

<p>We did not find an Alabama statute that requires hospitals to offer charity care. The duty comes from <strong>federal tax law</strong>: section 501(r) applies to every tax-exempt (nonprofit) hospital in Alabama. <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">The federal rules</a> require:</p>

<ul>
    <li><strong>A written policy.</strong> It must say who qualifies, whether care is free or discounted, and how to apply.</li>
    <li><strong>Public notice.</strong> The policy, a plain-language summary and the application must be free on the hospital&rsquo;s website and on paper if you ask.</li>
    <li><strong>Time to apply.</strong> You have <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days from the first bill after discharge</a>. The hospital must wait at least 120 days before steps such as suing you or reporting the debt to a credit bureau.</li>
    <li><strong>No set income limit.</strong> Each hospital chooses its own cutoff, so read your hospital&rsquo;s policy.</li>
</ul>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>200% FPL (typical free care threshold)</th><th>300% FPL (typical discount threshold)</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$15,650</td><td>$31,300</td><td>$46,950</td></tr>
        <tr><td>2 people</td><td>$21,150</td><td>$42,300</td><td>$63,450</td></tr>
        <tr><td>3 people</td><td>$26,650</td><td>$53,300</td><td>$79,950</td></tr>
        <tr><td>4 people</td><td>$32,150</td><td>$64,300</td><td>$96,450</td></tr>
        <tr><td>5 people</td><td>$37,650</td><td>$75,300</td><td>$112,950</td></tr>
        <tr><td>6 people</td><td>$43,150</td><td>$86,300</td><td>$129,450</td></tr>
    </tbody>
</table>

<p><em>FPL figures reflect 2026 HHS guidelines. Individual hospital thresholds may differ &mdash; always request your hospital&rsquo;s specific policy in writing.</em></p>

<div class="key-takeaway">
    <strong>Alabama&rsquo;s Medicaid gap is real &mdash; charity care is often the only option.</strong> With Medicaid covering only those below roughly 18% FPL, many low-income Alabama workers fall into the coverage gap. Nonprofit hospital charity care programs are often the only path to relief. <a href="/charity-care">Use BillKarma&rsquo;s eligibility tool</a> to check if you qualify and generate a pre-filled application.
</div>

<h2 id="medicaid">2. Alabama Medicaid: who qualifies</h2>

<p>Alabama is one of 10 states that has <strong>not expanded Medicaid</strong> under the Affordable Care Act as of 2026. Alabama Medicaid eligibility remains extremely narrow:</p>

<ul>
    <li><strong>Parents and caretaker relatives:</strong> Income must be at or below approximately 18% FPL (about $4,400/year for a family of three). This is one of the lowest thresholds in the nation.</li>
    <li><strong>Childless adults:</strong> Generally ineligible for Medicaid regardless of income, unless they qualify on the basis of disability or pregnancy.</li>
    <li><strong>Pregnant women:</strong> Covered up to 146% FPL during pregnancy and for <a href="https://www.medicaid.alabama.gov/documents/3.0_Apply/3.1_General_Info/3.1_Medicaid_Eligibility_Groups_Grid_3-11-26.pdf" target="_blank" rel="noopener">12 months after the birth</a>.</li>
    <li><strong>Children (CHIP/ALL Kids):</strong> Available to children in households up to 312% FPL.</li>
    <li><strong>Elderly and disabled:</strong> Income and asset tests apply; contact Alabama Medicaid Agency for specifics.</li>
</ul>

<p>If you fall in the coverage gap &mdash; income above Medicaid limits but below the ACA marketplace subsidy threshold (100% FPL for marketplace eligibility) &mdash; your best options are hospital charity care, negotiating directly with the billing department, and checking eligibility for the <a href="https://medicaid.alabama.gov/" target="_blank" rel="noopener">Alabama Medicaid Agency</a>&rsquo;s special programs.</p>

{_embed(mode="markup", title="Compare your Alabama hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare.", height="420")}

<h2 id="surprise-billing">3. Surprise billing protections (No Surprises Act)</h2>

<p>Most protection in Alabama comes from the <strong>federal No Surprises Act</strong>, which took effect January 1, 2022. A new state law adds protection for ground ambulance bills.</p>

<p>Under the NSA, patients are protected from balance billing in these situations:</p>

<ul>
    <li><strong>Emergency services:</strong> Out-of-network providers at emergency facilities cannot balance bill patients. You owe only your in-network cost-sharing amount, regardless of which providers treated you.</li>
    <li><strong>Ancillary providers at in-network facilities:</strong> Out-of-network anesthesiologists, radiologists, pathologists, assistant surgeons, and hospitalists at in-network hospitals cannot balance bill you. They also cannot ask you to waive this protection.</li>
    <li><strong>Good Faith Estimates:</strong> Uninsured patients must receive a written Good Faith Estimate before any scheduled service costing $400 or more. If the final bill exceeds the estimate by more than $400, you can dispute it through the Patient-Provider Dispute Resolution process.</li>
    <li><strong>Air ambulance:</strong> Out-of-network air ambulance providers cannot balance bill beyond in-network cost-sharing amounts.</li>
    <li><strong>Ground ambulance (Alabama law):</strong> The federal act does not cover ground ambulances. <a href="https://alaleg.gov/legislation/SB269-2026RS" target="_blank" rel="noopener">Alabama Act 2026-349</a> does. Since October 1, 2026, an ambulance service may collect only your in-network cost-sharing for covered services, even if it is out of network. It applies to health plans issued in Alabama. It does not apply to Medicaid, and a self-funded employer plan may not be covered. The law is set to end on June 1, 2029.</li>
</ul>

<div class="guide-cta-inline">
    <p><strong>Received an unexpected out-of-network bill in Alabama?</strong> BillKarma automatically checks your bill for No Surprises Act violations and generates a dispute letter with the correct legal citations. <a href="/scan">Upload your bill free &mdash; takes under 2 minutes.</a></p>
</div>

<h2 id="statute-of-limitations">4. Statute of limitations on medical debt in Alabama</h2>

<p>Alabama has <strong>two time limits</strong> that can apply to a medical bill. Signed written agreements and settled (stated) accounts have a <strong>6-year</strong> limit under <a href="https://alaleg.gov/code-of-alabama?section=6-2-34" target="_blank" rel="noopener">Alabama Code &sect;&nbsp;6-2-34</a>. Open accounts have a <strong>3-year</strong> limit under <a href="https://alaleg.gov/code-of-alabama?section=6-2-37" target="_blank" rel="noopener">&sect;&nbsp;6-2-37</a>. Which one fits your bill depends on what you signed, so check your paperwork.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Alabama SOL</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Written contract (signed payment plan or financial agreement)</td><td>6 years</td><td>Admission paperwork you signed may count as a written contract</td></tr>
        <tr><td>Open account (no signed contract)</td><td>3 years</td><td>Counted from the last item on the account or the date it was due</td></tr>
        <tr><td>Court judgment</td><td>20 years</td><td><a href="https://alaleg.gov/code-of-alabama?section=6-2-32" target="_blank" rel="noopener">&sect;&nbsp;6-2-32</a>. Always respond to a collections lawsuit, because a default judgment lasts this long too</td></tr>
    </tbody>
</table>

<p><strong>Warning:</strong> Do not assume an old debt is expired without checking the date of the last payment. Under <a href="https://alaleg.gov/code-of-alabama?section=6-2-16" target="_blank" rel="noopener">&sect;&nbsp;6-2-16</a>, a partial payment made before the limit runs out, or a signed written promise to pay, can restart the clock. A payment made after the limit has run out does not. Use our <a href="/statute-of-limitations">SOL lookup tool</a> before making any payment on old medical debt.</p>

<h2 id="debt-collection">5. Debt collection and wage garnishment in Alabama</h2>

<h3>Wage garnishment limits</h3>
<p>Alabama follows federal garnishment limits: up to <strong>25% of disposable earnings</strong>, or the amount by which weekly disposable earnings exceed 30 times the federal minimum wage, whichever is less (<a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">15 U.S.C. 1673</a>). State law, <a href="https://alaleg.gov/code-of-alabama?section=6-10-7" target="_blank" rel="noopener">Alabama Code &sect;&nbsp;6-10-7</a>, also shields 75% of your wages.</p>

<ul>
    <li>A creditor must first win a court judgment before garnishing wages. Never ignore a collections lawsuit.</li>
    <li>Section 6-10-7 gives no extra wage protection for being the head of a household.</li>
    <li>Certain income sources are exempt from garnishment entirely: Social Security benefits, veterans&rsquo; benefits, unemployment compensation, and workers&rsquo; compensation payments.</li>
</ul>

<h3>Property exemptions</h3>
<p>Alabama protects part of your home and belongings from sale to pay a judgment. The State Treasurer <a href="https://treasury.alabama.gov/resources/consumer-price-index-law/" target="_blank" rel="noopener">adjusts the amounts</a> every three years:</p>
<ul>
    <li><strong>Home:</strong> $18,800 for each owner, rising to $20,475 for exemptions claimed on or after April 1, 2027 (<a href="https://alaleg.gov/code-of-alabama?section=6-10-2" target="_blank" rel="noopener">&sect;&nbsp;6-10-2</a>).</li>
    <li><strong>Age 62 or older, or disabled:</strong> $56,400, under a 2026 change to the same law.</li>
    <li><strong>Personal property:</strong> $9,400, rising to $10,225 for exemptions claimed on or after April 1, 2027, plus clothing, family pictures and books (<a href="https://alaleg.gov/code-of-alabama?section=6-10-6" target="_blank" rel="noopener">&sect;&nbsp;6-10-6</a>).</li>
</ul>
<p>The amount that applies can depend on when the debt began. Do not ignore court papers, and ask a lawyer or legal aid office how to claim these.</p>

<h2 id="how-to-dispute">6. How to dispute an Alabama hospital bill</h2>

<h3>Step 1: Request a fully itemized bill</h3>
<p>Contact the hospital billing department in writing and request an itemized statement with every CPT code, revenue code, service description, date, quantity, and unit price. We did not confirm an Alabama law on itemized bills, but <a href="https://www.law.cornell.edu/cfr/text/45/164.524" target="_blank" rel="noopener">federal privacy rules</a> give you the right to copies of your billing records, usually within 30 days.</p>

<h3>Step 2: Verify each charge against Medicare rates</h3>
<p>Use our <a href="/calculator">Medicare rate calculator</a> to benchmark each charge.</p>

<h3>Step 3: Apply for charity care</h3>
<p>Request the financial assistance application from the billing department. Gather income documentation: recent pay stubs, last year&rsquo;s tax return, and bank statements. Submit by certified mail and keep a copy of everything.</p>

<h3>Step 4: Negotiate a settlement if you don&rsquo;t qualify for full charity care</h3>
<p>Alabama hospitals routinely accept lump-sum settlements of 40&ndash;60 cents on the dollar for self-pay patients. Always negotiate before paying in full and get the settlement agreement in writing.</p>

<h3>Step 5: File complaints if the hospital refuses to cooperate</h3>
<ul>
    <li><strong>Hospital care or licensing problem:</strong> <a href="https://www.alabamapublichealth.gov/providerstandards/complaints.html" target="_blank" rel="noopener">Alabama Department of Public Health, Health Facility Division</a></li>
    <li><strong>No Surprises Act violation:</strong> <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS No Surprises Help Desk</a> (1-800-985-3059)</li>
    <li><strong>Debt collection abuse:</strong> <a href="https://www.consumerfinance.gov/complaint/" target="_blank" rel="noopener">CFPB</a> or <a href="https://www.alabamaag.gov/consumer-complaint/" target="_blank" rel="noopener">Alabama Attorney General Consumer Protection</a></li>
</ul>

<div class="key-takeaway">
    <strong>Do not wait for the clock to run out.</strong> A collector has 3 to 6 years to sue you in Alabama, depending on the type of debt. Focus on charity care, negotiation, and payment plans well before the debt reaches collections.
</div>

<h2 id="bill-example">7. Annotated Alabama hospital bill</h2>

<p>The following example shows a common pattern at Alabama hospitals: an upcoded inpatient diagnosis, duplicate lab charges, and charges well above Medicare benchmarks.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Magnolia Regional Medical Center &mdash; Inpatient Admission &mdash; Date of Service: 02/08/2026</div>
    <div class="line-item error">
        <span>DRG 291 &mdash; Heart Failure with MCC &nbsp; &#10060; <em>MCC (Major Complication/Comorbidity) DRGs pay significantly more than standard DRGs. If your chart notes don&rsquo;t document a major complication, this diagnosis code may be upcoded. Request your Discharge Summary and compare documented diagnoses to the DRG billed.</em></span>
        <span>$28,400.00</span>
    </div>
    <div class="line-item flagged">
        <span>85025 &mdash; CBC with differential &times; 3 on same day &nbsp; &#9888; <em>Three CBCs on the same calendar day is unusual unless the patient was critically unstable. Request nursing notes confirming each was medically necessary and ordered separately.</em></span>
        <span>$585.00</span>
    </div>
    <div class="line-item">
        <span>93306 &mdash; Echocardiogram with Doppler</span>
        <span>$2,100.00</span>
    </div>
    <div class="line-item">
        <span>36415 &mdash; Venipuncture (blood draw) &times; 4</span>
        <span>$340.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$31,425.00</span>
    </div>
</div>

<p><strong>How to address each issue:</strong></p>
<ul>
    <li><strong>Upcoded DRG ($28,400):</strong> Request your complete medical record and Discharge Summary. Compare documented diagnoses to the DRG billed. If a major complication is not clearly documented, dispute the DRG with supporting medical records. Consider consulting a medical billing advocate.</li>
    <li><strong>Duplicate CBC charges ($585):</strong> Request nursing notes and physician orders for each blood draw. If orders were not separately documented for each test, dispute the duplicates.</li>
    <li><strong>Charity care eligibility:</strong> With a $31,425 bill, any patient earning under 200&ndash;300% FPL should ask for the hospital&rsquo;s financial assistance application. A patient who qualifies could owe little or nothing.</li>
</ul>

<h2 id="case-study">8. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study: $18,700 hospital bill reduced by 85% in Birmingham</h3>
    <p><strong>Situation:</strong> An uninsured Birmingham resident was hospitalized for pneumonia for 3 days at a UAB-affiliated nonprofit hospital. The total bill was $18,700, including room charges, IV antibiotics, chest X-rays, and multiple lab panels.</p>
    <p><strong>Patient profile:</strong> Single adult, annual income $24,000 &mdash; approximately 153% FPL. Below the hospital&rsquo;s 200% FPL charity care threshold.</p>
    <p><strong>Action:</strong> The patient uploaded the bill to BillKarma, which identified duplicate lab charges and confirmed charity care eligibility under the hospital&rsquo;s policy. BillKarma generated both a charity care application and a dispute letter for the duplicate charges.</p>
    <p><strong>Result:</strong> The hospital approved the charity care application and wrote off $16,000. The duplicate lab charges ($700) were removed following the dispute. The patient owed $2,000, which was set up as a no-interest payment plan of $50/month.</p>
    <p><strong>Savings: $16,700.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: $3,200 time-barred debt dismissed in Huntsville</h3>
    <p><strong>Situation:</strong> A Huntsville resident received a collections notice for a $3,200 medical bill from 2019. A debt buyer had purchased the account and was threatening to sue.</p>
    <p><strong>Action:</strong> The patient used BillKarma&rsquo;s SOL lookup tool. The last payment on the account was in January 2020, making the debt exactly at Alabama&rsquo;s longer 6-year limit for written contracts in January 2026. The patient sent a debt validation letter and informed the collector that any lawsuit would be met with an SOL defense.</p>
    <p><strong>Result:</strong> The debt buyer ceased contact. The account was too close to the SOL boundary to make litigation economically viable.</p>
    <p><strong>Savings: $3,200.</strong></p>
</div>

<div class="key-takeaway">
    <strong>Don&rsquo;t pay old bills without checking the SOL first.</strong> Alabama&rsquo;s limit is 3 years for open accounts and 6 years for written contracts. Use our <a href="/statute-of-limitations">free SOL tool</a> before making any payment. A partial payment before the limit runs out can restart the clock.
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Are Alabama hospitals required to provide charity care?</h3>
        <p>Yes &mdash; nonprofit hospitals are required by federal law (section 501(r)) to have a written charity care policy. The law does not set a minimum income threshold, so policies vary by hospital. Always ask for the financial assistance application directly. For-profit hospitals are not covered by this mandate but many voluntarily offer discounts for self-pay patients.</p>
    </div>
    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in Alabama?</h3>
        <p>It is 6 years for signed written agreements and settled accounts (AL Code &sect;&nbsp;6-2-34) and 3 years for open accounts (&sect;&nbsp;6-2-37). A partial payment made before the limit runs out can restart the clock. Check your specific debt&rsquo;s SOL status with our <a href="/statute-of-limitations">lookup tool</a> before making any payment to a collector.</p>
    </div>
    <div class="faq-item">
        <h3>Did Alabama expand Medicaid?</h3>
        <p>No. Alabama is one of the states that has not expanded Medicaid under the ACA. Most adults without dependent children are ineligible for Alabama Medicaid regardless of income. Parents may qualify only if income is below roughly 18% FPL. If you fall in the coverage gap, hospital charity care is often the most effective path to reducing your bill.</p>
    </div>
    <div class="faq-item">
        <h3>How much of my wages can be garnished for medical debt in Alabama?</h3>
        <p>Alabama follows federal garnishment limits: up to 25% of disposable earnings or the amount exceeding 30 times the federal minimum wage, whichever is less. State law also shields 75% of your wages. A creditor must first obtain a court judgment before garnishing wages. Always respond to collections lawsuits, because a judgment can be enforced for up to 20 years.</p>
    </div>
    <div class="faq-item">
        <h3>Does Alabama have surprise billing protections?</h3>
        <p>Yes. The federal No Surprises Act (effective January 2022) bars balance bills for emergency services and for out-of-network ancillary care at in-network facilities. Since October 1, 2026, Alabama Act 2026-349 also limits ground ambulance bills to your in-network cost-sharing if your health plan is regulated by the state. Report violations to CMS at <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">cms.gov/nosurprises</a> or call 1-800-985-3059.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://alaleg.gov/code-of-alabama?section=6-2-34" target="_blank" rel="noopener">Alabama Code &sect; 6-2-34: Six-year limit on written contracts and stated accounts</a></li>
    <li><a href="https://alaleg.gov/code-of-alabama?section=6-2-37" target="_blank" rel="noopener">Alabama Code &sect; 6-2-37: Three-year limit on open accounts</a></li>
    <li><a href="https://alaleg.gov/code-of-alabama?section=6-2-16" target="_blank" rel="noopener">Alabama Code &sect; 6-2-16: Partial payments and written promises</a></li>
    <li><a href="https://alaleg.gov/code-of-alabama?section=6-10-7" target="_blank" rel="noopener">Alabama Code &sect; 6-10-7: Wage exemption</a></li>
    <li><a href="https://alaleg.gov/code-of-alabama?section=6-10-2" target="_blank" rel="noopener">Alabama Code &sect; 6-10-2: Homestead exemption</a></li>
    <li><a href="https://treasury.alabama.gov/resources/consumer-price-index-law/" target="_blank" rel="noopener">Alabama State Treasurer: Adjusted exemption amounts</a></li>
    <li><a href="https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2026RS/SB269-enr.pdf" target="_blank" rel="noopener">Alabama Act 2026-349 (SB269): Ground ambulance billing</a></li>
    <li><a href="https://medicaid.alabama.gov/" target="_blank" rel="noopener">Alabama Medicaid Agency: Eligibility and Enrollment</a></li>
    <li><a href="https://www.medicaid.alabama.gov/documents/3.0_Apply/3.1_General_Info/3.1_Medicaid_Eligibility_Groups_Grid_3-11-26.pdf" target="_blank" rel="noopener">Alabama Medicaid: Eligibility groups (2026)</a></li>
    <li><a href="https://www.alabamapublichealth.gov/providerstandards/complaints.html" target="_blank" rel="noopener">Alabama Department of Public Health: Filing Complaints</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
</ul>
""",
})
