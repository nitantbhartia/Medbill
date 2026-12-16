"""Guide: Iowa Medical Billing Laws."""

from guides import register, _embed

register("iowa-medical-billing", {
    "title": "Iowa Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Iowa patient rights: federal charity care rules, Medicaid up to 138% FPL, 5- and 10-year debt limits, yearly garnishment caps and how to cut your bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Are Iowa hospitals required to offer charity care?",
            "a": "Tax-exempt hospitals are, under federal law. Section 501(r) says they must have a written financial assistance policy and tell patients about it. You have 240 days from the first bill after you leave the hospital to apply. The hospital must wait at least 120 days before strong collection steps such as a lawsuit. Each hospital sets its own income limits. The federal rule does not cover for-profit hospitals. We did not find an Iowa law that requires hospitals to offer charity care.",
        },
        {
            "q": "Does Iowa have Medicaid expansion?",
            "a": "Yes. Iowa expanded Medicaid under the ACA through its Iowa Health and Wellness Plan (IHAWP), covering adults earning up to 138% of the Federal Poverty Level — approximately $20,783 for a single person in 2026. Iowa implemented expansion through a private managed care model. Apply at hhs.iowa.gov or call 1-800-338-8366. Coverage starts the first day of the month you apply, so apply in the same month as your care if you can. Only pregnant women, babies under 1 and nursing home residents can get earlier months covered.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Iowa?",
            "a": "Under Iowa Code § 614.1, it is 10 years for a written contract and 5 years for a contract that is not in writing. If you signed a financial responsibility form, a collector may argue that the 10-year limit applies. Get legal advice before you pay or sign anything on an old debt, because that could affect the time limit.",
        },
        {
            "q": "What is the Iowa Consumer Credit Code and how does it protect patients?",
            "a": "The Iowa Consumer Credit Code (Iowa Code § 537) limits how debts can be collected. Section 537.7103 bars illegal threats, harassment and false statements by debt collectors. Section 537.5201 lets consumers sue over violations. Iowa's code works alongside the federal Fair Debt Collection Practices Act. The Iowa Attorney General's Consumer Protection Division takes complaints about debt collectors.",
        },
        {
            "q": "Does Iowa protect patients from surprise medical bills?",
            "a": "Iowa patients rely on the federal No Surprises Act (effective January 1, 2022) for surprise billing protection. Iowa Code § 514C.16 also makes state-regulated health plans cover emergency care, even out of network. Under the federal law, you pay only in-network cost-sharing for emergency care and for most out-of-network care at in-network facilities. Ground ambulances are not covered. Report violations to CMS at 1-800-985-3059.",
        },
    ],
    "body": f"""
<p class="lead">Iowa is home to <strong>over 100 licensed hospitals</strong>, many of them critical access facilities in rural communities. Federal law requires tax-exempt hospitals to have a financial assistance policy. Iowa expanded Medicaid through the Iowa Health and Wellness Plan, and the Iowa Consumer Credit Code limits abusive debt collection. Iowa also caps how much of your pay one creditor can take in a year.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charity-care">Charity care at Iowa hospitals</a></li>
        <li><a href="#medicaid">Iowa Medicaid expansion (Iowa Health and Wellness Plan)</a></li>
        <li><a href="#surprise-billing">Surprise billing protections (No Surprises Act)</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on medical debt (5 or 10 years)</a></li>
        <li><a href="#iowa-consumer-credit">Iowa Consumer Credit Code protections</a></li>
        <li><a href="#debt-collection">Debt collection and wage garnishment</a></li>
        <li><a href="#how-to-dispute">How to dispute an Iowa hospital bill</a></li>
        <li><a href="#bill-example">Annotated Iowa hospital bill</a></li>
        <li><a href="#case-study">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charity-care">1. Charity care at Iowa hospitals</h2>

<p>We did not find an Iowa law that requires hospitals to offer charity care. The main rule is federal. <strong>Section 501(r)</strong> of the tax code covers every tax-exempt hospital. It does not cover for-profit hospitals. Key requirements include:</p>

<ul>
    <li><strong>Written policy required.</strong> The hospital must have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a> and post it on its website.</li>
    <li><strong>Patient notice.</strong> The hospital must tell patients about the policy, including on billing statements. The policy must say who qualifies and how to apply.</li>
    <li><strong>Waiting period before strong collection steps.</strong> The hospital must wait <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">at least 120 days</a> after the first bill before steps such as a lawsuit or credit reporting. It must also make reasonable efforts to find out if you qualify for help.</li>
    <li><strong>No set income limit.</strong> Each hospital sets its own. The table below shows common income levels, not legal limits.</li>
    <li><strong>Application window.</strong> You have 240 days from the first bill after you leave the hospital to apply.</li>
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

<p><em>FPL figures reflect 2026 HHS guidelines. Individual hospital policies vary. Confirm thresholds at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a>.</em></p>

<div class="key-takeaway">
    <strong>Ask for the financial assistance application before you pay.</strong> If a tax-exempt hospital sues you without telling you about its policy first, that may break the federal 501(r) rules. Write down the dates of every bill and notice. <a href="/charity-care">Check your eligibility now.</a>
</div>

<h2 id="medicaid">2. Iowa Medicaid expansion (Iowa Health and Wellness Plan)</h2>

<p>Iowa expanded Medicaid under the ACA through the <strong>Iowa Health and Wellness Plan (IHAWP)</strong>, covering adults earning up to 138% of the Federal Poverty Level. Iowa implemented its expansion through a managed care model (privatized Medicaid).</p>

<p>Key details:</p>
<ul>
    <li><strong>Income threshold:</strong> Adults (age 19&ndash;64) with income at or below <strong>138% FPL</strong> qualify. Approximately $20,783 single / $44,367 family of four in 2026.</li>
    <li><strong>When coverage starts:</strong> the <a href="https://www.legis.iowa.gov/docs/iac/rule/441.74.5.pdf" target="_blank" rel="noopener">first day of the month you apply</a>, or later if you did not yet qualify. Iowa ended the older 3-month look-back for most people. It still applies to pregnant women, babies under 1 and nursing home residents, but <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">a federal change</a> cuts it to 2 months for applications filed on or after January 1, 2027. Apply in the same month as your hospital visit if you can.</li>
    <li><strong>Managed care organizations (MCOs):</strong> most members get care through a <a href="https://hhs.iowa.gov/medicaid/plans-programs/iowa-health-link" target="_blank" rel="noopener">private health plan</a>: Iowa Total Care, Molina Healthcare of Iowa or Wellpoint Iowa. Ask the hospital which plans it accepts.</li>
    <li><strong>Children (Hawki):</strong> <a href="https://hhs.iowa.gov/medicaid/plans-programs/hawki" target="_blank" rel="noopener">Hawki</a> covers children under 19 in families that earn too much for Medicaid but cannot afford private insurance. No family pays more than $40 a month.</li>
    <li><strong>Apply:</strong> <a href="https://hhs.iowa.gov/medicaid/plans-programs/iowa-health-wellness-plan" target="_blank" rel="noopener">hhs.iowa.gov/medicaid/plans-programs/iowa-health-wellness-plan</a> or call 1-800-338-8366.</li>
</ul>

{_embed(mode="markup", title="Compare your Iowa hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare.", height="420")}

<h2 id="surprise-billing">3. Surprise billing protections (No Surprises Act)</h2>

<p>Iowa patients rely on the <strong>federal No Surprises Act</strong> (effective January 1, 2022) for most surprise billing protection. Iowa law adds one rule: state-regulated health plans must <a href="https://www.legis.iowa.gov/docs/code/514C.16.pdf" target="_blank" rel="noopener">cover emergency services</a> even when the provider is out of network, with no prior approval.</p>

<p>Key NSA protections:</p>
<ul>
    <li><strong>Emergency services:</strong> In-network cost-sharing only, regardless of which providers treat you.</li>
    <li><strong>Ancillary providers at in-network facilities:</strong> Out-of-network anesthesiologists, radiologists, pathologists, and other ancillary providers at in-network hospitals cannot balance bill you, and they cannot ask you to sign that right away.</li>
    <li><strong>Good Faith Estimates:</strong> Uninsured patients are entitled to written cost estimates before any scheduled service costing $400 or more.</li>
    <li><strong>Air ambulance:</strong> No balance billing for out-of-network air ambulance services.</li>
</ul>

<p>Report NSA violations to <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS</a> at 1-800-985-3059 or file with the <a href="https://iid.iowa.gov/consumers" target="_blank" rel="noopener">Iowa Insurance Division</a>.</p>

<div class="guide-cta-inline">
    <p><strong>Got a surprise bill in Iowa?</strong> <a href="/scan">Scan your bill free &mdash; takes under 2 minutes.</a></p>
</div>

<h2 id="statute-of-limitations">4. Statute of limitations on medical debt in Iowa (5 or 10 years)</h2>

<p><a href="https://www.legis.iowa.gov/docs/code/614.1.pdf" target="_blank" rel="noopener">Iowa Code &sect;&nbsp;614.1</a> sets <strong>10 years</strong> for written contracts and <strong>5 years</strong> for contracts that are not in writing. If you signed a financial responsibility form, a collector may argue that the 10-year limit applies.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Iowa SOL</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Written contract (signed financial agreement)</td><td>10 years</td><td>Iowa Code § 614.1(5)</td></tr>
        <tr><td>Contract not in writing</td><td>5 years</td><td>Iowa Code § 614.1(4)</td></tr>
        <tr><td>Court judgment</td><td>20 years</td><td>Iowa Code § 614.1(6), for courts of record. Always respond to a lawsuit.</td></tr>
    </tbody>
</table>

<p><strong>Warning:</strong> Iowa&rsquo;s time limit on court judgments is 20 years. A creditor that wins in court can pursue you for a long time. This makes resolving medical debt through charity care or negotiation &mdash; rather than ignoring it until it reaches litigation &mdash; especially important in Iowa.</p>

<p>Use our <a href="/statute-of-limitations">SOL lookup tool</a> to check the status of any specific debt before paying.</p>

<h2 id="iowa-consumer-credit">5. Iowa Consumer Credit Code protections</h2>

<p>The Iowa Consumer Credit Code (Iowa Code &sect;&nbsp;537) limits how debts can be collected:</p>

<ul>
    <li><strong>Collection practice limits.</strong> <a href="https://www.legis.iowa.gov/docs/code/537.7103.pdf" target="_blank" rel="noopener">Section 537.7103</a> bars illegal threats, harassment, false statements about the debt and calls at unusual hours.</li>
    <li><strong>Remedy for violations.</strong> Under <a href="https://www.legis.iowa.gov/docs/code/537.5201.pdf" target="_blank" rel="noopener">section 537.5201</a>, you can sue for your actual losses plus a penalty of $100 to $1,000, and the court can add attorney fees. File complaints with the <a href="https://www.iowaattorneygeneral.gov/for-consumers" target="_blank" rel="noopener">Iowa Attorney General&rsquo;s Consumer Protection Division</a>.</li>
</ul>

<h2 id="debt-collection">6. Debt collection and wage garnishment in Iowa</h2>

<p>The weekly limit is the federal one: <strong>25% of disposable earnings</strong>, or the amount above 30 times the federal minimum wage, whichever is less. Iowa adds a <strong>yearly cap per creditor</strong> based on your expected earnings (<a href="https://www.legis.iowa.gov/docs/code/642.21.pdf" target="_blank" rel="noopener">Iowa Code &sect;&nbsp;642.21</a>):</p>

<table>
    <thead>
        <tr><th>Expected yearly earnings</th><th>Most one creditor can take in a year</th></tr>
    </thead>
    <tbody>
        <tr><td>Under $12,000</td><td>$250</td></tr>
        <tr><td>$12,000 to $15,999</td><td>$400</td></tr>
        <tr><td>$16,000 to $23,999</td><td>$800</td></tr>
        <tr><td>$24,000 to $34,999</td><td>$1,500</td></tr>
        <tr><td>$35,000 to $49,999</td><td>$2,000</td></tr>
        <tr><td>$50,000 or more</td><td>10% of expected earnings</td></tr>
    </tbody>
</table>

<ul>
    <li><strong>Judgment required first.</strong> No garnishment without a court judgment. Always respond to collections lawsuits in Iowa.</li>
    <li><strong>Iowa exemptions:</strong> <a href="https://www.legis.iowa.gov/docs/code/627.6.pdf" target="_blank" rel="noopener">Iowa Code &sect;&nbsp;627.6</a> protects Social Security, unemployment benefits and many pension payments. <a href="https://www.legis.iowa.gov/docs/code/627.13.pdf" target="_blank" rel="noopener">Section 627.13</a> protects workers&rsquo; compensation.</li>
    <li><strong>Homestead exemption.</strong> Your home is generally <a href="https://www.legis.iowa.gov/docs/code/561.16.pdf" target="_blank" rel="noopener">safe from a forced sale</a> to pay a medical debt. There is no dollar limit, but there is a <a href="https://www.legis.iowa.gov/docs/code/561.2.pdf" target="_blank" rel="noopener">size limit</a>: half an acre in a city, or 40 acres elsewhere. There are <a href="https://www.legis.iowa.gov/docs/code/561.21.pdf" target="_blank" rel="noopener">exceptions</a>, such as debts from before you bought the home.</li>
    <li><strong>20-year judgment period.</strong> As noted above, a court judgment can follow you for up to 20 years, so never ignore a collections lawsuit.</li>
</ul>

<h2 id="how-to-dispute">7. How to dispute an Iowa hospital bill</h2>

<h3>Step 1: Request an itemized bill</h3>
<p>Request a fully itemized statement listing every CPT code, revenue code, service description, date, quantity, and unit price. Put the request in writing by certified mail.</p>

<h3>Step 2: Check Iowa Medicaid (IHAWP) eligibility</h3>
<p>If your income is under 138% FPL, apply for Medicaid at <a href="https://hhs.iowa.gov/medicaid/plans-programs/hawki" target="_blank" rel="noopener">hhs.iowa.gov/medicaid/plans-programs/hawki</a> immediately. Coverage starts the first day of the month you apply, so do not wait.</p>

<h3>Step 3: Apply for charity care</h3>
<p>Gather income documentation and apply for the hospital&rsquo;s financial assistance program. Submit by certified mail, keep copies. You have 240 days from the first bill. A tax-exempt hospital must make reasonable efforts to check if you qualify before it sues.</p>

<h3>Step 4: Identify and dispute billing errors</h3>
<p>Use our <a href="/calculator">Medicare rate calculator</a> to benchmark charges. Common Iowa hospital billing errors include upcoded E&amp;M visits, duplicate lab charges, and unbundled procedures.</p>

<h3>Step 5: File complaints if needed</h3>
<ul>
    <li><strong>Hospital licensing:</strong> <a href="https://dial.iowa.gov/" target="_blank" rel="noopener">Iowa Department of Inspections, Appeals, and Licensing</a></li>
    <li><strong>Consumer credit code violations:</strong> <a href="https://www.iowaattorneygeneral.gov/for-consumers" target="_blank" rel="noopener">Iowa Attorney General Consumer Protection</a></li>
    <li><strong>Insurance and surprise billing:</strong> <a href="https://iid.iowa.gov/consumers" target="_blank" rel="noopener">Iowa Insurance Division</a></li>
    <li><strong>No Surprises Act:</strong> <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS Help Desk</a> (1-800-985-3059)</li>
</ul>

<div class="key-takeaway">
    <strong>Iowa&rsquo;s homestead law generally protects your home from a forced sale over medical debt.</strong> It has size limits and some exceptions. Act early, because a court judgment can follow you for up to 20 years.
</div>

<h2 id="bill-example">8. Annotated Iowa hospital bill</h2>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Hawkeye Regional Medical Center &mdash; Emergency Department &mdash; Date of Service: 02/28/2026</div>
    <div class="line-item error">
        <span>99284 &mdash; ED Visit Level 4, billed with separate E&amp;M code 99213 same day &nbsp; &#10060; <em>Billing a separate E&amp;M code on the same day as an ED visit for the same condition is typically not permitted under CMS guidelines. Only one E&amp;M should be billed per provider per date. Request the chart notes to verify both visits were separate and independent.</em></span>
        <span>$1,450.00 + $280.00</span>
    </div>
    <div class="line-item flagged">
        <span>73030 &mdash; Shoulder X-ray, minimum 2 views &nbsp; &#9888; <em>Medicare pays approximately $38 for this code. At $420 billed, this is 11.1&times; Medicare. Use this benchmark in your charity care application or negotiation.</em></span>
        <span>$420.00</span>
    </div>
    <div class="line-item">
        <span>85025 &mdash; Complete Blood Count with differential</span>
        <span>$205.00</span>
    </div>
    <div class="line-item">
        <span>80048 &mdash; Basic Metabolic Panel</span>
        <span>$180.00</span>
    </div>
    <div class="line-item">
        <span>93010 &mdash; Electrocardiogram with interpretation</span>
        <span>$245.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$2,780.00</span>
    </div>
</div>

<h2 id="case-study">9. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study: $14,800 hospital bill eliminated via Iowa Medicaid &mdash; Des Moines</h3>
    <p><strong>Situation:</strong> An uninsured Des Moines warehouse worker was hospitalized for pneumonia for 3 days at UnityPoint Health &ndash; Iowa Methodist Medical Center. Total bill: $14,800.</p>
    <p><strong>Patient profile:</strong> Single adult, annual income $19,800 &mdash; approximately 127% FPL. Under Iowa&rsquo;s 138% Medicaid limit.</p>
    <p><strong>Action:</strong> BillKarma identified IHAWP Medicaid eligibility and helped the patient apply at hhs.iowa.gov in the same month as the hospital stay.</p>
    <p><strong>Result:</strong> Iowa Medicaid approved coverage from the first day of that month, which included the hospital stay. The hospital wrote off the patient&rsquo;s balance.</p>
    <p><strong>Savings: $14,800.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: Duplicate E&amp;M charges removed &mdash; Cedar Rapids</h3>
    <p><strong>Situation:</strong> A Cedar Rapids patient received an ER bill that included both a Level 4 ED visit (99284, $1,450) and a separate established patient office visit (99213, $280) billed on the same date of service by the same physician group.</p>
    <p><strong>Action:</strong> The patient disputed the duplicate E&amp;M charge by citing CMS National Correct Coding Initiative (NCCI) guidelines, which prohibit billing a separate E&amp;M code with an ED visit for the same condition on the same day. A dispute letter was sent to the billing department with the relevant CMS NCCI reference.</p>
    <p><strong>Result:</strong> The hospital removed the duplicate $280 office visit charge within 14 days.</p>
    <p><strong>Savings: $280.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: $6,200 self-pay surgery bill reduced 65% via Iowa charity care &mdash; Iowa City</h3>
    <p><strong>Situation:</strong> An uninsured Iowa City resident earning $48,000/year (single, 307% FPL) received a $6,200 outpatient surgery bill from the University of Iowa Hospitals.</p>
    <p><strong>Action:</strong> Applied under the hospital&rsquo;s financial assistance policy. The hospital&rsquo;s policy provided a 35% discount for patients between 300% and 350% FPL.</p>
    <p><strong>Result:</strong> Hospital approved $2,170 discount, reducing the balance to $4,030, with a 12-month, 0% interest payment plan.</p>
    <p><strong>Savings: $2,170.</strong></p>
</div>

<div class="key-takeaway">
    <strong>Iowa&rsquo;s Iowa Consumer Credit Code gives you extra protection against abusive collectors.</strong> If a debt collector uses threats, false statements, or deceptive practices, you may be able to sue under the Iowa code and the federal FDCPA. Document all collector communications and report violations to the <a href="https://www.iowaattorneygeneral.gov/for-consumers" target="_blank" rel="noopener">Iowa Attorney General</a>.
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Are Iowa hospitals required to offer charity care?</h3>
        <p>Tax-exempt hospitals must have a written financial assistance policy under federal law (Section 501(r)). You have 240 days from the first bill to apply. For-profit hospitals are not covered, and we did not find an Iowa law that requires charity care. Income limits vary by hospital. Ask the billing department for the financial assistance application form before making any payment.</p>
    </div>
    <div class="faq-item">
        <h3>Does Iowa have Medicaid expansion?</h3>
        <p>Yes. Iowa expanded Medicaid through the Iowa Health and Wellness Plan (IHAWP), covering adults earning up to 138% FPL (approximately $20,783 for a single person in 2026). Apply at <a href="https://hhs.iowa.gov/medicaid/plans-programs/hawki" target="_blank" rel="noopener">hhs.iowa.gov/medicaid/plans-programs/hawki</a> or call 1-800-338-8366. Coverage starts the first day of the month you apply. Only pregnant women, babies under 1 and nursing home residents can get earlier months covered.</p>
    </div>
    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in Iowa?</h3>
        <p>It is 10 years for written contracts and 5 years for contracts not in writing, under Iowa Code &sect;&nbsp;614.1. Court judgments last up to 20 years. Resolving medical debt through charity care or negotiation is far preferable to letting it reach litigation.</p>
    </div>
    <div class="faq-item">
        <h3>What is the Iowa Consumer Credit Code?</h3>
        <p>The Iowa Consumer Credit Code (Iowa Code &sect;&nbsp;537) prohibits abusive, deceptive, or unfair debt collection practices in Iowa. It works alongside the federal FDCPA to protect patients. You can sue for your losses, a penalty of $100 to $1,000, and attorney fees. File complaints with the <a href="https://www.iowaattorneygeneral.gov/for-consumers" target="_blank" rel="noopener">Iowa Attorney General&rsquo;s Consumer Protection Division</a>.</p>
    </div>
    <div class="faq-item">
        <h3>Does Iowa protect patients from surprise medical bills?</h3>
        <p>Mostly through the federal No Surprises Act. You pay only in-network cost-sharing for emergency care and for most out-of-network care at in-network facilities. Iowa Code &sect;&nbsp;514C.16 also makes state-regulated plans cover emergency care out of network. Report violations to CMS at 1-800-985-3059 or the <a href="https://iid.iowa.gov/consumers" target="_blank" rel="noopener">Iowa Insurance Division</a>.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Limits on hospital collection actions</a></li>
    <li><a href="https://www.legis.iowa.gov/docs/iac/rule/441.74.5.pdf" target="_blank" rel="noopener">Iowa Administrative Code 441-74.5: When Medicaid coverage starts</a></li>
    <li><a href="https://www.legis.iowa.gov/docs/code/642.21.pdf" target="_blank" rel="noopener">Iowa Code § 642.21: Yearly garnishment caps</a></li>
    <li><a href="https://www.legis.iowa.gov/docs/code/537.7103.pdf" target="_blank" rel="noopener">Iowa Code § 537.7103: Prohibited debt collection practices</a></li>
    <li><a href="https://www.legis.iowa.gov/docs/code/561.16.pdf" target="_blank" rel="noopener">Iowa Code § 561.16: Homestead exemption</a></li>
    <li><a href="https://www.legis.iowa.gov/docs/code/514C.16.pdf" target="_blank" rel="noopener">Iowa Code § 514C.16: Emergency services coverage</a></li>
    <li><a href="https://hhs.iowa.gov/medicaid/plans-programs/iowa-health-wellness-plan" target="_blank" rel="noopener">Iowa HHS: Iowa Health &amp; Wellness Plan</a></li>
    <li><a href="https://www.legis.iowa.gov/docs/code/614.1.pdf" target="_blank" rel="noopener">Iowa Code § 614.1: Statute of Limitations</a></li>
    <li><a href="https://www.iowaattorneygeneral.gov/for-consumers" target="_blank" rel="noopener">Iowa Attorney General: Consumer Protection Division</a></li>
    <li><a href="https://iid.iowa.gov/consumers" target="_blank" rel="noopener">Iowa Insurance Division: Consumer Resources</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
</ul>
""",
})
