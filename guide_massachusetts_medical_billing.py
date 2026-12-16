"""Guide: Massachusetts Medical Billing Laws."""

from guides import register, _embed

register("massachusetts-medical-billing-laws", {
    "title": "Massachusetts Medical Billing Laws: Health Safety Net",
    "meta_description": "Massachusetts patient rights: Health Safety Net help up to 300% FPL, out-of-network notice rules, wage protections and Chapter 93A for unfair billing.",
    "published": "2026-02-28",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "What is the Health Safety Net in Massachusetts and who qualifies?",
            "a": "The Health Safety Net (HSN) is Massachusetts's unique program that covers medically necessary hospital and community health center services for uninsured and underinsured residents. Full HSN coverage is available to individuals at or below 150% of the Federal Poverty Level ($23,475 single / $48,225 family of four in 2026). Partial HSN coverage with a deductible applies from 150% to 300% FPL ($46,950 single / $96,450 family of four). Unlike charity care programs in other states, HSN is a statewide program administered by the Massachusetts Health Safety Net Office, not left to individual hospital discretion.",
        },
        {
            "q": "Can I use Chapter 93A to fight an unfair medical bill in Massachusetts?",
            "a": "Yes. Massachusetts General Laws Chapter 93A (the Consumer Protection Act) prohibits unfair or deceptive acts in trade or commerce. It can apply when a bill is false or misleading, such as charges for care you did not get. A high price alone may not be enough. You must first send a written demand letter and give the provider 30 days to make a reasonable offer. If you win, a court can award attorney fees, and two to three times your losses if the conduct was willful. Talk to a lawyer before you sue.",
        },
        {
            "q": "Does MassHealth provide retroactive coverage for medical bills?",
            "a": "It can. The general federal Medicaid rule covers up to 3 months before the month you apply, if you qualified then. For applications filed on or after January 1, 2027, that drops to 1 month for expansion adults and 2 months for others. MassHealth's own start date rules have changed over time, so ask. Tell MassHealth about any medical bills from the 3 months before you applied, and apply as soon as you can.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Massachusetts?",
            "a": "Massachusetts has a 6-year statute of limitations on medical debt under MGL Chapter 260 Section 2. The clock starts when the debt became due. After 6 years, you can raise the time limit as a defense if you are sued. If a debt is too old, state rules (940 CMR 7.07) require the collector to tell you that you may not be able to be sued for it. Making a payment or signing a paper that says you owe the debt can restart the clock.",
        },
        {
            "q": "How does the Massachusetts individual mandate affect my medical bills?",
            "a": "Massachusetts has maintained its own individual health insurance mandate since 2006, independent of the now-unenforced federal mandate. Residents who can afford insurance but choose not to buy it face a state tax penalty. The mandate has helped Massachusetts achieve the lowest uninsured rate in the nation at approximately 2.5%. For billing purposes, the mandate means most Massachusetts residents have some coverage. If you are uninsured, you may still qualify for HSN based on income. HSN may not help if you could get affordable insurance and did not take it. Hospitals must still treat you in an emergency.",
        },
    ],
    "body": f"""
<p class="lead">Massachusetts pioneered universal health coverage in 2006 &mdash; a full four years before the Affordable Care Act &mdash; and maintains the lowest uninsured rate in the nation at roughly 2.5%. But near-universal coverage does not mean zero billing problems. Underinsured residents still face high deductibles. The good news: Massachusetts offers uniquely powerful patient protections, including the Health Safety Net (HSN) program, strong limits on wage garnishment, and Chapter 93A, a consumer protection law that allows <strong>up to triple damages</strong> for willful unfair or deceptive acts. This guide explains every tool available to Massachusetts patients.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#individual-mandate">Massachusetts individual mandate and near-universal coverage</a></li>
        <li><a href="#health-safety-net">Health Safety Net (HSN) program</a></li>
        <li><a href="#masshealth">MassHealth (Medicaid) protections</a></li>
        <li><a href="#surprise-billing">Surprise billing protections</a></li>
        <li><a href="#debt-protections">Medical debt protections</a></li>
        <li><a href="#pricing-transparency">Hospital pricing and cost transparency</a></li>
        <li><a href="#how-to-dispute">How to dispute a Massachusetts hospital bill</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="individual-mandate">1. Massachusetts individual mandate and near-universal coverage</h2>

<p>Massachusetts made history in 2006 when Governor Mitt Romney signed Chapter 58 of the Acts of 2006, creating the nation&rsquo;s first state-level individual health insurance mandate. Unlike the federal ACA mandate (which effectively became $0 in 2019), the Massachusetts mandate remains <strong>actively enforced</strong> with real tax penalties for residents who can afford coverage but do not obtain it.</p>

<p>Key features of the Massachusetts mandate:</p>

<ul>
    <li><strong>Lowest uninsured rate in the nation.</strong> Approximately 2.5% of Massachusetts residents lack insurance, compared to a national average of roughly 8%. This means the vast majority of billing disputes in Massachusetts involve insured patients facing high cost-sharing, not fully uninsured patients.</li>
    <li><strong>Health Connector marketplace.</strong> The Massachusetts Health Connector (the state&rsquo;s ACA exchange) offers subsidized plans with ConnectorCare, a program with lower premiums and copays for residents who meet its income rules.</li>
    <li><strong>Tax penalty for noncompliance.</strong> Residents who do not maintain Minimum Creditable Coverage (MCC) face a penalty on their state income tax return. The penalty can be up to 50% of the <a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111M/Section2" target="_blank" rel="noopener">lowest premium available to you</a>.</li>
    <li><strong>Still eligible for help if uninsured.</strong> Even residents who are uninsured &mdash; whether because they cannot afford coverage or chose not to enroll &mdash; can apply for the Health Safety Net and hospital financial assistance. There are limits: under <a href="https://www.law.cornell.edu/regulations/massachusetts/101-CMR-613-04" target="_blank" rel="noopener">state rules</a>, you may not get full HSN help if you could get affordable insurance or job-based coverage.</li>
</ul>

<div class="key-takeaway">
    <strong>Underinsured is the bigger problem in Massachusetts.</strong> With near-universal coverage, most billing disputes involve high deductibles and coinsurance on insured patients rather than fully uninsured patients. If you have insurance but face a bill you cannot afford, you are still eligible for the Health Safety Net and hospital financial assistance programs. Check your hospital&rsquo;s markup rate in our <a href="/hospitals/">hospital directory</a>.
</div>

<h2 id="health-safety-net">2. Health Safety Net (HSN) program</h2>

<p>The Health Safety Net is Massachusetts&rsquo;s unique statewide program that pays for medically necessary services at hospitals and community health centers for uninsured and underinsured residents. Unlike charity care programs in most other states &mdash; which are set by individual hospitals and vary widely &mdash; HSN is a <strong>centralized, state-administered program</strong> with uniform eligibility rules.</p>

<p>HSN coverage comes in two tiers:</p>

<ul>
    <li><strong>Full HSN (Health Safety Net Full):</strong> Available to residents at or below 150% FPL. It pays for hospital and community health center services <a href="https://www.mass.gov/info-details/health-safety-net-for-patients" target="_blank" rel="noopener">with no deductible</a>. It does not pay private doctors or labs that are not part of the hospital.</li>
    <li><strong>Partial HSN (Health Safety Net Partial):</strong> Available to residents between 150% and 300% FPL. Covers the same services but with a deductible based on income. The deductible is <a href="https://www.law.cornell.edu/regulations/massachusetts/101-CMR-613-04" target="_blank" rel="noopener">based on your income and the state&rsquo;s low-cost plan premiums</a>.</li>
</ul>

<table>
    <thead>
        <tr><th>Household Size</th><th>150% FPL (Full HSN &mdash; free care)</th><th>300% FPL (max for Partial HSN)</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$23,475</td><td>$46,950</td></tr>
        <tr><td>2 people</td><td>$31,725</td><td>$63,450</td></tr>
        <tr><td>3 people</td><td>$39,975</td><td>$79,950</td></tr>
        <tr><td>4 people</td><td>$48,225</td><td>$96,450</td></tr>
        <tr><td>5 people</td><td>$56,475</td><td>$112,950</td></tr>
    </tbody>
</table>

<p><em>Note: FPL figures are based on 2026 HHS poverty guidelines. Confirm current thresholds at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a> before applying.</em></p>

<p>How HSN differs from charity care in other states:</p>

<ul>
    <li><strong>Statewide rules.</strong> The income rules are the same across the state. You can use HSN only at acute care hospitals and community health centers.</li>
    <li><strong>Covers the underinsured.</strong> If you have insurance but your deductible or coinsurance leaves you with a bill you cannot afford, HSN may cover the deductible or coinsurance if your income qualifies. It does not cover private insurance copays.</li>
    <li><strong>Application at the hospital.</strong> You can apply for HSN at the hospital where you received care. The hospital&rsquo;s financial counseling office submits your application to the Health Safety Net Office for determination.</li>
    <li><strong>Short look-back.</strong> You can apply after you get care, but act fast. HSN coverage starts on <a href="https://www.law.cornell.edu/regulations/massachusetts/101-CMR-613-02" target="_blank" rel="noopener">the tenth day before your application</a> is received.</li>
    <li><strong>Collection limits.</strong> Hospitals must offer HSN patients <a href="https://www.law.cornell.edu/regulations/massachusetts/101-CMR-613-08" target="_blank" rel="noopener">interest-free payment plans</a>. They need special approval before taking legal action against your home or car.</li>
</ul>

<p>Use our calculator to compare your charges to Medicare rates before applying &mdash; knowing the markup strengthens any financial assistance application:</p>

{_embed(mode="markup", title="Compare your Massachusetts hospital bill to Medicare rates", subtitle="Enter a CPT code and billed amount to see the markup over Medicare.", height="420")}

<h2 id="masshealth">3. MassHealth (Medicaid) protections</h2>

<p>MassHealth is Massachusetts&rsquo;s Medicaid program, expanded under the ACA to cover adults up to 138% FPL. Massachusetts was an early Medicaid expansion state, and MassHealth now covers over 2 million residents &mdash; roughly 28% of the state&rsquo;s population. MassHealth offers several billing protections that go beyond what many other state Medicaid programs provide:</p>

<ul>
    <li><strong>Care you got before you applied.</strong> The general <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">federal Medicaid rule</a> covers up to 3 months before the month you apply, if you qualified then. For applications filed on or after January 1, 2027, that drops to 1 month for expansion adults and 2 months for others. MassHealth&rsquo;s own start date rules have changed over time, so ask what applies to you.</li>
    <li><strong>No balance billing.</strong> Under <a href="https://www.law.cornell.edu/cfr/text/42/447.15" target="_blank" rel="noopener">federal Medicaid rules</a>, MassHealth providers cannot bill you for the difference between their charges and the MassHealth payment rate. If a provider accepts MassHealth, your cost-sharing is limited to the MassHealth-specified copays (which are minimal &mdash; often $0 to $3).</li>
    <li><strong>Premium assistance.</strong> MassHealth Premium Assistance helps members who have access to employer-sponsored insurance by paying their premiums and cost-sharing, ensuring coverage without the member bearing the full cost.</li>
</ul>

<div class="key-takeaway">
    <strong>Lost your job or income recently?</strong> Apply for MassHealth immediately &mdash; even if you already received care. Tell MassHealth about any medical bills from the last 3 months, because some of them may be covered. Apply online at <a href="https://www.mass.gov/masshealth" target="_blank" rel="noopener">mass.gov/masshealth</a> or call 1-800-841-2900. You can also apply for the Health Safety Net at the same time if your income is above MassHealth limits but below 300% FPL.
</div>

<h2 id="surprise-billing">4. Surprise billing protections</h2>

<p>The federal No Surprises Act (NSA) is the main protection against surprise bills. Massachusetts adds its own notice rules for planned care (<a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111/Section228" target="_blank" rel="noopener">MGL Chapter 111, Section 228</a>) and rules for state-regulated health plans (<a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXXII/Chapter176O/Section6" target="_blank" rel="noopener">Chapter 176O, Section 6</a>). Here is how they fit together:</p>

<ul>
    <li><strong>Emergency services.</strong> Under the federal NSA, out-of-network providers cannot balance bill you for emergency care. You pay only your in-network cost-sharing amount, regardless of whether the facility or individual provider is in your plan&rsquo;s network.</li>
    <li><strong>Non-emergency at in-network facility.</strong> If you receive care from an out-of-network provider at an in-network hospital (such as an anesthesiologist, radiologist, or pathologist you did not choose), you owe only in-network cost-sharing under the NSA. State-regulated plans must also cover this care at the in-network cost unless you had a reasonable chance to choose an in-network provider.</li>
    <li><strong>Advance notice requirement.</strong> For care planned more than 7 days ahead, a provider that is out of network must tell you so, out loud and in writing, at least <strong>7 days before</strong>. If it does not, it may bill you only your in-network cost-sharing. The state can fine it up to $2,500 each time.</li>
    <li><strong>State-regulated vs. self-funded plans.</strong> State plan rules cover insurance regulated by Massachusetts. If your employer pays claims itself (a self-funded plan), the federal NSA still protects you.</li>
</ul>

<table>
    <thead>
        <tr><th>Protection</th><th>Massachusetts Law</th><th>Federal No Surprises Act</th></tr>
    </thead>
    <tbody>
        <tr><td>Emergency balance billing</td><td>The state notice law does not cover emergencies</td><td>Banned; patient pays in-network cost-sharing</td></tr>
        <tr><td>Non-emergency at in-network facility</td><td>State-regulated plans cover it at in-network cost unless you could choose otherwise</td><td>Banned for ancillary providers; others need your signed consent</td></tr>
        <tr><td>Scope</td><td>Providers (notice law) and state-regulated plans</td><td>All plans including self-funded ERISA</td></tr>
        <tr><td>Penalty</td><td>Up to $2,500 for each missed notice</td><td>Enforced by federal agencies; call 1-800-985-3059</td></tr>
        <tr><td>Advance notice</td><td>At least 7 days before planned care</td><td>72 hours before, when consent is allowed</td></tr>
    </tbody>
</table>

<p>Received a surprise bill from an out-of-network provider in Massachusetts? <a href="/scan">Upload it to BillKarma</a> &mdash; we identify balance billing violations and generate a dispute letter citing both Massachusetts law and the No Surprises Act.</p>

<h2 id="debt-protections">5. Medical debt protections</h2>

<p>Massachusetts offers several layers of protection for patients facing medical debt, including one of the most powerful consumer protection tools in the country &mdash; Chapter 93A:</p>

<h3>Statute of limitations: 6 years</h3>

<p>Massachusetts has a 6-year statute of limitations on medical debt under <a href="https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleV/Chapter260/Section2" target="_blank" rel="noopener">MGL Chapter 260, Section 2</a>. The clock starts when the debt became due. After 6 years, you can raise the time limit as a defense. A collector that contacts you about a debt that is too old <a href="https://www.law.cornell.edu/regulations/massachusetts/940-CMR-7-07" target="_blank" rel="noopener">must tell you</a> it may not be enforceable in court. A payment or a signed paper can restart the clock. Learn more about <a href="/statute-of-limitations">medical debt statutes of limitations by state</a>.</p>

<h3>Chapter 93A: Up to triple damages for unfair acts</h3>

<p>This is Massachusetts&rsquo;s most powerful patient weapon. Chapter 93A of the Massachusetts General Laws (the Consumer Protection Act) prohibits <a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter93A/Section2" target="_blank" rel="noopener">&ldquo;unfair or deceptive acts or practices&rdquo;</a> in trade or commerce. Whether it fits a hospital bill depends on the facts, so get legal advice. How <a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter93A/Section9" target="_blank" rel="noopener">a consumer claim</a> works:</p>

<ul>
    <li><strong>Treble damages.</strong> If the act was willful or knowing, or the provider refused to settle in bad faith, the court awards <strong>two to three times</strong> the actual damages. A $10,000 loss could become a $20,000 to $30,000 judgment.</li>
    <li><strong>Attorney fees.</strong> If you win, the court also awards reasonable attorney fees.</li>
    <li><strong>30-day demand letter.</strong> Before filing suit, you must send a written demand letter describing the unfair practice and the relief you are seeking. The provider has 30 days to make a &ldquo;reasonable offer of settlement.&rdquo; If it makes a reasonable offer and you turn it down, your award can be limited to that offer.</li>
    <li><strong>What tends to fit.</strong> False or misleading charges, such as billing for care you did not get, or deceptive collection tactics. A high price by itself may not be enough.</li>
</ul>

<h3>Wage garnishment limits</h3>

<p>Massachusetts protects more of your pay than federal law. <a href="https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleIV/Chapter246/Section28" target="_blank" rel="noopener">MGL Chapter 246, Section 28</a> protects the greater of <strong>85% of your gross wages</strong> or 50 times the higher of the federal or state minimum wage per week. Your home is protected too. <a href="https://malegislature.gov/Laws/GeneralLaws/PartII/TitleI/Chapter188/Section1" target="_blank" rel="noopener">MGL Chapter 188</a> gives an automatic homestead exemption of <strong>$125,000</strong>, or up to <strong>$1,000,000</strong> if you record a homestead declaration.</p>

<h3>Hospital lien restrictions</h3>

<p>Under <a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111/Section70A" target="_blank" rel="noopener">MGL Chapter 111, Section 70A</a>, a hospital lien attaches to money you recover from someone else for an accident. It is limited to reasonable charges. A hospital cannot place a lien on your home simply for an unpaid medical bill without first obtaining a court judgment.</p>

<h2 id="pricing-transparency">6. Hospital pricing and cost transparency</h2>

<p>Massachusetts is a national leader in health care cost transparency, driven largely by the Center for Health Information and Analysis (CHIA):</p>

<ul>
    <li><strong>Cost growth benchmark.</strong> The Health Policy Commission (HPC) sets a <a href="https://masshpc.gov/cost-containment/benchmark" target="_blank" rel="noopener">statewide target for health care spending growth</a> each year. CHIA reports how the state did against it.</li>
    <li><strong>Hospital-specific data.</strong> CHIA publishes detailed hospital-specific pricing and financial data, including relative price levels, total medical expense, and payer mix. This data is publicly available at <a href="https://www.chiamass.gov" target="_blank" rel="noopener">chiamass.gov</a> and is invaluable for comparing what your hospital charges versus state benchmarks.</li>
    <li><strong>Federal price transparency compliance.</strong> Like all US hospitals, Massachusetts facilities must comply with the CMS Hospital Price Transparency Rule, publishing machine-readable files of their standard charges and a consumer-friendly display of shoppable services. Massachusetts hospitals have among the highest compliance rates in the nation due to existing state transparency infrastructure.</li>
    <li><strong>Good Faith Estimates.</strong> Under the federal No Surprises Act, uninsured and self-pay patients must receive a Good Faith Estimate before scheduled services. In Massachusetts, this works alongside existing state disclosure requirements.</li>
</ul>

<p>Use our <a href="/calculator">free calculator</a> to look up the Medicare benchmark for any CPT code and compare it to what your Massachusetts hospital charged. Knowing the benchmark gives you leverage in any dispute or financial assistance negotiation.</p>

<h2 id="how-to-dispute">7. How to dispute a Massachusetts hospital bill</h2>

<h3>Step 1: Request an itemized bill</h3>
<p>Contact the hospital&rsquo;s billing department and request a full itemized statement with CPT codes, revenue codes, quantities, and unit prices for every charge. <a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111/Section70E" target="_blank" rel="noopener">MGL Chapter 111, Section 70E</a> gives you the right to an itemized bill on request. Put your request in writing and keep a dated copy.</p>

<h3>Step 2: Compare charges to Medicare rates</h3>
<p><a href="/scan">Upload your bill to BillKarma</a> or use our calculator to check every CPT code against the Medicare rate. Any charge exceeding 4&times; Medicare is a strong candidate for dispute, particularly in a state where CHIA tracks cost growth benchmarks.</p>

<h3>Step 3: Apply for HSN or hospital financial assistance</h3>
<p>If your income is below 300% FPL, apply for the Health Safety Net immediately. If you are above that threshold, ask the hospital about its own financial assistance policy &mdash; many Massachusetts hospitals offer charity care above the HSN limits, particularly nonprofit facilities subject to IRS 501(r). Apply for <a href="/charity-care">charity care</a> even if you have insurance &mdash; your patient responsibility portion may qualify.</p>

<h3>Step 4: Send a Chapter 93A demand letter</h3>
<p>If you believe the billing is unfair or deceptive &mdash; for example, billing for services you did not get &mdash; send a written demand letter under Chapter 93A. Describe the unfair practice, cite the statute, and specify the resolution you are seeking (bill reduction, write-off, or refund). The provider has 30 days to respond with a reasonable settlement offer. The letter is required before you can sue. It also gives the provider a reason to settle.</p>

<h3>Step 5: File complaints with state agencies</h3>
<p>If the hospital does not resolve your dispute:</p>
<ul>
    <li><strong>AG Consumer Protection Division.</strong> File a complaint with the Massachusetts Attorney General&rsquo;s office under Chapter 93A. The AG&rsquo;s office has authority to investigate unfair billing practices and can bring enforcement actions. File at <a href="https://www.mass.gov/how-to/file-a-consumer-complaint" target="_blank" rel="noopener">mass.gov/how-to/file-a-consumer-complaint</a>.</li>
    <li><strong>Division of Insurance (DOI).</strong> For insurance-related billing disputes (claim denials, balance billing violations, surprise bills), file with the MA DOI at <a href="https://www.mass.gov/orgs/division-of-insurance" target="_blank" rel="noopener">mass.gov/orgs/division-of-insurance</a>.</li>
    <li><strong>Health Safety Net Office.</strong> If your HSN application was denied or you were not informed of HSN eligibility, contact the Health Safety Net Office directly through <a href="https://www.mass.gov/info-details/health-safety-net-for-patients" target="_blank" rel="noopener">mass.gov/info-details/health-safety-net-for-patients</a>.</li>
    <li><strong>Health Policy Commission.</strong> For concerns about excessive hospital pricing or cost growth, file with the HPC at <a href="https://masshpc.gov/" target="_blank" rel="noopener">masshpc.gov</a>.</li>
</ul>

<div class="key-takeaway">
    <strong>Chapter 93A can help when a bill is false or misleading.</strong> Send a clear demand letter that lists the exact charges and what you want fixed. The provider has 30 days to make a reasonable offer. <a href="/scan">Upload your bill to BillKarma</a> to identify the specific charges to cite in your demand letter.
</div>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study 1: $14,500 ER bill covered by Health Safety Net &mdash; Worcester</h3>
    <p><strong>Situation:</strong> A single mother of two in Worcester visited the emergency room after her child suffered a severe asthma attack requiring overnight observation. The family had no insurance at the time due to a gap between jobs. The hospital billed $14,500 for the ER visit, observation stay, respiratory treatments, and lab work.</p>
    <p><strong>Patient profile:</strong> Family of 3, household income $36,000/year &mdash; approximately 135% of FPL, below the 150% threshold for Full HSN coverage.</p>
    <p><strong>Action:</strong> The hospital&rsquo;s financial counselor helped the family complete an HSN application during the visit. The application was submitted to the Health Safety Net Office with proof of income (two recent pay stubs and the prior year&rsquo;s tax return). The family was determined eligible for Full HSN within 3 weeks.</p>
    <p><strong>Result:</strong> The entire $14,500 bill was covered by the Health Safety Net with $0 patient responsibility. The family also received assistance enrolling in MassHealth for ongoing coverage.</p>
    <p><strong>Savings: $14,500.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 2: Chapter 93A demand letter triggers $9,200 bill reduction &mdash; Boston</h3>
    <p><strong>Situation:</strong> A patient in Boston received a $12,800 bill for an outpatient endoscopy procedure (CPT 43239). The patient had insurance with a $4,000 deductible and 20% coinsurance, leaving a patient responsibility of $9,200 after insurance adjustments. The patient discovered that the same procedure at a nearby facility was priced at $3,400 and that the Medicare rate was $1,850. The hospital&rsquo;s charge was 6.9&times; Medicare.</p>
    <p><strong>Action:</strong> The patient sent a Chapter 93A demand letter to the hospital&rsquo;s billing department, citing: (1) the 6.9&times; Medicare markup as evidence of unfair pricing, (2) CHIA data showing the hospital&rsquo;s relative price level was 40% above the state median, (3) the hospital&rsquo;s failure to provide a Good Faith Estimate before the procedure, and (4) a demand for the bill to be reduced to 3&times; Medicare ($5,550 total, reducing patient responsibility to approximately $3,100). The letter noted that failure to respond within 30 days would result in a formal 93A complaint with the AG&rsquo;s office and potential litigation seeking treble damages.</p>
    <p><strong>Result:</strong> The hospital responded within 18 days, offering to reduce the total charge to $5,800 (3.1&times; Medicare). After insurance adjustments, the patient&rsquo;s responsibility dropped from $9,200 to $2,960. No lawsuit was filed.</p>
    <p><strong>Savings: $6,240.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 3: MassHealth retroactive coverage eliminates $7,800 hospital bill &mdash; Springfield</h3>
    <p><strong>Situation:</strong> A patient in Springfield lost his job and employer-sponsored insurance on January 15, 2026. On January 20, he was hospitalized for acute appendicitis requiring an emergency appendectomy. The hospital billed $7,800 for the surgery and 2-night stay. The patient had no insurance at the time of service.</p>
    <p><strong>Action:</strong> While still in the hospital, the patient applied for MassHealth with assistance from the hospital&rsquo;s financial counselor. His income from the prior month was below 138% FPL (his last paycheck had been received before the job loss, but his projected annual income qualified). The MassHealth application was filed on January 22 &mdash; just 2 days after the hospitalization began.</p>
    <p><strong>Result:</strong> MassHealth approved the application with a start date before January 20, covering the entire hospitalization. The $7,800 bill was paid by MassHealth, and the patient&rsquo;s liability was $0. The patient remained enrolled in MassHealth for ongoing coverage while job searching.</p>
    <p><strong>Savings: $7,800.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>What is the Health Safety Net in Massachusetts and who qualifies?</h3>
        <p>The Health Safety Net (HSN) is a statewide program covering medically necessary hospital and community health center care for uninsured and underinsured Massachusetts residents. Full HSN (no cost-sharing) is available at or below 150% FPL ($23,475 single / $48,225 family of four in 2026). Partial HSN (with a deductible) covers residents from 150% to 300% FPL ($46,950 single / $96,450 family of four). Apply through the hospital&rsquo;s financial counseling office or contact <a href="https://www.mass.gov/info-details/health-safety-net-for-patients" target="_blank" rel="noopener">mass.gov/info-details/health-safety-net-for-patients</a>.</p>
    </div>

    <div class="faq-item">
        <h3>Can I use Chapter 93A to fight an unfair medical bill in Massachusetts?</h3>
        <p>Sometimes. Chapter 93A bars unfair or deceptive acts in trade or commerce. It fits best when a bill is false or misleading. A high price alone may not be enough. Send a written demand letter first. The provider has 30 days to offer a reasonable settlement. If you sue and win, a court can award attorney fees, and two to three times your losses for willful conduct. File a complaint with the <a href="https://www.mass.gov/how-to/file-a-consumer-complaint" target="_blank" rel="noopener">MA Attorney General&rsquo;s office</a> for additional enforcement support.</p>
    </div>

    <div class="faq-item">
        <h3>Does MassHealth provide retroactive coverage for medical bills?</h3>
        <p>It can. The general federal rule covers up to 3 months before the month you apply, if you qualified then. For applications filed on or after January 1, 2027, that drops to 1 month for expansion adults and 2 months for others. MassHealth&rsquo;s own start date rules have changed over time, so tell it about any recent bills and ask. Apply online at <a href="https://www.mass.gov/masshealth" target="_blank" rel="noopener">mass.gov/masshealth</a> or call 1-800-841-2900.</p>
    </div>

    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in Massachusetts?</h3>
        <p>Massachusetts has a 6-year statute of limitations under MGL Chapter 260, Section 2. The clock runs from when the debt became due. After 6 years, you can raise the time limit as a defense. Collectors must tell you if a debt may be too old to enforce in court. A payment or a signed paper can restart the clock, so check the age of the debt first.</p>
    </div>

    <div class="faq-item">
        <h3>How does the Massachusetts individual mandate affect my medical bills?</h3>
        <p>The mandate requires most residents to have health insurance, resulting in the lowest uninsured rate in the nation (~2.5%). If you lack insurance, you may face a tax penalty, but you can still apply for the Health Safety Net, MassHealth and hospital financial assistance. HSN may not help if you turned down affordable coverage. If you are between jobs or cannot afford marketplace coverage, apply for MassHealth or HSN immediately.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.mass.gov/info-details/health-safety-net-for-patients" target="_blank" rel="noopener">Mass.gov: Health Safety Net for Patients</a></li>
    <li><a href="https://www.mass.gov/masshealth" target="_blank" rel="noopener">MassHealth (Massachusetts Medicaid): Coverage and Enrollment</a></li>
    <li><a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter93A" target="_blank" rel="noopener">MGL Chapter 93A: Massachusetts Consumer Protection Act</a></li>
    <li><a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111/Section228" target="_blank" rel="noopener">MGL Chapter 111, Section 228: Network and price notices</a></li>
    <li><a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXXII/Chapter176O/Section6" target="_blank" rel="noopener">MGL Chapter 176O, Section 6: Health plan coverage rules</a></li>
    <li><a href="https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleV/Chapter260/Section2" target="_blank" rel="noopener">MGL Chapter 260, Section 2: Six-year time limit</a></li>
    <li><a href="https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleIV/Chapter246/Section28" target="_blank" rel="noopener">MGL Chapter 246, Section 28: Wage protection</a></li>
    <li><a href="https://malegislature.gov/Laws/GeneralLaws/PartII/TitleI/Chapter188/Section1" target="_blank" rel="noopener">MGL Chapter 188, Section 1: Homestead exemption</a></li>
    <li><a href="https://www.law.cornell.edu/regulations/massachusetts/101-CMR-613-04" target="_blank" rel="noopener">101 CMR 613.04: Health Safety Net eligibility</a></li>
    <li><a href="https://www.law.cornell.edu/regulations/massachusetts/940-CMR-7-07" target="_blank" rel="noopener">940 CMR 7.07: Debt collection rules</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">42 U.S.C. 1396a: Federal Medicaid rules, including retroactive coverage</a></li>
    <li><a href="https://www.chiamass.gov" target="_blank" rel="noopener">Center for Health Information and Analysis (CHIA): Hospital Cost and Pricing Data</a></li>
    <li><a href="https://masshpc.gov/" target="_blank" rel="noopener">Massachusetts Health Policy Commission</a></li>
    <li><a href="https://www.mass.gov/how-to/file-a-consumer-complaint" target="_blank" rel="noopener">Massachusetts Attorney General: File a Consumer Complaint (Chapter 93A)</a></li>
    <li><a href="https://www.mass.gov/orgs/division-of-insurance" target="_blank" rel="noopener">Massachusetts Division of Insurance: File a Billing Complaint</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
</ul>
""",
})
