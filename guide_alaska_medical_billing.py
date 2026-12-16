"""Guide: Alaska Medical Billing Laws & Patient Rights."""

from guides import register, _embed

register("alaska-medical-billing", {
    "title": "Alaska Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Alaska medical bill rights: written estimates, surprise bill protections, a 3-year limit on debt lawsuits, wage garnishment rules and hospital charity care.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "How long does a hospital have to sue me for a medical debt in Alaska?",
            "a": "Three years under AS §09.10.053, which covers both written and unwritten contracts. After 3 years from the date the debt became due, a hospital generally cannot win a lawsuit to collect. However, the clock can restart if you make a payment or sign a written acknowledgment of the debt, so consult an attorney before making any partial payments on old bills.",
        },
        {
            "q": "Does Alaska have surprise billing protections?",
            "a": "Yes, mostly from federal law. The No Surprises Act (effective January 2022) bars balance bills for emergency care and for most out-of-network care at in-network facilities. Ancillary providers, like anesthesiologists, cannot ask you to waive it. An Alaska insurance rule (3 AAC 26.110) adds that state-regulated health plans must pay at the in-network level for emergencies and when no in-network provider is reasonably available. File federal NSA complaints through CMS at cms.gov/nosurprises.",
        },
        {
            "q": "Does Alaska have Medicaid expansion?",
            "a": "Yes. Alaska expanded Medicaid in September 2015 under the ACA, covering adults up to 138% of the federal poverty level. In 2026, that is $20,783 for a single person. Alaska Medicaid is administered by the Division of Health Care Services. Apply through the Division of Public Assistance at health.alaska.gov or call 1-800-478-7778.",
        },
        {
            "q": "Why are Alaska hospital bills so much higher than other states?",
            "a": "Alaska consistently has the highest healthcare costs in the United States. Factors include extreme geographic isolation, high cost of living, limited hospital competition, and the expense of attracting and retaining healthcare workers in remote communities.",
        },
        {
            "q": "Can Alaska hospitals garnish my wages for a medical debt?",
            "a": "Yes. But a hospital must first sue you and win a court judgment. Alaska then protects the larger of $473 a week or 75% of your weekly disposable earnings. If your pay is the only support for your household, you can file a form with the court to protect up to $743 a week. Consult Alaska Legal Services at alsc-law.org for free legal help.",
        },
    ],
    "body": f"""
<p class="lead">Alaska&rsquo;s geographic isolation, limited competition, and extreme operating costs drive bills that can devastate even middle-income families. Alaska patients have federal surprise billing protections, a state right to a price estimate, Medicaid coverage up to 138% FPL, and the right to negotiate. Here&rsquo;s everything you need to know.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#costs">Why Alaska healthcare costs are the highest in the US</a></li>
        <li><a href="#surprise-billing">Surprise billing and price estimates in Alaska</a></li>
        <li><a href="#charity-care">Charity care and financial assistance in Alaska</a></li>
        <li><a href="#real-bill">Annotated Alaska hospital bill</a></li>
        <li><a href="#medicaid">Alaska Medicaid and coverage options</a></li>
        <li><a href="#complaints">How to file a complaint in Alaska</a></li>
        <li><a href="#sol">Statute of limitations and debt collection</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="costs">1. Why Alaska healthcare costs are the highest in the US</h2>

<p>Alaska&rsquo;s extreme geography creates a healthcare market unlike any other state. More than half of Alaska&rsquo;s communities are not connected to the road system, requiring medevac flights that cost $30,000&ndash;$80,000 per transport. Hospitals in cities like Anchorage, Fairbanks, and Juneau face no meaningful regional competition for most specialty services.</p>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<div class="key-takeaway">
    <strong>Received an Alaska hospital bill?</strong> <a href="/scan">Upload it to BillKarma</a> &mdash; we compare every charge against Medicare rates and flag overpriced line items specific to Alaska&rsquo;s market.
</div>

<h2 id="surprise-billing">2. Surprise billing and price estimates in Alaska</h2>

<p>We did not find an Alaska statute that bans balance billing by doctors or hospitals. The ban comes from the federal No Surprises Act (NSA), effective January 1, 2022. The <a href="https://www.commerce.alaska.gov/web/portals/11/pub/INS__NoSurprsiseActProtections_2022.pdf" target="_blank" rel="noopener">Alaska Division of Insurance explains it here</a>:</p>

<ul>
    <li><strong>Emergency care</strong>: Out-of-network providers cannot balance bill you for emergency services, regardless of the facility&rsquo;s network status.</li>
    <li><strong>Non-emergency care at in-network facilities</strong>: Ancillary providers (e.g., anesthesiologists, radiologists) cannot balance bill you or ask you to waive this. Some other out-of-network providers can, but only with advance written notice and your consent.</li>
    <li><strong>Good Faith Estimates</strong>: Uninsured or self-pay patients must receive a written cost estimate before scheduled services. If the final bill exceeds the estimate by more than $400, you can dispute it.</li>
    <li><strong>Air ambulance services</strong>: The NSA includes partial protections for air ambulances &mdash; important in Alaska where medevac costs are extremely high. Ground ambulances are not covered.</li>
</ul>

<p>Alaska has two rules of its own that help:</p>
<ul>
    <li><strong>In-network benefits when you had no choice.</strong> Under <a href="https://www.law.cornell.edu/regulations/alaska/3-AAC-26.110" target="_blank" rel="noopener">3 AAC 26.110</a>, a state-regulated health plan with a network must pay at the in-network level for emergencies, when no in-network provider is reasonably accessible, and when an out-of-network provider treats you during a covered stay at an in-network facility and you had no choice.</li>
    <li><strong>Price estimates on request.</strong> Under <a href="https://www.akleg.gov/basis/statutes.asp?media=print&secStart=18.23.400&secEnd=18.23.400" target="_blank" rel="noopener">AS 18.23.400</a>, a provider, facility or insurer must give you a good faith estimate within 10 business days of your request, and before non-emergency care. Emergency departments are exempt.</li>
</ul>

<p>Take insurer problems to the Alaska Division of Insurance. File NSA complaints through the federal CMS portal at cms.gov/nosurprises or call 1-800-985-3059.</p>

<h2 id="charity-care">3. Charity care and financial assistance in Alaska</h2>

<p>We did not confirm any Alaska law that sets charity care income limits. The duty comes from federal tax law: every tax-exempt hospital must have <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">a written financial assistance policy</a> and tell patients about it. You have <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days from the first bill after discharge</a> to apply. The largest system, Providence Health &amp; Services Alaska, provides free care to patients under 200% FPL and discounted care on a sliding scale.</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single Person (2026)</th><th>Family of Four (2026)</th><th>Typical Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 100% FPL</td><td>Under $15,060</td><td>Under $31,200</td><td>100% (free care) at most nonprofits</td></tr>
        <tr><td>100&ndash;200% FPL</td><td>$15,060&ndash;$30,120</td><td>$31,200&ndash;$62,400</td><td>100% at Providence; varies elsewhere</td></tr>
        <tr><td>200&ndash;300% FPL</td><td>$30,120&ndash;$45,180</td><td>$62,400&ndash;$93,600</td><td>25&ndash;60% discount (varies by hospital)</td></tr>
        <tr><td>300&ndash;400% FPL</td><td>$45,180&ndash;$60,240</td><td>$93,600&ndash;$124,800</td><td>10&ndash;25% discount (varies by hospital)</td></tr>
        <tr><td>Over 400% FPL</td><td>Over $60,240</td><td>Over $124,800</td><td>Negotiate directly; payment plans available</td></tr>
    </tbody>
</table>

<p><strong>Note:</strong> Alaska FPL thresholds are slightly higher than the contiguous 48 states due to the Alaska Cost of Living Adjustment in federal poverty guidelines.</p>

<p><strong>How to apply:</strong> Contact the hospital&rsquo;s financial counseling department before paying anything. Ask for the &ldquo;Financial Assistance Application&rdquo; and provide proof of income (recent pay stubs, most recent tax return) and proof of Alaska residency. Most Alaska hospitals process applications within 10&ndash;21 business days.</p>

<h2 id="real-bill">4. Annotated Alaska hospital bill</h2>

<p>Here&rsquo;s a sample bill from an Anchorage hospital for a patient admitted for chest pain evaluation. This patient was insured but received bills from multiple providers.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Alaska Regional Hospital &mdash; Anchorage &mdash; Date of Service: 02/14/2026</div>
    <div class="line-item">
        <span>99285 &mdash; Emergency Department Level 5 visit (facility)</span>
        <span>$6,420</span>
    </div>
    <div class="line-item">
        <span>93306 &mdash; Echocardiogram with Doppler</span>
        <span>$5,890</span>
    </div>
    <div class="line-item flagged">
        <span>71046 &mdash; Chest X-ray 2 views &nbsp; &#9888; <em>Charged $980; Medicare allowable $42 &mdash; markup 23×</em></span>
        <span>$980</span>
    </div>
    <div class="line-item flagged">
        <span>80053 &mdash; Comprehensive metabolic panel &nbsp; &#9888; <em>Charged $1,240; Medicare allowable $14 &mdash; markup 89×</em></span>
        <span>$1,240</span>
    </div>
    <div class="line-item error">
        <span>99285 &mdash; Emergency Department Level 5 (duplicate charge) &nbsp; &#10060; <em>Billed twice &mdash; same date, same facility code</em></span>
        <span>$6,420</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$20,950</span>
    </div>
</div>

<p>This bill has a duplicate ER charge and two severely inflated lab/imaging charges. Disputing the duplicate and negotiating the lab fees to 5&times; Medicare could reduce the bill by $8,000&ndash;$10,000.</p>

{_embed(mode="markup", title="Is your Alaska hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="medicaid">5. Alaska Medicaid and coverage options</h2>

<p>Alaska <a href="https://health.alaska.gov/media/1hsa0qo1/mesa-final-report-a.pdf" target="_blank" rel="noopener">expanded Medicaid in September 2015</a>, covering adults up to 138% FPL. In 2026, that is approximately $20,783 for a single person or $35,633 for a family of three (Alaska guidelines). Apply through the Division of Public Assistance at health.alaska.gov.</p>

<p>Alaska also has the <strong>Denali KidCare</strong> program (CHIP) covering children and pregnant women at higher income levels. For individuals above Medicaid limits, the federal marketplace at healthcare.gov offers subsidized plans; Alaska historically has high premiums but also high federal subsidies.</p>

<div class="key-takeaway">
    <strong>Uninsured in Alaska?</strong> If your income is under 138% FPL ($20,783 for a single person in 2026), you likely qualify for Alaska Medicaid, which can eliminate past medical debt for ongoing care. Apply at <a href="https://health.alaska.gov/en/division-of-public-assistance/" target="_blank" rel="noopener">health.alaska.gov/en/division-of-public-assistance</a>.
</div>

<h2 id="complaints">6. How to file a complaint in Alaska</h2>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing (federal NSA)</td><td>CMS / HHS</td><td>cms.gov/nosurprises &mdash; 1-800-985-3059</td></tr>
        <tr><td>Insurance claim denial</td><td>Alaska Division of Insurance</td><td>commerce.alaska.gov/insurance &mdash; 1-907-465-2515</td></tr>
        <tr><td>Hospital billing fraud</td><td>HHS Office of Inspector General</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
        <tr><td>Medicaid billing errors</td><td>Alaska Department of Health</td><td>health.alaska.gov</td></tr>
        <tr><td>Debt collection harassment</td><td>Alaska Attorney General / CFPB</td><td>law.alaska.gov &mdash; consumerfinance.gov/complaint</td></tr>
    </tbody>
</table>

<p>When filing any complaint, include your itemized bill, EOB from your insurer (if applicable), and a written timeline of events. Alaska DOI complaints are typically acknowledged within 5&ndash;10 business days.</p>

<h2 id="sol">7. Statute of limitations and debt collection</h2>

<p>Under <strong><a href="https://www.akleg.gov/basis/statutes.asp?media=print&secStart=09.10.053&secEnd=09.10.053" target="_blank" rel="noopener">AS §09.10.053</a></strong>, the time limit to sue on a contract, written or not, is <strong>3 years</strong> from the date the debt became due. After this period, a creditor cannot successfully sue to collect the debt, though it may still appear on your credit report for up to 7 years.</p>

<p><strong>Important cautions:</strong></p>
<ul>
    <li>Making even a small payment restarts the 3-year clock (<a href="https://www.akleg.gov/basis/statutes.asp?media=print&secStart=09.10.210&secEnd=09.10.210" target="_blank" rel="noopener">AS §09.10.210</a>).</li>
    <li>A signed, written acknowledgment that you owe the debt can also restart it (<a href="https://www.akleg.gov/basis/statutes.asp?media=print&secStart=09.10.200&secEnd=09.10.200" target="_blank" rel="noopener">AS §09.10.200</a>).</li>
    <li>Wages: Alaska protects the larger of <strong>$473 a week</strong> or 75% of your weekly disposable earnings. If your pay alone supports your household, you can ask to protect up to $743 a week. See the <a href="https://public.courts.alaska.gov/web/forms/docs/civ-511.pdf" target="_blank" rel="noopener">court&rsquo;s exemption form</a> and <a href="https://www.law.cornell.edu/regulations/alaska/8-AAC-95.030" target="_blank" rel="noopener">8 AAC 95.030</a>. The state adjusts these amounts, so check for a newer form.</li>
    <li>Home: up to $72,900 of your home&rsquo;s value is protected under the same rule.</li>
    <li>Before paying or acknowledging an old debt, consult Alaska Legal Services Corporation at alsc-law.org (free for income-qualifying Alaskans).</li>
</ul>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Anchorage patient disputes $6,420 duplicate ER charge</h3>
    <p>An Anchorage resident was billed twice for the same Level 5 ER visit after a chest pain evaluation at Alaska Regional Hospital. Both line items appeared on the same itemized bill with identical dates and CPT codes. The patient contacted the hospital billing department, pointed out the duplicate charge in writing, and requested correction.</p>
    <p>The hospital confirmed the billing error within 5 business days and issued a corrected statement. <strong>Total savings: $6,420.</strong></p>
</div>

<div class="case-study">
    <h3>Fairbanks family qualifies for Providence charity care</h3>
    <p>An uninsured Fairbanks family of four earning $58,000/year (approximately 186% FPL) received a $34,000 bill after a parent was hospitalized for three days with pneumonia at Fairbanks Memorial Hospital, a Providence affiliate. The family applied for financial assistance with two months of pay stubs and their most recent tax return.</p>
    <p>Providence&rsquo;s policy covers 100% of charges for patients under 200% FPL. The application was approved in 14 days. <strong>Total bill eliminated: $34,000.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long does a hospital have to sue me for a medical debt in Alaska?</h3>
        <p>Three years under AS §09.10.053, for written and unwritten contracts. After 3 years from when the debt became due, a hospital generally cannot win a collection lawsuit. Making any payment or signing a written acknowledgment can restart the clock, so consult Alaska Legal Services before acting on old debts.</p>
    </div>
    <div class="faq-item">
        <h3>Does Alaska have surprise billing protections?</h3>
        <p>Yes, mostly from the federal No Surprises Act. It bars balance bills for emergency care and most out-of-network care at in-network facilities. A state rule, 3 AAC 26.110, also makes state-regulated plans pay at the in-network level in emergencies. File complaints at cms.gov/nosurprises.</p>
    </div>
    <div class="faq-item">
        <h3>Does Alaska have Medicaid expansion?</h3>
        <p>Yes. Alaska expanded Medicaid in 2015, covering adults up to 138% FPL &mdash; approximately $20,783 for a single person in 2026. Apply through the Division of Public Assistance at health.alaska.gov or call 1-800-478-7778.</p>
    </div>
    <div class="faq-item">
        <h3>Why are Alaska hospital bills so much higher than other states?</h3>
        <p>Geographic isolation, lack of regional competition, high operating costs, and expensive medevac transport all contribute to Alaska&rsquo;s extreme healthcare prices.</p>
    </div>
    <div class="faq-item">
        <h3>Can Alaska hospitals garnish my wages for a medical debt?</h3>
        <p>Yes, but only after obtaining a court judgment. Alaska protects the larger of $473 a week or 75% of your weekly disposable earnings, and up to $743 a week if your pay alone supports your household. Contact Alaska Legal Services at alsc-law.org for free legal assistance if facing wage garnishment.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.akleg.gov/basis/statutes.asp?media=print&secStart=09.10.053&secEnd=09.10.053" target="_blank" rel="noopener">Alaska Statutes AS §09.10.053: Three-year limit on contract claims</a></li>
    <li><a href="https://www.akleg.gov/basis/statutes.asp?media=print&secStart=18.23.400&secEnd=18.23.400" target="_blank" rel="noopener">Alaska Statutes AS §18.23.400: Price posting and good faith estimates</a></li>
    <li><a href="https://www.law.cornell.edu/regulations/alaska/3-AAC-26.110" target="_blank" rel="noopener">3 AAC 26.110: In-network benefits for out-of-network care</a></li>
    <li><a href="https://public.courts.alaska.gov/web/forms/docs/civ-511.pdf" target="_blank" rel="noopener">Alaska Court System: Exemption information form CIV-511</a></li>
    <li><a href="https://www.law.cornell.edu/regulations/alaska/8-AAC-95.030" target="_blank" rel="noopener">8 AAC 95.030: Adjusted exemption amounts</a></li>
    <li><a href="https://www.commerce.alaska.gov/web/portals/11/pub/INS__NoSurprsiseActProtections_2022.pdf" target="_blank" rel="noopener">Alaska Division of Insurance: No Surprises Act protections</a></li>
    <li><a href="https://health.alaska.gov/media/1hsa0qo1/mesa-final-report-a.pdf" target="_blank" rel="noopener">Alaska Department of Health: Medicaid report (expansion date)</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Federal Surprise Billing Protections</a></li>
    <li><a href="https://commerce.alaska.gov/web/ins/" target="_blank" rel="noopener">Alaska Division of Insurance: Consumer Assistance</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
    <li><a href="https://www.cms.gov/priorities/key-initiatives/hospital-price-transparency" target="_blank" rel="noopener">CMS: Hospital Price Transparency</a></li>
</ul>
""",
})
