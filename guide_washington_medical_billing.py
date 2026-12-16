"""Guide: Washington State Medical Billing Laws."""

from guides import register, _embed

register("washington-state-medical-billing-laws", {
    "title": "Washington State Medical Billing Laws",
    "meta_description": "Washington bans surprise bills, including many ambulance bills, and requires charity care at every hospital. Learn the income limits and how to dispute.",
    "published": "2026-02-28",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Does Washington's Balance Billing Protection Act cover ground ambulance bills?",
            "a": "Yes, for many plans. Since January 1, 2025, state-regulated health plans that are issued or renewed fall under RCW 48.49.200. An out-of-network ground ambulance cannot balance bill you for a covered service. You owe only your in-network cost-sharing. The law sets what the insurer pays the ambulance, so you stay out of it. Self-funded employer plans are covered only if the plan chose to join. The federal No Surprises Act does not cover ground ambulances.",
        },
        {
            "q": "What is the income limit for free charity care at Washington hospitals?",
            "a": "It depends on the hospital. Under RCW 70.170.060, large hospitals and health systems must give free care up to 300% of the Federal Poverty Level (FPL), about $46,950 for a single person or $96,450 for a family of four in 2026. They must give discounts up to 400% FPL. All other hospitals must give free care up to 200% FPL and discounts up to 300% FPL. The rule covers insured patients too, for the part they owe. You can apply after you get the bill.",
        },
        {
            "q": "What is Washington's statute of limitations on medical debt?",
            "a": "Washington has a 6-year statute of limitations on written contracts and account debts (RCW 4.16.040). If you make a late payment within the 6 years, the clock starts over. A payment made after the 6 years are up does not bring the debt back (RCW 4.16.270). If you are sued, you must answer and raise the time limit. Washington also protects at least 80% of your take-home pay from garnishment for consumer debt.",
        },
        {
            "q": "How do I file a complaint about a surprise medical bill in Washington?",
            "a": "Washington patients have two primary complaint channels. For insurance-related surprise billing disputes, file with the Washington Office of the Insurance Commissioner (OIC) at insurance.wa.gov — the OIC has enforcement authority and can order refunds. For broader hospital billing complaints or Consumer Protection Act violations, file with the Washington Attorney General's Consumer Protection Division at atg.wa.gov. For federal No Surprises Act violations, you can also file with CMS at 1-800-985-3059.",
        },
        {
            "q": "Does Washington's BBPA apply if I have a self-funded employer health plan?",
            "a": "Only if your plan chose to join. The BBPA covers state-regulated health plans. A self-funded employer plan can elect to take part (RCW 48.49.130), so ask your plan or HR office. If it did not join, the federal No Surprises Act still protects you from most surprise bills, but not from ground ambulance bills. File complaints about those plans with CMS at 1-800-985-3059.",
        },
    ],
    "body": f"""
<p class="lead">Washington State has built one of the most comprehensive patient billing protection frameworks in the country. The Balance Billing Protection Act (HB 1065, effective 2020) bans surprise bills from out-of-network providers for emergency services, many services at in-network facilities, <em>and</em> ambulance rides. Combined with the Washington Charity Care Act (RCW 70.170), which requires every hospital to give free care to patients below a set income limit, Washington patients have powerful tools to fight unfair medical bills. This guide explains every protection available to you and how to use them.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#bbpa">WA Balance Billing Protection Act (BBPA)</a></li>
        <li><a href="#charity-care">WA Charity Care Act (RCW 70.170)</a></li>
        <li><a href="#medical-debt">WA medical debt protections</a></li>
        <li><a href="#apple-health">Apple Health (WA Medicaid)</a></li>
        <li><a href="#pricing-transparency">WA hospital pricing and transparency</a></li>
        <li><a href="#insurance-protections">WA insurance protections</a></li>
        <li><a href="#how-to-dispute">How to dispute a WA hospital bill</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="bbpa">1. WA Balance Billing Protection Act (BBPA)</h2>

<p>Washington&rsquo;s Balance Billing Protection Act (BBPA), passed as <a href="https://app.leg.wa.gov/billsummary?BillNumber=1065&Year=2019&Initiative=false" target="_blank" rel="noopener">HB 1065</a> in 2019 and took effect January 1, 2020. It is now <a href="https://app.leg.wa.gov/RCW/default.aspx?cite=48.49.020" target="_blank" rel="noopener">RCW 48.49</a>. It predates the federal No Surprises Act (NSA) by two years and in several respects provides <strong>broader protections</strong> than federal law.</p>

<p>Key provisions of the BBPA:</p>

<ul>
    <li><strong>Emergency services:</strong> Out-of-network providers at any emergency facility cannot balance bill you. You pay only your in-network cost-sharing amount (deductible, copay, coinsurance), regardless of whether the provider or facility is in your plan&rsquo;s network.</li>
    <li><strong>Non-emergency services at in-network facilities:</strong> If you receive care at an in-network hospital or surgical center and an out-of-network provider (anesthesiologist, radiologist, pathologist, neonatologist, or assistant surgeon) treats you, that provider <strong>cannot balance bill you</strong>. You owe only your in-network cost-sharing.</li>
    <li><strong>Ambulance rides:</strong> Air ambulances cannot balance bill you. For state-regulated plans issued or renewed since January 1, 2025, out-of-network ground ambulances cannot balance bill you for covered services either (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=48.49.200" target="_blank" rel="noopener">RCW 48.49.200</a>). The federal No Surprises Act does not cover ground ambulances.</li>
    <li><strong>Baseball-style arbitration:</strong> When a doctor or facility and the insurer cannot agree on a payment amount, the dispute goes to binding &ldquo;baseball-style&rdquo; arbitration. Each side submits a final offer, and the arbitrator selects one &mdash; no splitting the difference. Ground ambulance payments are set by a formula in the law instead.</li>
    <li><strong>No waivers:</strong> Providers may not ask you to sign away these protections. If you already overpaid, the provider must refund you within 30 business days or owe you 12% interest.</li>
</ul>

<div class="key-takeaway">
    <strong>Washington&rsquo;s BBPA covers ground ambulances.</strong> If you have a state-regulated plan and got a bill from an out-of-network ground ambulance, check it. For a covered ride, you owe only your in-network cost-sharing. <a href="/scan">Upload your ambulance bill to BillKarma</a> to check for balance billing violations and generate a dispute letter.
</div>

<h3>BBPA vs. federal No Surprises Act</h3>

<p>Since January 1, 2022, the federal No Surprises Act also protects patients from surprise bills. Both laws apply simultaneously in Washington, and patients receive the <strong>stronger of the two protections</strong> for any given situation. Here is how they compare:</p>

<table>
    <thead>
        <tr><th>Protection</th><th>WA BBPA (RCW 48.49)</th><th>Federal No Surprises Act</th></tr>
    </thead>
    <tbody>
        <tr><td>Emergency services</td><td>Covered &mdash; OON balance billing banned</td><td>Covered &mdash; OON balance billing banned</td></tr>
        <tr><td>Non-emergency OON at in-network facility</td><td>Covered &mdash; OON balance billing banned</td><td>Covered &mdash; OON balance billing banned</td></tr>
        <tr><td>Ground ambulance (emergency)</td><td><strong>Covered</strong> for state-regulated plans issued or renewed since January 1, 2025</td><td><strong>Not covered</strong></td></tr>
        <tr><td>Air ambulance</td><td>Covered &mdash; OON balance billing banned</td><td>Covered &mdash; OON balance billing banned</td></tr>
        <tr><td>Arbitration process</td><td>Baseball-style (single final offer selected)</td><td>Independent dispute resolution (IDR) via CMS</td></tr>
        <tr><td>Self-funded (ERISA) plans</td><td>Covered only if the plan chose to join</td><td><strong>Covered</strong></td></tr>
        <tr><td>Consent to waive protections</td><td>Not allowed</td><td>72-hour advance written notice + signed consent</td></tr>
        <tr><td>Enforcement agency</td><td>WA Office of the Insurance Commissioner (OIC)</td><td>CMS / HHS</td></tr>
    </tbody>
</table>

<p><em>In practice, Washington patients with state-regulated plans receive BBPA protections (including ground ambulance coverage). Patients with self-funded employer plans receive federal NSA protections. Both groups are shielded from most surprise bills.</em></p>

<h2 id="charity-care">2. WA Charity Care Act (RCW 70.170)</h2>

<p>Washington&rsquo;s Charity Care Act is one of the most protective hospital financial assistance laws in the country. Under RCW 70.170, <strong>every hospital in Washington</strong> &mdash; nonprofit and for-profit alike &mdash; must provide charity care to eligible patients. State law (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=70.170.060" target="_blank" rel="noopener">RCW 70.170.060</a>) sets the minimum income limits, and a hospital can be more generous.</p>

<p>Key provisions:</p>

<ul>
    <li><strong>Large hospitals and health systems:</strong> Free care up to 300% of the Federal Poverty Level (FPL). Then 75% off at 301&ndash;350% FPL and 50% off at 351&ndash;400% FPL.</li>
    <li><strong>All other hospitals:</strong> Free care up to 200% FPL. Then 75% off at 201&ndash;250% FPL and 50% off at 251&ndash;300% FPL.</li>
    <li><strong>Assets may count.</strong> A hospital can reduce the discounts, but not free care, based on your assets if its policy says so.</li>
    <li><strong>Applies to all hospitals.</strong> Unlike the federal IRS 501(r) rules that only cover nonprofit hospitals, Washington&rsquo;s Charity Care Act applies to every licensed hospital in the state.</li>
    <li><strong>Public reporting.</strong> Every Washington hospital must report its charity care amounts to the Department of Health annually. This data is publicly available, making it possible to compare hospitals&rsquo; charity care generosity.</li>
    <li><strong>Retroactive applications accepted.</strong> You can apply for charity care after receiving your bill &mdash; and even after making partial payments.</li>
    <li><strong>Decision before collections.</strong> If you cooperate with the application, the hospital cannot start collections until it decides (<a href="https://app.leg.wa.gov/WAC/default.aspx?cite=246-453-020" target="_blank" rel="noopener">WAC 246-453-020</a>). It must decide within 14 days and explain any denial.</li>
</ul>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>300% FPL (free care at large hospitals)</th><th>400% FPL (top of discounts at large hospitals)</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$15,650</td><td>$46,950</td><td>$62,600</td></tr>
        <tr><td>2 people</td><td>$21,150</td><td>$63,450</td><td>$84,600</td></tr>
        <tr><td>3 people</td><td>$26,650</td><td>$79,950</td><td>$106,600</td></tr>
        <tr><td>4 people</td><td>$32,150</td><td>$96,450</td><td>$128,600</td></tr>
        <tr><td>5 people</td><td>$37,650</td><td>$112,950</td><td>$150,600</td></tr>
    </tbody>
</table>

<p><em>Note: FPL figures are updated annually each February by HHS. The numbers above reflect the 2026 federal poverty guidelines. Confirm current thresholds at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a> before applying.</em></p>

<div class="key-takeaway">
    <strong>Ask which rule your hospital follows.</strong> At a large hospital or health system, a single person earning up to $46,950 or a family of four earning up to $96,450 qualifies for a <strong>100% write-off</strong>. At other hospitals the free care limit is 200% FPL. Check if you qualify using our <a href="/charity-care">charity care eligibility guide</a>, then look up your hospital&rsquo;s charity care record in our <a href="/hospitals/">hospital directory</a>.
</div>

{_embed(mode="markup", title="Compare your Washington hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare.", height="420")}

<h2 id="medical-debt">3. WA medical debt protections</h2>

<p>Washington provides a robust set of protections for patients facing medical debt, combining a strong Consumer Protection Act with protective garnishment rules and hospital-specific collection restrictions.</p>

<h3>Statute of limitations</h3>

<p>Creditors have <strong>6 years</strong> to sue on a written contract or an account debt (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=4.16.040" target="_blank" rel="noopener">RCW 4.16.040</a>). A late payment made within those 6 years <a href="https://app.leg.wa.gov/RCW/default.aspx?cite=4.16.270" target="_blank" rel="noopener">starts the clock over</a>. A payment made after the 6 years are up does not revive the debt. If you are sued on an old debt, answer the lawsuit and raise the time limit. For more details, see our <a href="/statute-of-limitations">statute of limitations guide</a>.</p>

<h3>Wage garnishment protections</h3>

<p>For consumer debt, which includes most medical bills, <a href="https://app.leg.wa.gov/RCW/default.aspx?cite=6.27.150" target="_blank" rel="noopener">RCW 6.27.150</a> protects the greater of <strong>80% of your disposable earnings</strong> or 35 times the state minimum wage. At the <a href="https://lni.wa.gov/workers-rights/wages/minimum-wage/" target="_blank" rel="noopener">2026 minimum wage</a> of $17.13, that means at least $599.55 a week is safe. It rises to $620.55 in 2027, when the wage goes to $17.73. A creditor needs a court judgment first.</p>

<h3>Credit reports</h3>

<p>Since July 27, 2025, hospitals, other health care providers and collection agencies in Washington <a href="https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bills/Session%20Laws/Senate/5480-S.SL.pdf" target="_blank" rel="noopener">may not report medical debt to credit bureaus</a> (SB 5480). A hospital&rsquo;s debt is void if the hospital breaks this rule.</p>

<h3>WA Consumer Protection Act (RCW 19.86)</h3>

<p>Washington&rsquo;s Consumer Protection Act is considered one of the strongest consumer protection statutes in the US. Unlike many states, WA&rsquo;s CPA does not require proof of intent to deceive &mdash; unfair or deceptive practices are sufficient. The Washington Attorney General has used the CPA aggressively to pursue hospitals and collections agencies engaged in improper billing and collections practices. Key CPA protections for medical debt:</p>

<ul>
    <li><strong>Deceptive billing practices are actionable.</strong> Billing for services not rendered, upcoding, and charging significantly more than disclosed are potential CPA violations.</li>
    <li><strong>Aggressive collection tactics are actionable.</strong> Threats, harassment, and collecting debts you do not owe violate the CPA.</li>
    <li><strong>Private right of action.</strong> Patients can sue under the CPA and recover actual damages, attorney fees and costs. A judge can also triple the damages, up to $25,000 (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=19.86.090" target="_blank" rel="noopener">RCW 19.86.090</a>).</li>
    <li><strong>AG enforcement.</strong> The Washington Attorney General&rsquo;s office actively investigates and sues medical providers engaged in unfair billing. Recent enforcement actions have resulted in multi-million-dollar settlements with hospitals and debt collection agencies.</li>
</ul>

<h3>Medical debt interest caps</h3>

<p>Washington limits interest on medical debt before a judgment to <strong>9% per year</strong> (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=19.52.010" target="_blank" rel="noopener">RCW 19.52.010</a>). Judgments on consumer debt are also capped at 9% (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=4.56.110" target="_blank" rel="noopener">RCW 4.56.110</a>). Some hospital payment plans may charge lower or zero interest &mdash; always negotiate this before agreeing to a plan.</p>

<h3>Limits on hospital collections</h3>

<p>Under WAC 246-453, Washington hospitals face specific restrictions on collections activity:</p>

<ul>
    <li>Hospitals must make reasonable efforts to determine whether a patient qualifies for charity care <strong>before</strong> pursuing collections.</li>
    <li>Hospitals must provide written notice of charity care availability and application instructions.</li>
    <li>If a patient applies for charity care, the hospital must suspend collection activity until the application is reviewed and a determination is made.</li>
</ul>

<h2 id="apple-health">4. Apple Health (WA Medicaid)</h2>

<p>Apple Health is Washington&rsquo;s Medicaid program, administered by the Washington Health Care Authority (HCA). It provides comprehensive health coverage to low-income residents and has some of the broadest eligibility criteria in the nation.</p>

<h3>Eligibility</h3>

<ul>
    <li><strong>Adults:</strong> Up to 138% FPL ($21,597 single / $44,367 family of four in 2026) under the ACA Medicaid expansion.</li>
    <li><strong>Children (Apple Health for Kids):</strong> Up to <a href="https://www.hca.wa.gov/assets/free-or-low-cost/22-315.pdf" target="_blank" rel="noopener">317% FPL</a>. Families at the higher end pay a small monthly premium.</li>
    <li><strong>Pregnant individuals:</strong> Up to 215% FPL, with coverage through 12 months postpartum.</li>
</ul>

<h3>Coverage regardless of immigration status</h3>

<p>Washington has state-funded coverage for some people who cannot get federal Medicaid because of immigration status:</p>

<ul>
    <li><strong>Apple Health for Kids:</strong> Covers children under 19 who meet the income limits, whatever their immigration status.</li>
    <li><strong><a href="https://www.hca.wa.gov/about-hca/programs-and-initiatives/apple-health-medicaid/apple-health-expansion" target="_blank" rel="noopener">Apple Health Expansion</a>:</strong> Covers some adults 19 and older. Enrollment is limited, and the program has reached its cap. Check the page for openings.</li>
</ul>

<h3>Retroactive coverage</h3>

<p>Apple Health can cover care you got in <a href="https://app.leg.wa.gov/WAC/default.aspx?cite=182-504-0005" target="_blank" rel="noopener">the 3 months before</a> the month you apply, if you would have qualified then. <strong>For applications made on or after January 1, 2027, a <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">federal law</a> cuts this to 1 month for adults in the expansion group (most adults under 65) and 2 months for others.</strong> Apply as soon as you can, and ask for retroactive coverage.</p>

<h3>Impact on hospital billing</h3>

<p>If you qualify for Apple Health, your hospital bill should be covered at Medicaid rates, which are significantly lower than commercial rates. Hospitals cannot bill Apple Health patients for the difference between their chargemaster price and the Medicaid reimbursement rate. If you receive a bill for a service that should be covered by Apple Health, contact HCA directly at 1-800-562-3022.</p>

<h2 id="pricing-transparency">5. WA hospital pricing and transparency</h2>

<p>Washington has invested in hospital pricing transparency through several state-specific initiatives that go beyond the federal requirements.</p>

<h3>WA Health Care Authority cost data</h3>

<p>The Washington Health Care Authority (HCA) publishes claims data, provider reimbursement rates, and cost benchmarks that patients and researchers can access. This data covers both Apple Health (Medicaid) and state employee plans, providing a baseline for what the state considers a fair price for medical services.</p>

<h3>Hospital discharge data (CHARS)</h3>

<p>The Washington State Department of Health collects <a href="https://doh.wa.gov/data-and-statistical-reports/healthcare-washington/hospital-and-patient-data/hospital-discharge-data-chars" target="_blank" rel="noopener">hospital discharge records</a> in a system called CHARS. Hospitals also report their finances and charity care to the department. You can use the charity care reports to see how much free care your hospital gives.</p>

<h3>Federal price transparency compliance</h3>

<p>Under the federal Hospital Price Transparency Rule (effective 2021), all Washington hospitals must publish machine-readable files containing their negotiated rates with every insurer. Compliance among Washington hospitals has been uneven &mdash; CMS enforcement has increased, but many hospitals still publish incomplete or difficult-to-use files. BillKarma&rsquo;s <a href="/hospitals/">hospital directory</a> makes this data accessible by comparing each hospital&rsquo;s charges to Medicare benchmarks for common procedures.</p>

<h2 id="insurance-protections">6. WA insurance protections</h2>

<p>Washington&rsquo;s Office of the Insurance Commissioner (OIC) provides strong regulatory oversight of health insurance plans sold in the state.</p>

<h3>Office of the Insurance Commissioner (OIC)</h3>

<p>The OIC is Washington&rsquo;s primary insurance regulator. It has enforcement authority over all state-regulated health plans (individual, small group, and large group plans). The OIC can:</p>

<ul>
    <li>Investigate billing complaints and order refunds</li>
    <li>Enforce the BBPA against insurers and providers</li>
    <li>Review and approve health insurance rate increases</li>
    <li>Mandate corrective actions for insurers that violate state law</li>
</ul>

<h3>External review</h3>

<p>Washington law gives patients the right to an <strong>independent external review</strong> of any insurance claim denial. If your insurer denies, cuts or ends coverage, you can ask for a review by an independent review organization (IRO). The insurer must carry out the IRO&rsquo;s decision (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=48.43.535" target="_blank" rel="noopener">RCW 48.43.535</a>). To request an external review, file through the OIC at <a href="https://www.insurance.wa.gov/" target="_blank" rel="noopener">insurance.wa.gov</a> or call 1-800-562-6900.</p>

<h3>Network adequacy</h3>

<p>State rules require health plans to keep adequate provider networks. If your plan lacks the right in-network provider, it must arrange the care at <a href="https://app.leg.wa.gov/WAC/default.aspx?cite=284-170-200" target="_blank" rel="noopener">no greater cost to you</a> than in-network care. This is an important protection for patients in rural areas of Washington.</p>

<h3>Marketplace coverage</h3>

<p>Washington runs its own marketplace, Washington Healthplanfinder (wahealthplanfinder.org), which offers subsidized marketplace plans and automatic enrollment pathways for Apple Health. Open enrollment for 2026 plans ran from November 1, 2025, through January 15, 2026, with special enrollment periods available for qualifying life events.</p>

<h2 id="how-to-dispute">7. How to dispute a WA hospital bill</h2>

<h3>Step 1: Request an itemized bill</h3>

<p>Contact the hospital billing department and request a full itemized statement with CPT codes, revenue codes, quantities, and unit prices for every charge. A collection agency must give you an itemized statement of a medical debt, free, if you ask (<a href="https://app.leg.wa.gov/RCW/default.aspx?cite=19.16.250" target="_blank" rel="noopener">RCW 19.16.250</a>). Put the request in writing (email is fine) so you have a dated record.</p>

<h3>Step 2: Compare charges to Medicare rates</h3>

<p>Look up each CPT code on your bill using our <a href="/calculator">free calculator</a>. If any charge exceeds 3&ndash;5&times; the Medicare rate, that is a significant red flag and strong basis for a dispute.</p>

<h3>Step 3: Check for BBPA violations</h3>

<p>Review each provider on your bill. If any out-of-network provider treated you at an in-network facility or during an emergency, the balance bill is likely illegal under the BBPA. <a href="/scan">Upload your bill to BillKarma</a> to automatically detect BBPA and No Surprises Act violations.</p>

<h3>Step 4: Apply for charity care</h3>

<p>If your household income is below 400% FPL, request a charity care application from the hospital. Under RCW 70.170, they must provide one. Submit the application with proof of income (pay stubs, tax return, or a signed affidavit). The hospital must suspend collections while your application is pending. For more details, see our <a href="/charity-care">charity care guide</a>.</p>

<h3>Step 5: File a written dispute</h3>

<p>Send a formal dispute letter to the hospital billing department by certified mail. Include your account number, dates of service, the specific line items you dispute, the reason for each dispute, and supporting documentation (Medicare rate comparisons, medical records, EOB from your insurer).</p>

<h3>Step 6: Escalate to regulators if needed</h3>

<ul>
    <li><strong>Surprise billing / insurance disputes:</strong> File a complaint with the <a href="https://www.insurance.wa.gov/file-complaint-or-check-your-complaint-status" target="_blank" rel="noopener">WA Office of the Insurance Commissioner</a> (1-800-562-6900).</li>
    <li><strong>Unfair billing practices:</strong> File a complaint with the <a href="https://www.atg.wa.gov/file-complaint" target="_blank" rel="noopener">WA Attorney General&rsquo;s Consumer Protection Division</a> (1-800-551-4636).</li>
    <li><strong>Charity care denial:</strong> Contact the <a href="https://doh.wa.gov/data-and-statistical-reports/healthcare-washington/hospital-and-patient-data/hospital-financial-data" target="_blank" rel="noopener">WA Department of Health</a> hospital financial data program.</li>
    <li><strong>Federal No Surprises Act violations:</strong> File with the <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS No Surprises Help Desk</a> (1-800-985-3059).</li>
</ul>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study 1: $7,400 ER anesthesiology balance bill eliminated via BBPA arbitration &mdash; Seattle</h3>
    <p><strong>Situation:</strong> A Seattle patient underwent emergency surgery for a ruptured appendix at an in-network hospital. The surgeon and facility were in-network, but the anesthesiologist was out-of-network. The patient received a $9,200 anesthesiology bill, of which insurance paid $1,800, leaving a $7,400 balance bill.</p>
    <p><strong>Action:</strong> The patient filed a complaint with the WA OIC, citing the Balance Billing Protection Act. Because the anesthesiologist provided services at an in-network facility during an emergency, the BBPA prohibited any balance billing. The dispute went to baseball-style arbitration: the insurer offered $3,400 (the median in-network rate) and the anesthesiologist&rsquo;s group submitted $6,100. The arbitrator selected the insurer&rsquo;s offer of $3,400 as the more reasonable amount.</p>
    <p><strong>Result:</strong> The patient&rsquo;s liability was capped at their in-network copay of $250. The $7,400 balance bill was eliminated entirely. The anesthesiologist&rsquo;s group received $3,400 total from the insurer (an additional $1,600 beyond the initial payment).</p>
    <p><strong>Savings: $7,150.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 2: $32,000 hospital bill written off under charity care at Providence &mdash; Spokane</h3>
    <p><strong>Situation:</strong> A single mother in Spokane was hospitalized for 4 days with pneumonia. She was uninsured at the time and received a $32,000 bill from Providence Sacred Heart Medical Center. Her annual household income was $41,000 (family of 2), which placed her at approximately 194% of FPL &mdash; well below the 300% FPL threshold for free charity care in Washington.</p>
    <p><strong>Action:</strong> The patient contacted Providence&rsquo;s financial counseling department and submitted a charity care application with her two most recent pay stubs and a signed income affidavit. Providence confirmed her eligibility within 3 weeks.</p>
    <p><strong>Result:</strong> The entire $32,000 bill was written off as charity care under RCW 70.170. Providence also retroactively applied charity care to a $1,800 outpatient radiology bill from 6 weeks prior. The patient owed $0.</p>
    <p><strong>Savings: $33,800.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 3: Apple Health retroactive coverage saved $14,500 after ER visit &mdash; Tacoma</h3>
    <p><strong>Situation:</strong> A 24-year-old Tacoma resident visited the ER for severe abdominal pain and was admitted for 2 days. He had no insurance at the time and received a combined bill of $14,500 from the hospital and treating physicians. His annual income was $19,000, putting him below the Apple Health eligibility threshold of 138% FPL.</p>
    <p><strong>Action:</strong> A hospital social worker helped him apply for Apple Health within a week of discharge. Because Apple Health can cover care from before an application, his ER visit and hospitalization (which occurred within that window) were eligible for coverage.</p>
    <p><strong>Result:</strong> Apple Health approved his application and covered the hospitalization retroactively at Medicaid rates. The hospital accepted the Medicaid reimbursement as payment in full. The patient&rsquo;s out-of-pocket cost was $0.</p>
    <p><strong>Savings: $14,500.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does Washington&rsquo;s Balance Billing Protection Act cover ground ambulance bills?</h3>
        <p>Yes, for many plans. Since January 1, 2025, state-regulated health plans that are issued or renewed fall under RCW 48.49.200. An out-of-network ground ambulance cannot balance bill you for a covered service. You owe only your in-network cost-sharing. The law sets what the insurer pays the ambulance, so you stay out of it. Self-funded employer plans are covered only if the plan chose to join. The federal No Surprises Act does not cover ground ambulances.</p>
    </div>

    <div class="faq-item">
        <h3>What is the income limit for free charity care at Washington hospitals?</h3>
        <p>It depends on the hospital. Under RCW 70.170.060, large hospitals and health systems must give free care up to 300% of the Federal Poverty Level (FPL), about $46,950 for a single person or $96,450 for a family of four in 2026. They must give discounts up to 400% FPL. All other hospitals must give free care up to 200% FPL and discounts up to 300% FPL. The rule covers insured patients too, for the part they owe. You can apply after you get the bill.</p>
    </div>

    <div class="faq-item">
        <h3>What is Washington&rsquo;s statute of limitations on medical debt?</h3>
        <p>Washington has a 6-year statute of limitations on written contracts and account debts (RCW 4.16.040). If you make a late payment within the 6 years, the clock starts over. A payment made after the 6 years are up does not bring the debt back (RCW 4.16.270). If you are sued, you must answer and raise the time limit. Washington also protects at least 80% of your take-home pay from garnishment for consumer debt.</p>
    </div>

    <div class="faq-item">
        <h3>How do I file a complaint about a surprise medical bill in Washington?</h3>
        <p>For insurance-related surprise billing disputes, file a complaint with the <a href="https://www.insurance.wa.gov/file-complaint-or-check-your-complaint-status" target="_blank" rel="noopener">Washington Office of the Insurance Commissioner (OIC)</a> at 1-800-562-6900. The OIC has enforcement authority and can order refunds. For broader billing abuses, contact the <a href="https://www.atg.wa.gov/file-complaint" target="_blank" rel="noopener">WA Attorney General&rsquo;s Consumer Protection Division</a> at 1-800-551-4636. For federal No Surprises Act violations, file with CMS at 1-800-985-3059.</p>
    </div>

    <div class="faq-item">
        <h3>Does Washington&rsquo;s BBPA apply if I have a self-funded employer health plan?</h3>
        <p>Only if your plan chose to join. The BBPA covers state-regulated health plans. A self-funded employer plan can elect to take part (RCW 48.49.130), so ask your plan or HR office. If it did not join, the federal No Surprises Act still protects you from most surprise bills, but not from ground ambulance bills. File complaints about those plans with CMS at 1-800-985-3059.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://app.leg.wa.gov/billsummary?BillNumber=1065&Year=2019&Initiative=false" target="_blank" rel="noopener">Washington HB 1065 (2019): Charges for Out-of-Network Health Care Services</a></li>
    <li><a href="https://app.leg.wa.gov/RCW/default.aspx?cite=48.49.020" target="_blank" rel="noopener">RCW 48.49.020: Balance Billing Prohibited</a></li>
    <li><a href="https://app.leg.wa.gov/RCW/default.aspx?cite=48.49.200" target="_blank" rel="noopener">RCW 48.49.200: Ground Ambulance Services</a></li>
    <li><a href="https://app.leg.wa.gov/RCW/default.aspx?cite=70.170.060" target="_blank" rel="noopener">RCW 70.170.060: Charity Care Income Limits</a></li>
    <li><a href="https://app.leg.wa.gov/RCW/default.aspx?cite=19.52.010" target="_blank" rel="noopener">RCW 19.52.010: Interest on Medical Debt</a></li>
    <li><a href="https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bills/Session%20Laws/Senate/5480-S.SL.pdf" target="_blank" rel="noopener">SB 5480 (2025): Medical Debt and Credit Reports</a></li>
    <li><a href="https://app.leg.wa.gov/WAC/default.aspx?cite=182-504-0005" target="_blank" rel="noopener">WAC 182-504-0005: Apple Health Retroactive Coverage</a></li>
    <li><a href="https://app.leg.wa.gov/RCW/default.aspx?cite=70.170" target="_blank" rel="noopener">RCW 70.170: Washington Charity Care Act</a></li>
    <li><a href="https://app.leg.wa.gov/RCW/default.aspx?cite=19.86" target="_blank" rel="noopener">RCW 19.86: Washington Consumer Protection Act</a></li>
    <li><a href="https://app.leg.wa.gov/RCW/default.aspx?cite=6.27.150" target="_blank" rel="noopener">RCW 6.27.150: Wage Garnishment Exemptions</a></li>
    <li><a href="https://www.insurance.wa.gov/" target="_blank" rel="noopener">Washington Office of the Insurance Commissioner</a></li>
    <li><a href="https://www.insurance.wa.gov/file-complaint-or-check-your-complaint-status" target="_blank" rel="noopener">WA OIC: File a Complaint</a></li>
    <li><a href="https://www.hca.wa.gov/free-or-low-cost-health-care/apple-health-medicaid-coverage" target="_blank" rel="noopener">Washington Health Care Authority: Apple Health (Medicaid)</a></li>
    <li><a href="https://doh.wa.gov/data-and-statistical-reports/healthcare-washington/hospital-and-patient-data/hospital-financial-data" target="_blank" rel="noopener">WA Department of Health: Hospital Financial Data and Charity Care Reports</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://www.atg.wa.gov/consumer-protection" target="_blank" rel="noopener">WA Attorney General: Consumer Protection Division</a></li>
</ul>
""",
})
