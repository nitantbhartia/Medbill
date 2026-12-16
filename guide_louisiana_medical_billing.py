"""Guide: Louisiana Medical Billing Laws."""

from guides import register, _embed

register("louisiana-medical-billing", {
    "title": "Louisiana Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Louisiana patient rights: Medicaid up to 138% FPL, a 3-year limit on medical debt, public hospital care, garnishment limits and how to cut your bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Did Louisiana expand Medicaid?",
            "a": "Yes. Louisiana expanded Medicaid under the ACA, through Executive Order JBE 16-01, and coverage began July 1, 2016. The expansion covers adults earning up to 138% of the Federal Poverty Level — approximately $20,783 for a single person in 2026. Apply through the Louisiana Department of Health at ldh.la.gov. Medicaid can cover up to 3 months before the month you apply. For applications filed on or after January 1, 2027, that drops to 1 month for most adults ages 19 to 64.",
        },
        {
            "q": "What is the charity hospital legacy system in Louisiana?",
            "a": "Louisiana has a long history of publicly funded charity hospitals, originally established under the Huey Long administration. Today the LSU Health Care Services Division runs one public hospital, Lallie Kemp Regional Medical Center in Independence. Most of the other former charity hospitals moved to private partners. State law (RS 46:6) says residents who need care can be treated at the state-run hospitals, and no one can be refused emergency treatment. Tax-exempt private hospitals must have a financial assistance policy under federal law.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Louisiana?",
            "a": "Louisiana uses a civil law system with a unique approach to prescription periods (the civil law equivalent of statutes of limitations). Most medical debts have a 3-year prescriptive period under Louisiana Civil Code Article 3494, which covers open accounts and unpaid professional fees. If you acknowledge the debt, that can restart the clock (Article 3464). Get legal advice before you pay or sign anything on an old debt.",
        },
        {
            "q": "Does Louisiana protect patients from surprise medical bills?",
            "a": "Mostly through the federal No Surprises Act. You pay only in-network cost-sharing for emergency care and for most out-of-network care at in-network facilities. Ground ambulances are not covered. Louisiana law (RS 22:1874) adds that an in-network provider cannot bill you more than your plan's cost-sharing.",
        },
        {
            "q": "How much of my wages can be garnished for medical debt in Louisiana?",
            "a": "Louisiana limits wage garnishment to 25% of disposable earnings, consistent with federal limits under the Consumer Credit Protection Act. A creditor must first obtain a court judgment before garnishing wages — no garnishment without a lawsuit and a judgment. The creditor must also leave you at least 30 times the federal minimum wage each week (RS 13:3881). Consult a Louisiana attorney if you receive a garnishment notice.",
        },
    ],
    "body": f"""
<p class="lead">Louisiana is home to <strong>approximately 140 licensed hospitals</strong>, including a legacy network of publicly funded facilities that has served low-income patients for nearly a century. Louisiana expanded Medicaid in 2016, so adults with income up to 138% of the federal poverty level can qualify. This guide explains every protection available to Louisiana patients.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#medicaid">Louisiana Medicaid expansion</a></li>
        <li><a href="#charity-hospitals">Louisiana&rsquo;s charity hospital legacy system</a></li>
        <li><a href="#charity-care">Charity care at private hospitals</a></li>
        <li><a href="#surprise-billing">Surprise billing protections</a></li>
        <li><a href="#prescription">Prescriptive period on medical debt (3 years)</a></li>
        <li><a href="#debt-collection">Debt collection and wage garnishment</a></li>
        <li><a href="#how-to-dispute">How to dispute a Louisiana hospital bill</a></li>
        <li><a href="#bill-example">Annotated Louisiana hospital bill</a></li>
        <li><a href="#case-study">Illustrative examples</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="medicaid">1. Louisiana Medicaid expansion</h2>

<p>Louisiana expanded Medicaid to low-income adults through <a href="https://www.legis.la.gov/Legis/ViewDocument.aspx?d=1006874" target="_blank" rel="noopener">Executive Order JBE 16-01</a>. Coverage began July 1, 2016. This is one of the most important financial tools available to Louisiana patients.</p>

<p>Key details about Louisiana&rsquo;s Medicaid expansion:</p>
<ul>
    <li><strong>Income threshold:</strong> Adults (age 19&ndash;64) with household income at or below <strong>138% of the Federal Poverty Level</strong> <a href="https://ldh.la.gov/assets/medicaid/MedicaidEligibilityPolicy/H-3500.pdf" target="_blank" rel="noopener">qualify</a>. That&rsquo;s approximately $20,783 for a single person or $35,277 for a family of three in 2026.</li>
    <li><strong>Retroactive coverage:</strong> Medicaid can cover up to 3 months before the month you apply. <a href="https://ldh.la.gov/Medicaid/work-requirements" target="_blank" rel="noopener">Starting January 1, 2027</a>, that drops to 1 month for most adults ages 19 to 64, and 2 months for children, people 65 and older and people with disabilities.</li>
    <li><strong>Enrollment:</strong> Apply at <a href="https://ldh.la.gov/medicaid" target="_blank" rel="noopener">ldh.la.gov</a> or through Louisiana&rsquo;s combined benefits portal.</li>
</ul>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>138% FPL (Medicaid limit)</th><th>200% FPL (common charity care threshold)</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$15,650</td><td>$21,597</td><td>$31,300</td></tr>
        <tr><td>2 people</td><td>$21,150</td><td>$29,187</td><td>$42,300</td></tr>
        <tr><td>3 people</td><td>$26,650</td><td>$36,777</td><td>$53,300</td></tr>
        <tr><td>4 people</td><td>$32,150</td><td>$44,367</td><td>$64,300</td></tr>
        <tr><td>5 people</td><td>$37,650</td><td>$51,957</td><td>$75,300</td></tr>
        <tr><td>6 people</td><td>$43,150</td><td>$59,547</td><td>$86,300</td></tr>
    </tbody>
</table>

<p><em>FPL figures reflect 2026 HHS guidelines. Verify current thresholds at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a>.</em></p>

<div class="key-takeaway">
    <strong>Apply for Medicaid before paying any hospital bill.</strong> Louisiana&rsquo;s expansion covers adults earning up to 138% FPL, and retroactive coverage can pay recent bills (up to 3 months now, 1 month for most adults who apply in 2027 or later). Even if you were uninsured at the time of your visit, a retroactive Medicaid approval can eliminate the bill entirely. <a href="/charity-care">Check your eligibility now.</a>
</div>

<h2 id="charity-hospitals">2. Louisiana&rsquo;s charity hospital legacy system</h2>

<p>Louisiana has a unique public hospital tradition dating to the 1930s, when Huey Long championed free medical care for the poor. The successor is the <a href="https://lsuhospitals.org/about_us.aspx" target="_blank" rel="noopener">LSU Health Care Services Division</a>. It now runs one public hospital, Lallie Kemp Regional Medical Center in Independence. Most of the other former charity hospitals moved to private partners.</p>

<p>Key facts about the public hospital network:</p>
<ul>
    <li><strong>Who can get care:</strong> <a href="https://www.legis.la.gov/legis/Law.aspx?d=100969" target="_blank" rel="noopener">RS 46:6</a> says any Louisiana resident who needs medical care, insured or not, can be treated at a state-run general hospital. Emergency treatment can never be denied.</li>
    <li><strong>Post-Katrina restructuring:</strong> After Hurricane Katrina destroyed Charity Hospital in New Orleans in 2005, the system was restructured. University Medical Center New Orleans (a public-private partnership) replaced the old Charity Hospital on Tulane Avenue.</li>
    <li><strong>Income over 200% FPL:</strong> a state-run hospital may refuse non-emergency care if you will not pay reasonable charges. This rule covers hospitals the state runs. Ask other hospitals for their own financial assistance policy.</li>
</ul>

{_embed(mode="markup", title="Compare your Louisiana hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare.", height="420")}

<h2 id="charity-care">3. Charity care at Louisiana private hospitals</h2>

<p>In addition to the public hospital network, Louisiana&rsquo;s <strong>nonprofit private hospitals</strong> maintain charity care programs. Federal law requires every tax-exempt hospital to have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a> and tell patients about it. Each hospital sets its own income limits. For-profit hospitals are not covered by this rule.</p>

<p>How to access charity care at Louisiana private hospitals:</p>
<ol>
    <li>Ask the billing department for the &ldquo;financial assistance application&rdquo; or &ldquo;charity care application&rdquo; immediately after receiving your first bill.</li>
    <li>Gather income documentation: recent pay stubs, prior-year tax return, and bank statements.</li>
    <li>Apply within <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days</a> of your first bill after you leave the hospital. The hospital must wait at least 120 days before strong collection steps such as a lawsuit.</li>
    <li>Follow up in writing if you do not hear back within 30 days.</li>
</ol>

<div class="guide-cta-inline">
    <p><strong>Not sure if you qualify for charity care or Medicaid in Louisiana?</strong> BillKarma&rsquo;s free eligibility tool checks both programs simultaneously and generates a pre-filled application for your specific hospital. <a href="/charity-care">Check your eligibility &mdash; takes under 2 minutes.</a></p>
</div>

<h2 id="surprise-billing">4. Surprise billing protections</h2>

<p>Louisiana patients rely on the <strong>federal No Surprises Act</strong> (effective January 1, 2022) for protection against surprise medical bills. The NSA applies to all health plan types, including employer-sponsored self-funded plans that are not covered by most state insurance laws.</p>

<p>Key NSA protections for Louisiana patients:</p>
<ul>
    <li><strong>Emergency services:</strong> You owe only your in-network cost-sharing for emergency care, regardless of whether the treating providers are in your network.</li>
    <li><strong>In-network facility, out-of-network provider:</strong> If you receive care at an in-network hospital but are treated by an out-of-network anesthesiologist, radiologist, pathologist, or other ancillary provider, that provider cannot balance bill you or ask you to sign that right away.</li>
    <li><strong>Good Faith Estimates:</strong> Uninsured patients are entitled to a written Good Faith Estimate before any scheduled service costing $400 or more.</li>
</ul>

<p><strong>Louisiana law adds one rule.</strong> Under <a href="https://www.legis.la.gov/legis/Law.aspx?d=509035" target="_blank" rel="noopener">RS 22:1874</a>, a provider that is in your plan&rsquo;s network cannot bill you more than your plan&rsquo;s cost-sharing.</p>

<p>To report a No Surprises Act violation, contact the <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS No Surprises Help Desk</a> at 1-800-985-3059.</p>

<h2 id="prescription">5. Prescriptive period on medical debt in Louisiana (3 years)</h2>

<p>Louisiana&rsquo;s civil law tradition uses the term <strong>&ldquo;prescription&rdquo;</strong> rather than &ldquo;statute of limitations.&rdquo; Under <a href="https://www.legis.la.gov/legis/Law.aspx?d=110518" target="_blank" rel="noopener">Louisiana Civil Code Article 3494</a>, open accounts and unpaid fees for professional services have a <strong>3-year prescriptive period</strong>.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Louisiana Prescriptive Period</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Medical bill / open account</td><td>3 years</td><td>Applies to most hospital, physician, and lab bills under CC Art. 3494</td></tr>
        <tr><td>Written contract (signed agreement)</td><td>10 years</td><td><a href="https://www.legis.la.gov/legis/Law.aspx?d=110525" target="_blank" rel="noopener">CC Art. 3499</a>; can apply if you signed a written payment contract</td></tr>
        <tr><td>Court judgment</td><td>10 years (renewable)</td><td><a href="https://www.legis.la.gov/legis/Law.aspx?d=110527" target="_blank" rel="noopener">CC Art. 3501</a>. Always respond to lawsuits.</td></tr>
    </tbody>
</table>

<p><strong>Interruption of prescription in Louisiana:</strong> In Louisiana, some events &ldquo;interrupt&rdquo; the period, which restarts it:</p>
<ul>
    <li>The creditor files a lawsuit (<a href="https://www.legis.la.gov/legis/Law.aspx?d=110485" target="_blank" rel="noopener">CC Art. 3462</a>).</li>
    <li>You acknowledge the debt (<a href="https://www.legis.la.gov/legis/Law.aspx?d=110487" target="_blank" rel="noopener">CC Art. 3464</a>). The article does not say it must be in writing.</li>
</ul>
<p>A payment could be treated as acknowledging the debt. Check whether the 3 years have already run before you pay anything on an old bill.</p>

<h2 id="debt-collection">6. Debt collection and wage garnishment in Louisiana</h2>

<p>Louisiana protects <strong>75% of your disposable earnings</strong> from garnishment, and never less than 30 times the federal minimum wage per week (<a href="https://www.legis.la.gov/legis/Law.aspx?d=77632" target="_blank" rel="noopener">RS 13:3881</a>). Other protections:</p>

<ul>
    <li><strong>Homestead exemption:</strong> <a href="https://www.legis.la.gov/legis/Law.aspx?d=81983" target="_blank" rel="noopener">RS 20:1</a> protects up to $35,000 of your home&rsquo;s value. It protects the <strong>full value</strong> when the debt comes directly from a catastrophic or terminal illness or injury. That means uninsured health care debts over $10,000 that are also more than half of your average yearly income.</li>
    <li><strong>Judgment first.</strong> A creditor must obtain a court judgment before garnishing wages or seizing property. Respond to every lawsuit you receive.</li>
    <li><strong>Federal FDCPA protections.</strong> Third-party debt collectors are subject to federal Fair Debt Collection Practices Act rules. Abusive collection practices can be reported to the <a href="https://www.consumerfinance.gov/complaint/" target="_blank" rel="noopener">CFPB</a>.</li>
</ul>

<h2 id="how-to-dispute">7. How to dispute a Louisiana hospital bill</h2>

<h3>Step 1: Request a fully itemized bill</h3>
<p>Contact the hospital billing department by certified mail and request an itemized statement with every CPT code, revenue code, service description, and unit price. Under <a href="https://www.legis.la.gov/legis/Law.aspx?d=97952" target="_blank" rel="noopener">RS 40:2010</a>, a hospital must give you an itemized statement within 10 business days after discharge.</p>

<h3>Step 2: Verify Medicaid eligibility first</h3>
<p>Before paying or disputing, confirm whether you qualify for Louisiana Medicaid (up to 138% FPL). If you do, apply immediately &mdash; retroactive coverage can eliminate the bill. Call 1-888-342-6207 or apply at <a href="https://ldh.la.gov" target="_blank" rel="noopener">ldh.la.gov</a>.</p>

<h3>Step 3: Apply for charity care or financial assistance</h3>
<p>If you don&rsquo;t qualify for Medicaid, apply for the hospital&rsquo;s financial assistance program. Gather pay stubs, tax return, and bank statements. Submit with certified mail.</p>

<h3>Step 4: Check for billing errors</h3>
<p>Use our <a href="/calculator">Medicare rate calculator</a> to benchmark charges. Look for upcoded E&amp;M levels, duplicate charges, and unbundled procedures. Dispute each error in writing with specific CPT code references.</p>

<h3>Step 5: File complaints if needed</h3>
<ul>
    <li><strong>Billing disputes and hospital complaints:</strong> <a href="https://ldh.la.gov/index.cfm/page/155" target="_blank" rel="noopener">Louisiana Department of Health</a></li>
    <li><strong>No Surprises Act violations:</strong> <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS Help Desk</a> (1-800-985-3059)</li>
    <li><strong>Insurance complaints:</strong> <a href="https://www.ldi.la.gov/" target="_blank" rel="noopener">Louisiana Department of Insurance</a></li>
</ul>

<div class="key-takeaway">
    <strong>Louisiana&rsquo;s 3-year prescription period is powerful.</strong> Many patients don&rsquo;t realize their medical debt may already be time-barred. Use our <a href="/statute-of-limitations">free SOL tool</a> to check before making any payment or acknowledging a debt to a collector.
</div>

<h2 id="bill-example">8. Annotated Louisiana hospital bill</h2>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Pelican Bay Medical Center &mdash; Outpatient Surgery &mdash; Date of Service: 01/29/2026</div>
    <div class="line-item error">
        <span>99215 &mdash; Office/Outpatient Visit, Level 5 &nbsp; &#10060; <em>Level 5 requires high medical decision complexity. A pre-operative intake visit with an ASA Class I patient typically supports a 99213 or 99214. Request the physician&rsquo;s notes to verify the documented complexity.</em></span>
        <span>$485.00</span>
    </div>
    <div class="line-item flagged">
        <span>27447 &mdash; Total Knee Arthroplasty &nbsp; &#9888; <em>Medicare pays approximately $8,000 for this code in a hospital outpatient setting. At $42,000 billed, this is 5.3&times; Medicare. While common for hospital charges, use this benchmark in your charity care application or negotiation.</em></span>
        <span>$42,000.00</span>
    </div>
    <div class="line-item">
        <span>00400 &mdash; Anesthesia for procedures on extremities</span>
        <span>$3,200.00</span>
    </div>
    <div class="line-item">
        <span>73721 &mdash; MRI knee without contrast</span>
        <span>$2,800.00</span>
    </div>
    <div class="line-item error">
        <span>Separate bill from Southern Louisiana Anesthesia Group (out-of-network) &nbsp; &#10060; <em>If this anesthesiologist treated you at an in-network facility, this is a likely No Surprises Act violation. You owe only your in-network cost-sharing.</em></span>
        <span>$4,100.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$52,585.00</span>
    </div>
</div>

<h2 id="case-study">9. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study: $22,000 surgical bill covered by retroactive Medicaid &mdash; Baton Rouge</h3>
    <p><strong>Situation:</strong> A Baton Rouge fast-food worker underwent emergency appendectomy surgery. She was uninsured and received a $22,000 bill from a nonprofit hospital.</p>
    <p><strong>Patient profile:</strong> Single, annual income $19,500 &mdash; approximately 125% FPL. Within Louisiana&rsquo;s Medicaid expansion limit of 138% FPL.</p>
    <p><strong>Action:</strong> The patient was unaware she qualified for Medicaid. BillKarma identified her eligibility and helped her apply. She submitted the application within 60 days of the surgery.</p>
    <p><strong>Result:</strong> Louisiana Medicaid approved retroactive coverage for the month of the surgery. The hospital billed Medicaid and wrote off the patient&rsquo;s entire $22,000 balance.</p>
    <p><strong>Savings: $22,000.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: $4,100 anesthesia surprise bill eliminated &mdash; New Orleans</h3>
    <p><strong>Situation:</strong> A New Orleans patient had outpatient shoulder surgery at an in-network hospital. The surgeon was in-network; the anesthesiologist was not. The patient received a $4,100 balance bill from the anesthesiology group after insurance paid its share.</p>
    <p><strong>Action:</strong> The patient disputed the bill under the federal No Surprises Act, which bars an out-of-network anesthesiologist at an in-network hospital from balance billing. A complaint was filed with CMS.</p>
    <p><strong>Result:</strong> The anesthesiology group withdrew the balance bill within 3 weeks. The patient owed only their in-network surgical copay.</p>
    <p><strong>Savings: $4,100.</strong></p>
</div>

<div class="key-takeaway">
    <strong>Check Medicaid before charity care.</strong> Louisiana&rsquo;s Medicaid expansion covers adults up to 138% FPL with retroactive eligibility. If you qualify, the bill can be eliminated entirely &mdash; no negotiation needed. <a href="/charity-care">Check your eligibility now.</a>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://ldh.la.gov/medicaid" target="_blank" rel="noopener">Louisiana Department of Health: Medicaid</a></li>
    <li><a href="https://www.legis.la.gov/Legis/ViewDocument.aspx?d=1006874" target="_blank" rel="noopener">Louisiana HCR 108 (2016), describing Executive Order JBE 16-01 on Medicaid expansion</a></li>
    <li><a href="https://ldh.la.gov/Medicaid/work-requirements" target="_blank" rel="noopener">Louisiana Department of Health: Medicaid changes starting January 1, 2027</a></li>
    <li><a href="https://www.legis.la.gov/legis/Law.aspx?d=100969" target="_blank" rel="noopener">RS 46:6: Admission to state hospitals</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.legis.la.gov/legis/Law.aspx?d=110518" target="_blank" rel="noopener">Civil Code Art. 3494: Three-year prescription</a></li>
    <li><a href="https://www.legis.la.gov/legis/Law.aspx?d=77632" target="_blank" rel="noopener">RS 13:3881: Garnishment and exempt property</a></li>
    <li><a href="https://www.legis.la.gov/legis/Law.aspx?d=81983" target="_blank" rel="noopener">RS 20:1: Homestead exemption</a></li>
    <li><a href="https://www.legis.la.gov/legis/Law.aspx?d=97952" target="_blank" rel="noopener">RS 40:2010: Itemized hospital statements</a></li>
    <li><a href="https://www.legis.la.gov/legis/Law.aspx?d=509035" target="_blank" rel="noopener">RS 22:1874: Billing by in-network providers</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
</ul>
""",
})
