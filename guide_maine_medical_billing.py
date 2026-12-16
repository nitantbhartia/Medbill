"""Guide: Maine Medical Billing Laws & Patient Rights."""

from guides import register, _embed

register("maine-medical-billing", {
    "title": "Maine Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Maine hospitals must give free care up to 200% FPL, and state law bans wage garnishment for medical debt. Learn surprise bill rules and the 6-year limit.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "How long does a hospital have to sue me for a medical debt in Maine?",
            "a": "Maine's statute of limitations for written contracts (including hospital bills) is 6 years under 14 MRS §752. Don't assume an old bill is too old to collect without checking when the debt arose. Get legal advice before you pay or sign anything on an old debt, because that could affect the time limit.",
        },
        {
            "q": "Does Maine have surprise billing protections?",
            "a": "Yes. Under 22 MRS §1718-D, an out-of-network provider cannot bill you more than your in-network cost-sharing for a surprise bill or emergency care. Under 24-A MRS §4303-C, your health plan must also charge you only the in-network amount. These laws work alongside the federal No Surprises Act. File complaints with the Maine Bureau of Insurance at maine.gov/pfr/insurance or call 1-800-300-5000.",
        },
        {
            "q": "Does Maine have Medicaid expansion?",
            "a": "Yes. Maine expanded Medicaid through a voter-approved ballot initiative in 2017, with expansion taking full effect in 2019. Maine's Medicaid program is called MaineCare and covers adults up to 138% of the federal poverty level. In 2026, that is approximately $20,783 for a single person. Apply through Maine DHHS at maine.gov/dhhs/ofi or call 1-855-797-4357.",
        },
        {
            "q": "What are Maine's charity care requirements for hospitals?",
            "a": "State law (22 MRS §1716-A) says Maine hospitals must give free medically necessary care to Maine residents with family income at or below 200% of the federal poverty level. The hospital must decide within 45 days of a complete application. If your income is at or below 400% FPL, a payment plan cannot take more than 4% of your monthly income. Apply before making any payments.",
        },
        {
            "q": "What is Maine's wage garnishment limit for medical debt?",
            "a": "Maine now bans wage garnishment for medical debt. A 2026 law (PL 2025, c. 649) added this to 9-A MRS §5-116-A. It also bars creditors from putting a lien on your main home or forcing its sale to collect medical debt. If you get a garnishment notice for a medical bill, call Pine Tree Legal Assistance right away.",
        },
    ],
    "body": f"""
<p class="lead">Maine has strong patient protections. Hospitals must give free care to residents at or below 200% of the federal poverty level. State law limits surprise bills. A 2026 law bans wage garnishment for medical debt. Here&rsquo;s everything Maine patients need to know.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">Maine surprise billing protections</a></li>
        <li><a href="#charity-care">Charity care: who qualifies and how to apply</a></li>
        <li><a href="#real-bill">Annotated Maine hospital bill</a></li>
        <li><a href="#major-hospitals">Maine hospital prices and financial help</a></li>
        <li><a href="#medicaid">MaineCare Medicaid expansion</a></li>
        <li><a href="#complaints">How to file a complaint in Maine</a></li>
        <li><a href="#sol">Statute of limitations and debt collection</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. Maine surprise billing protections</h2>

<p>Two Maine laws protect patients from surprise medical bills. <a href="https://legislature.maine.gov/statutes/22/title22sec1718-D-1.html" target="_blank" rel="noopener">22 MRS &sect;1718-D</a> limits what providers can bill you. <a href="https://legislature.maine.gov/statutes/24-A/title24-Asec4303-C.html" target="_blank" rel="noopener">24-A MRS &sect;4303-C</a> limits what your health plan can charge you. They work alongside the federal No Surprises Act (effective January 2022):</p>

<ul>
    <li><strong>Emergency services</strong>: Out-of-network providers cannot balance bill patients for emergency care beyond in-network cost-sharing amounts, regardless of facility network status.</li>
    <li><strong>Non-emergency care at in-network facilities</strong>: Out-of-network providers (anesthesiologists, radiologists, assistant surgeons, hospitalists) cannot bill you more than your in-network cost-sharing. Maine makes an exception if you knowingly chose an out-of-network provider when an in-network one was available. A notice that the provider is out of network is not enough by itself to show that.</li>
    <li><strong>Good Faith Estimates</strong>: Uninsured or self-pay patients must receive written cost estimates before any scheduled service. If the final bill exceeds the estimate by more than $400, you can dispute it through the federal Patient-Provider Dispute Resolution process.</li>
    <li><strong>Refunds</strong>: If you paid more than you owed, the provider must refund you within 30 days.</li>
</ul>

<p>File state-level complaints with the Maine Bureau of Insurance at maine.gov/pfr/insurance or call 1-800-300-5000. For federal NSA complaints, use cms.gov/nosurprises.</p>

<div class="key-takeaway">
    <strong>Got a surprise bill from a Maine hospital?</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we automatically flag balance billing violations, duplicate charges, and line items priced well above Medicare rates.
</div>

<h2 id="charity-care">2. Charity care: who qualifies and how to apply</h2>

<p><a href="https://legislature.maine.gov/statutes/22/title22sec1716-A.html" target="_blank" rel="noopener">22 MRS &sect;1716-A</a> requires Maine hospitals to give <strong>free medically necessary care</strong> to Maine residents with family income at or below <strong>200% FPL</strong>. The hospital must tell you about free care and must decide within <strong>45 days</strong> of a complete application. If your income is at or below 400% FPL, a payment plan cannot take more than <strong>4% of your monthly income</strong>. If you are denied, you can ask for a fair hearing. Maine&rsquo;s major health systems &mdash; MaineHealth, Northern Light Health, and Covenant Health &mdash; all offer meaningful charity care and payment assistance programs.</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single Person (2026)</th><th>Family of Four (2026)</th><th>Typical Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 100% FPL</td><td>Under $15,060</td><td>Under $31,200</td><td>100% (free care required by state law)</td></tr>
        <tr><td>100&ndash;200% FPL</td><td>$15,060&ndash;$30,120</td><td>$31,200&ndash;$62,400</td><td>100% (free care required by state law)</td></tr>
        <tr><td>200&ndash;300% FPL</td><td>$30,120&ndash;$45,180</td><td>$62,400&ndash;$93,600</td><td>50&ndash;75% discount (varies by hospital)</td></tr>
        <tr><td>300&ndash;400% FPL</td><td>$45,180&ndash;$60,240</td><td>$93,600&ndash;$124,800</td><td>20&ndash;50% discount (varies)</td></tr>
        <tr><td>Over 400% FPL</td><td>Over $60,240</td><td>Over $124,800</td><td>Negotiate directly; payment plans available</td></tr>
    </tbody>
</table>

<p><strong>How to apply:</strong> Contact the hospital&rsquo;s financial counseling department before making any payments. Request the &ldquo;Financial Assistance Application&rdquo; or &ldquo;Charity Care Application.&rdquo; Bring:</p>

<ul>
    <li>Two recent pay stubs or your most recent federal tax return</li>
    <li>Proof of Maine residency (utility bill, lease, or Maine ID)</li>
    <li>Your itemized hospital bill</li>
    <li>Documentation of unusual expenses that reduce ability to pay</li>
</ul>

<p>Apply before paying anything. Under IRS 501(r), nonprofit hospitals cannot initiate aggressive collection actions (lawsuits, garnishment, credit reporting) while a financial assistance application is pending. Most Maine hospitals process applications within 10&ndash;14 business days.</p>

<h2 id="real-bill">3. Annotated Maine hospital bill</h2>

<p>Here&rsquo;s a sample ER bill from a Portland-area hospital for a patient treated for a severe allergic reaction. The patient had an in-network insurance plan.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Maine Medical Center &mdash; Portland &mdash; Date of Service: 03/10/2026</div>
    <div class="line-item">
        <span>99284 &mdash; Emergency Department Level 4 visit (facility)</span>
        <span>$3,180</span>
    </div>
    <div class="line-item">
        <span>94640 &mdash; Nebulizer treatment</span>
        <span>$420</span>
    </div>
    <div class="line-item flagged">
        <span>J0171 &mdash; Epinephrine injection &nbsp; &#9888; <em>Charged $890; Medicare allowable $7.40 &mdash; markup 120×</em></span>
        <span>$890</span>
    </div>
    <div class="line-item flagged">
        <span>J1200 &mdash; Diphenhydramine (Benadryl) injection &nbsp; &#9888; <em>Charged $340; Medicare allowable $0.72 &mdash; markup 472×</em></span>
        <span>$340</span>
    </div>
    <div class="line-item error">
        <span>99284 &mdash; Emergency Department Level 4 (duplicate charge) &nbsp; &#10060; <em>Billed twice &mdash; same date, same facility code</em></span>
        <span>$3,180</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$8,010</span>
    </div>
</div>

<p>This bill has a duplicate ER facility charge and two extremely inflated medication charges &mdash; diphenhydramine at 472&times; the Medicare allowable is one of the most common overcharges BillKarma sees on ER bills. Disputing the duplicate and negotiating the medication charges could reduce this bill by $3,500&ndash;$4,500.</p>

{_embed(mode="markup", title="Is your Maine hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="major-hospitals">4. Maine hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<div class="key-takeaway">
    <strong>Choosing a Maine hospital?</strong> Check our <a href="/hospitals/">hospital directory</a> for billing transparency grades, markup levels, and charity care availability at all 36 Maine hospitals.
</div>

<h2 id="medicaid">5. MaineCare Medicaid expansion</h2>

<p>Maine voters approved Medicaid expansion through a ballot initiative in 2017, and the expansion took full effect in 2019. <a href="https://legislature.maine.gov/statutes/22/title22sec3174-G.html" target="_blank" rel="noopener">22 MRS &sect;3174-G</a> covers adults under 65 with incomes up to 138% FPL.</p>

<p>In 2026, 138% FPL thresholds in Maine are approximately:</p>
<ul>
    <li>$20,783 for a single person</li>
    <li>$28,208 for a family of two</li>
    <li>$35,633 for a family of three</li>
    <li>$43,056 for a family of four</li>
</ul>

<p>Apply through Maine DHHS at maine.gov/dhhs/ofi, in person at any Maine DHHS district office, or by calling 1-855-797-4357. Federal law lets Medicaid cover up to 3 months before the month you apply, if you qualified then. <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">Starting January 1, 2027</a>, that drops to 1 month for expansion adults and 2 months for others.</p>

<h2 id="complaints">6. How to file a complaint in Maine</h2>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing / balance billing</td><td>Maine Bureau of Insurance</td><td>maine.gov/pfr/insurance &mdash; 1-800-300-5000</td></tr>
        <tr><td>Insurance claim denial</td><td>Maine Bureau of Insurance</td><td>File online at maine.gov/pfr/insurance</td></tr>
        <tr><td>Charity care denial / hospital billing</td><td>Maine DHHS (reviews free care complaints) / Attorney General</td><td>maine.gov/dhhs &mdash; maine.gov/ag/consumer</td></tr>
        <tr><td>Medicaid billing errors</td><td>Maine DHHS / Office of MaineCare Services</td><td>maine.gov/dhhs/oms</td></tr>
        <tr><td>Hospital billing fraud</td><td>HHS OIG</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
    </tbody>
</table>

<p>Include your itemized bill, insurance EOB, and a written timeline of events with any complaint. Maine Bureau of Insurance complaints are typically acknowledged within 5 business days.</p>

<h2 id="sol">7. Statute of limitations and debt collection</h2>

<p>Under <strong><a href="https://legislature.maine.gov/statutes/14/title14sec752.html" target="_blank" rel="noopener">14 MRS §752</a></strong>, Maine&rsquo;s statute of limitations is <strong>6 years</strong>. A hospital or collector has that long to sue you.</p>

<p><strong>Maine medical debt protections:</strong></p>
<ul>
    <li><strong>No wage garnishment.</strong> <a href="https://legislature.maine.gov/statutes/9-A/title9-Asec5-116-A.html" target="_blank" rel="noopener">9-A MRS &sect;5-116-A</a> bans garnishing wages to collect medical debt. The ban comes from <a href="https://legislature.maine.gov/legis/bills/display_ps.asp?LD=2129&snum=132" target="_blank" rel="noopener">a 2026 law, LD 2129</a>.</li>
    <li><strong>No lien on your main home.</strong> The same law bars liens on your main home, and forced sales of it, for medical debt.</li>
    <li><strong>No credit reporting.</strong> <a href="https://legislature.maine.gov/statutes/10/title10sec1310-H.html" target="_blank" rel="noopener">10 MRS &sect;1310-H</a> bars medical debt from credit reports.</li>
    <li><strong>No added interest or fees from collectors.</strong> Under <a href="https://legislature.maine.gov/statutes/32/title32sec11013.html" target="_blank" rel="noopener">32 MRS &sect;11013</a>, a debt collector cannot add these to medical debt. Before it sues, it must give you 30 days to show that your income is at or below 300% FPL.</li>
    <li><strong>Itemized bill.</strong> A hospital must send one within 30 days of your request (<a href="https://legislature.maine.gov/statutes/22/title22sec1712.html" target="_blank" rel="noopener">22 MRS &sect;1712</a>).</li>
</ul>

<p>Contact Pine Tree Legal Assistance at ptla.org for free legal help if you are facing collection or a lawsuit.</p>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Portland patient challenges 472× Benadryl markup</h3>
    <p>A Portland patient received an $8,010 ER bill that included $340 for a single diphenhydramine (Benadryl) injection &mdash; 472 times the Medicare allowable of $0.72. After uploading the bill to BillKarma and identifying the extreme markup, the patient sent a written dispute to Maine Medical Center billing, citing the Medicare rate and requesting justification.</p>
    <p>The hospital agreed to reduce the charge to a reasonable multiple of cost. Combined with removal of a duplicate ER charge, <strong>total bill reduction: $3,860.</strong></p>
</div>

<div class="case-study">
    <h3>Bangor uninsured patient qualifies for MaineCare retroactively</h3>
    <p>An uninsured Bangor resident earning $18,500/year (approximately 123% FPL) was hospitalized for two days after a fall and received a $19,000 bill. A hospital financial counselor suggested applying for MaineCare. The application was submitted, and the patient qualified under Maine&rsquo;s Medicaid expansion program.</p>
    <p>MaineCare was approved and reached back to the month of the hospital stay, covering the hospitalization in full. <strong>Total bill covered: $19,000.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long does a hospital have to sue me for a medical debt in Maine?</h3>
        <p>Maine&rsquo;s statute of limitations for written contracts is 6 years under 14 MRS §752. After 6 years, you can raise the time limit as a defense if you are sued. Get advice before you pay or sign anything on an old debt. Contact Pine Tree Legal Assistance at ptla.org for free help with old debts.</p>
    </div>
    <div class="faq-item">
        <h3>Does Maine have surprise billing protections?</h3>
        <p>Yes. Under 22 MRS &sect;1718-D and 24-A MRS &sect;4303-C, you owe only in-network cost-sharing for a surprise bill or out-of-network emergency care. The federal No Surprises Act also applies. File complaints with the Maine Bureau of Insurance at maine.gov/pfr/insurance or 1-800-300-5000.</p>
    </div>
    <div class="faq-item">
        <h3>Does Maine have Medicaid expansion?</h3>
        <p>Yes. Maine voters approved Medicaid expansion in 2017, and it took full effect in 2019. MaineCare covers adults up to 138% FPL &mdash; approximately $20,783 for a single person in 2026. Apply at maine.gov/dhhs/ofi or call 1-855-797-4357. Coverage can reach back up to 3 months. For most adults who apply on or after January 1, 2027, that drops to 1 month.</p>
    </div>
    <div class="faq-item">
        <h3>What are Maine's charity care requirements for hospitals?</h3>
        <p>Under 22 MRS &sect;1716-A, hospitals must give free medically necessary care to Maine residents at or below 200% FPL. They must decide within 45 days of a complete application. Payment plans are capped at 4% of monthly income for people at or below 400% FPL. Apply before making any payments.</p>
    </div>
    <div class="faq-item">
        <h3>What is Maine's wage garnishment limit for medical debt?</h3>
        <p>Maine bans wage garnishment for medical debt under 9-A MRS &sect;5-116-A, added by a 2026 law. It also bars liens on your main home for medical debt. For free legal help, contact Pine Tree Legal Assistance at ptla.org.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://legislature.maine.gov/statutes/14/title14sec752.html" target="_blank" rel="noopener">14 MRS §752: Maine Statute of Limitations</a></li>
    <li><a href="https://legislature.maine.gov/statutes/22/title22sec1716-A.html" target="_blank" rel="noopener">22 MRS §1716-A: Free care at Maine hospitals</a></li>
    <li><a href="https://legislature.maine.gov/statutes/22/title22sec1718-D-1.html" target="_blank" rel="noopener">22 MRS §1718-D: Limits on surprise bills from providers</a></li>
    <li><a href="https://legislature.maine.gov/statutes/24-A/title24-Asec4303-C.html" target="_blank" rel="noopener">24-A MRS §4303-C: Surprise bill rules for health plans</a></li>
    <li><a href="https://legislature.maine.gov/statutes/9-A/title9-Asec5-116-A.html" target="_blank" rel="noopener">9-A MRS §5-116-A: Medical debt, wages and main homes</a></li>
    <li><a href="https://legislature.maine.gov/statutes/32/title32sec11013.html" target="_blank" rel="noopener">32 MRS §11013: Debt collector limits</a></li>
    <li><a href="https://legislature.maine.gov/statutes/10/title10sec1310-H.html" target="_blank" rel="noopener">10 MRS §1310-H: Medical debt and credit reports</a></li>
    <li><a href="https://legislature.maine.gov/statutes/22/title22sec3174-G.html" target="_blank" rel="noopener">22 MRS §3174-G: MaineCare eligibility</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">42 U.S.C. 1396a: Federal Medicaid rules, including retroactive coverage</a></li>
    <li><a href="https://www.maine.gov/pfr/insurance/consumers" target="_blank" rel="noopener">Maine Bureau of Insurance: Consumers</a></li>
    <li><a href="https://www.maine.gov/dhhs/oms/" target="_blank" rel="noopener">Maine DHHS: Office of MaineCare Services</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Federal Surprise Billing Protections</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
    <li><a href="https://www.cms.gov/priorities/key-initiatives/hospital-price-transparency" target="_blank" rel="noopener">CMS: Hospital Price Transparency</a></li>
</ul>
""",
})
