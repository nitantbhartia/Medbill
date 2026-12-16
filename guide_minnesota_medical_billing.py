"""Guide: Minnesota Medical Billing Laws."""

from guides import register, _embed

register("minnesota-medical-billing-laws", {
    "title": "Minnesota Medical Billing Laws: Surprise Billing",
    "meta_description": "Minnesota bans surprise bills (62Q.556), makes hospitals screen for charity care, and keeps medical debt off credit reports. Learn how to use these rules.",
    "published": "2026-02-28",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "Does Minnesota have its own surprise billing law separate from the federal No Surprises Act?",
            "a": "Yes. Minnesota passed 62Q.556 in 2017, before the federal No Surprises Act, and updated it in 2023 to match the federal law. It bans balance billing for emergency care and for out-of-network providers at in-network hospitals and surgical centers, unless you gave proper written consent under the federal rules. You owe only in-network cost-sharing. If the insurer and provider disagree on payment, either one can use the federal independent dispute resolution (IDR) process. The state Commerce and Health commissioners enforce the Minnesota law. The federal law also covers self-funded employer plans.",
        },
        {
            "q": "What is MinnesotaCare and who qualifies?",
            "a": "MinnesotaCare is Minnesota's public health insurance program for residents who earn too much to qualify for Medical Assistance (Medicaid) but cannot afford private insurance. In 2026, single adults earning up to approximately 200% FPL ($31,200) and families earning up to 200% FPL for their household size are eligible. MinnesotaCare covers doctor visits, hospital stays, prescriptions, mental health services, dental care, and preventive care. Premiums are income-based and range from $0 to roughly $80 per month. Apply through MNsure, Minnesota's health insurance marketplace, at mnsure.org or by calling 651-539-2099.",
        },
        {
            "q": "What is Minnesota's statute of limitations on medical debt?",
            "a": "A collector has 6 years to sue on most medical debt under Minnesota Statutes 541.05 and 541.053. Once the 6 years have passed, a payment or a promise to pay, spoken or written, does not bring a consumer debt back to life. If you are sued on an old debt, answer the lawsuit and raise the time limit as a defense. Check the original service date and last payment date first.",
        },
        {
            "q": "Are Minnesota hospitals required to provide charity care or financial assistance?",
            "a": "Minnesota law (144.587) requires hospitals to screen uninsured patients for charity care and help them apply. The hospital cannot send the bill to collections until that is done. The law does not set an income limit for free care. Another law (144.589) limits what hospitals can charge for uninsured care if your household income is under $125,000. Nonprofit hospitals must also follow IRS Section 501(r), which requires a written Financial Assistance Policy and a 240-day application window. Major Minnesota systems like Hennepin Healthcare offer charity care up to 300% FPL, and Mayo Clinic Health System extends financial assistance on a sliding scale. The Minnesota Attorney General can enforce the $125,000 charge limit.",
        },
        {
            "q": "How do I file an insurance complaint in Minnesota?",
            "a": "For state-regulated insurance plans (individual, small group, MinnesotaCare-related), file a complaint with the Minnesota Department of Commerce at mn.gov/commerce or call 651-539-1500. HMOs are regulated by the Minnesota Department of Health, so HMO members should contact that agency. For self-funded employer plans regulated under federal ERISA, file with the U.S. Department of Labor. Minnesota law gives you the right to an external review of insurance denials through an independent review organization. Send the request to the Commerce or Health Department, depending on which one regulates your plan.",
        },
    ],
    "body": f"""
<p class="lead">Minnesota passed its own surprise billing law, Statute 62Q.556, in 2017, years before the federal No Surprises Act. Combined with MinnesotaCare (one of the nation&rsquo;s few state-level public option programs), required charity care screening, a ban on medical debt in credit reports, and a 6-year time limit on lawsuits, Minnesota patients have meaningful tools to fight unfair hospital bills. Here is how to use Minnesota&rsquo;s laws to protect yourself.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">Minnesota surprise billing protections (MN Statute 62Q.556)</a></li>
        <li><a href="#minnesotacare">MinnesotaCare and Medical Assistance (Medicaid)</a></li>
        <li><a href="#charity-care">Minnesota hospital charity care</a></li>
        <li><a href="#medical-debt">Minnesota medical debt protections</a></li>
        <li><a href="#pricing-transparency">Hospital pricing and cost transparency in MN</a></li>
        <li><a href="#insurance-complaints">Minnesota insurance complaint process</a></li>
        <li><a href="#dispute-steps">How to dispute a Minnesota hospital bill</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. Minnesota surprise billing protections (MN Statute 62Q.556)</h2>

<p>Minnesota was among the first states to enact comprehensive surprise billing protections. <strong><a href="https://www.revisor.mn.gov/statutes/cite/62Q.556" target="_blank" rel="noopener">Minn. Stat. 62Q.556</a></strong> was passed in 2017 and updated in 2023 to match the federal No Surprises Act. It prohibits balance billing in two key scenarios:</p>

<ul>
    <li><strong>Emergency services</strong> &mdash; When you receive emergency care at any hospital or freestanding emergency department, you owe only your in-network cost-sharing amount, regardless of whether the facility or any treating provider is out of network. The provider and insurer must resolve payment between themselves.</li>
    <li><strong>Non-emergency services at in-network facilities</strong> &mdash; When you receive care at an in-network hospital or surgical center and an out-of-network provider (such as an anesthesiologist, radiologist, or assistant surgeon) treats you without your written consent under the federal rules, you owe only in-network cost-sharing. The provider cannot balance bill you for the difference.</li>
</ul>

<p><strong>How 62Q.556 interacts with the federal No Surprises Act (NSA):</strong></p>

<table>
    <thead>
        <tr><th>Protection</th><th>MN Statute 62Q.556 (2017, updated 2023)</th><th>Federal No Surprises Act (2022)</th></tr>
    </thead>
    <tbody>
        <tr><td>Applies to</td><td>Health plans regulated by Minnesota</td><td>Most private plans, including self-funded employer plans</td></tr>
        <tr><td>Emergency balance billing ban</td><td>Yes &mdash; patient owes in-network cost-sharing only</td><td>Yes &mdash; patient owes in-network cost-sharing only</td></tr>
        <tr><td>Non-emergency at in-network facility</td><td>Yes &mdash; patient protected unless given proper notice and consent</td><td>Yes &mdash; patient protected unless given proper notice and consent</td></tr>
        <tr><td>Dispute resolution</td><td>Either side can use the federal IDR process</td><td>Federal Independent Dispute Resolution (IDR) process</td></tr>
        <tr><td>Enforcement</td><td>MN commissioners of Commerce and Health</td><td>CMS, state regulators for state-regulated plans</td></tr>
    </tbody>
</table>

<p>In practice, if your insurance is a state-regulated plan purchased through MNsure or directly from a Minnesota insurer, Statute 62Q.556 applies. If your employer self-funds its health plan (common at large employers), the federal NSA governs surprise billing disputes. In either case, you should never pay a balance bill for emergency services or for an out-of-network provider you did not choose at an in-network facility.</p>

<div class="key-takeaway">
    <strong>Received a surprise bill from a Minnesota hospital?</strong> Check whether your plan is state-regulated or self-funded &mdash; that determines which law protects you. Either way, you are not responsible for the balance beyond your in-network cost-sharing. <a href="/scan">Upload your bill to BillKarma</a> to identify surprise billing violations and generate a dispute letter citing the correct statute.
</div>

<h2 id="minnesotacare">2. MinnesotaCare and Medical Assistance (Medicaid)</h2>

<p>Minnesota offers two major public insurance programs that reduce out-of-pocket exposure for lower-income residents:</p>

<p><strong>Medical Assistance (MA)</strong> is Minnesota&rsquo;s Medicaid program. Under the ACA expansion, Minnesota extended MA eligibility to adults earning up to 138% FPL. MA covers hospital care, doctor visits, prescriptions, mental health, dental, vision, and long-term care with minimal or no cost-sharing.</p>

<p><strong>MinnesotaCare</strong> fills the gap between Medicaid and private insurance. It covers residents earning between 138% and 200% FPL who do not have access to affordable employer-sponsored coverage. MinnesotaCare is often described as a &ldquo;public option&rdquo; &mdash; it is state-subsidized insurance with income-based premiums ranging from $0 to approximately $80 per month.</p>

<table>
    <thead>
        <tr><th>Program</th><th>Income Limit (Single Adult, 2026)</th><th>Income Limit (Family of 4, 2026)</th><th>Monthly Premium</th><th>Coverage</th></tr>
    </thead>
    <tbody>
        <tr><td>Medical Assistance (Medicaid)</td><td>Up to $21,597 (138% FPL)</td><td>Up to $44,568 (138% FPL)</td><td>$0</td><td>Comprehensive: hospital, physician, Rx, dental, vision, mental health, long-term care</td></tr>
        <tr><td>MinnesotaCare</td><td>$21,598&ndash;$31,200 (138%&ndash;200% FPL)</td><td>$44,569&ndash;$64,400 (138%&ndash;200% FPL)</td><td>$0&ndash;$80 (income-based)</td><td>Comprehensive: hospital, physician, Rx, dental, mental health, preventive</td></tr>
        <tr><td>MNsure Marketplace (with subsidies)</td><td>$31,201&ndash;$62,400 (200%&ndash;400% FPL)</td><td>$64,401&ndash;$128,800 (200%&ndash;400% FPL)</td><td>Varies (premium tax credits available)</td><td>Depends on plan selected; all ACA essential health benefits covered</td></tr>
    </tbody>
</table>

<p><strong>How to apply:</strong> Apply for both MA and MinnesotaCare through <strong>MNsure</strong> at <a href="https://www.mnsure.org" target="_blank" rel="noopener">mnsure.org</a> or by calling 651-539-2099. MNsure will automatically determine which program you qualify for based on your income. You can apply year-round for MA and MinnesotaCare &mdash; there is no open enrollment restriction for these programs.</p>

<p>If you already have a hospital bill and were uninsured at the time of service, apply for MA. It can go back <a href="https://hcopub.dhs.state.mn.us/epm/1_2_5.htm" target="_blank" rel="noopener">up to 3 months before the month you apply</a> if you would have been eligible then. MinnesotaCare does not go back. It starts the first day of the month after you are approved and pay your first premium (<a href="https://www.revisor.mn.gov/statutes/cite/256L.05" target="_blank" rel="noopener">Minn. Stat. 256L.05</a>).</p>

<h2 id="charity-care">3. Minnesota hospital charity care</h2>

<p>Minnesota does not set an income limit for free care, but it has strong rules on how hospitals must handle patients who cannot pay:</p>

<ul>
    <li><strong>Screening:</strong> Hospitals must check whether uninsured patients may qualify for charity care or public coverage, and help them apply (<a href="https://www.revisor.mn.gov/statutes/cite/144.587" target="_blank" rel="noopener">Minn. Stat. 144.587</a>). They cannot send the bill to collections until charity care is decided.</li>
    <li><strong>Charge limit:</strong> If your household income is under $125,000, a hospital cannot charge you more for uninsured care than the lowest total it would get from a private insurer (<a href="https://www.revisor.mn.gov/statutes/cite/144.589" target="_blank" rel="noopener">Minn. Stat. 144.589</a>).</li>
    <li><strong>Lawsuits:</strong> Before suing or using collections, the hospital must have an expert review the account and sign a statement (<a href="https://www.revisor.mn.gov/statutes/cite/144.588" target="_blank" rel="noopener">Minn. Stat. 144.588</a>).</li>
    <li><strong>No denial of care:</strong> A provider cannot refuse medically necessary care because of unpaid medical debt (<a href="https://www.revisor.mn.gov/statutes/cite/62J.807" target="_blank" rel="noopener">Minn. Stat. 62J.807</a>).</li>
</ul>

<p><strong>IRS Section 501(r)</strong> applies to all nonprofit Minnesota hospitals and requires:</p>

<ul>
    <li>A publicly posted written <strong>Financial Assistance Policy (FAP)</strong></li>
    <li>Charges to qualifying patients limited to <strong>amounts generally billed (AGB)</strong> to insured patients</li>
    <li>Acceptance of financial assistance applications for at least <strong>240 days</strong> after the first billing statement</li>
    <li>No extraordinary collection actions (lawsuits, liens, garnishment, credit reporting) without first notifying patients of financial assistance availability</li>
</ul>

<p><strong>Minnesota Attorney General oversight:</strong> The AG can enforce the $125,000 charge limit. The AG can also supervise and investigate nonprofit corporations, which include many hospitals (<a href="https://www.revisor.mn.gov/statutes/cite/317A.813" target="_blank" rel="noopener">Minn. Stat. 317A.813</a>).</p>

<p><strong>Major Minnesota hospital financial assistance programs:</strong></p>

<ul>
    <li><strong>Hennepin Healthcare</strong> (Minneapolis) &mdash; Offers charity care up to 300% FPL with full write-off below 200% FPL and sliding-scale discounts from 200% to 300% FPL. As a public safety-net hospital, Hennepin Healthcare provides more uncompensated care than any other Minnesota hospital.</li>
    <li><strong>Mayo Clinic Health System</strong> (Rochester and affiliates) &mdash; Financial assistance on a sliding scale for patients demonstrating inability to pay. Mayo&rsquo;s published FAP covers patients up to 400% FPL depending on the specific facility and financial circumstances.</li>
    <li><strong>Allina Health</strong> (Abbott Northwestern, United Hospital, others) &mdash; Financial assistance up to 300% FPL with full write-off for patients below 200% FPL.</li>
    <li><strong>M Health Fairview</strong> (University of Minnesota Medical Center) &mdash; Offers financial assistance up to 300% FPL on a sliding scale.</li>
</ul>

{_embed(mode="markup", title="How does your Minnesota hospital bill compare to Medicare?", subtitle="Enter a CPT code and amount from your bill to see the Medicare benchmark.")}

<p>Apply for <a href="/charity-care">hospital financial assistance</a> as soon as you receive a bill you cannot afford. You have at least 240 days from the first billing statement, but applying early prevents the account from being referred to collections.</p>

<h2 id="medical-debt">4. Minnesota medical debt protections</h2>

<p>Minnesota provides several layers of protection for patients facing medical debt:</p>

<p><strong>6-year statute of limitations:</strong> The time limit to sue on most medical debt is 6 years (<a href="https://www.revisor.mn.gov/statutes/cite/541.05" target="_blank" rel="noopener">Minn. Stat. 541.05</a> and <a href="https://www.revisor.mn.gov/statutes/cite/541.053" target="_blank" rel="noopener">Minn. Stat. 541.053</a>). After 6 years, a payment or promise does not revive a consumer debt. If you are sued, raise the time limit as a defense. Check our <a href="/statute-of-limitations">statute of limitations guide</a> for a detailed breakdown.</p>

<p><strong>Medical debt collection rules (chapter 332C):</strong> This 2024 law covers people and companies that collect medical debt, including:</p>

<ul>
    <li>A ban on reporting medical debt to credit bureaus (<a href="https://www.revisor.mn.gov/statutes/cite/332C.03" target="_blank" rel="noopener">Minn. Stat. 332C.03</a>)</li>
    <li>A list of banned collection practices, such as some threats of lawsuits or wage garnishment (<a href="https://www.revisor.mn.gov/statutes/cite/332C.02" target="_blank" rel="noopener">Minn. Stat. 332C.02</a>)</li>
    <li>No interest or fees unless your agreement or the law allows them</li>
    <li>Attorney fees for you if you win a lawsuit over medical debt (<a href="https://www.revisor.mn.gov/statutes/cite/332C.04" target="_blank" rel="noopener">Minn. Stat. 332C.04</a>)</li>
    <li>Enforcement by the Attorney General, and the right to seek damages (<a href="https://www.revisor.mn.gov/statutes/cite/332C.05" target="_blank" rel="noopener">Minn. Stat. 332C.05</a>)</li>
</ul>

<p><strong>Interest rate restrictions:</strong> On a court judgment of $50,000 or less, interest is the one-year Treasury yield or 4%, whichever is greater. On larger judgments it is 10% a year (<a href="https://www.revisor.mn.gov/statutes/cite/549.09" target="_blank" rel="noopener">Minn. Stat. 549.09</a>).</p>

<p><strong>Wage garnishment limits:</strong> Minnesota protects more pay than federal law. The cap is 10%, 15% or 25% of disposable earnings, depending on your weekly income. A creditor also cannot take pay below 40 times the minimum wage per week, using the higher of the state or federal wage (<a href="https://www.revisor.mn.gov/statutes/cite/571.922" target="_blank" rel="noopener">Minn. Stat. 571.922</a>). The homestead exemption protects up to $540,000 in your home, or $1,350,000 for a farm (<a href="https://www.revisor.mn.gov/statutes/cite/510.02" target="_blank" rel="noopener">Minn. Stat. 510.02</a>). These amounts change from time to time.</p>

<div class="key-takeaway">
    <strong>Contacted by a collector about Minnesota medical debt?</strong> Verify the original service date and last payment date before taking any action. Use our <a href="/calculator">free calculator</a> to check whether the original charges were accurate &mdash; inflated charges are grounds for dispute even while evaluating the statute of limitations defense.
</div>

<h2 id="pricing-transparency">5. Hospital pricing and cost transparency in MN</h2>

<p>Minnesota collects hospital cost data through the <strong><a href="https://www.health.state.mn.us/data/economics/hccis/index.html" target="_blank" rel="noopener">Health Care Cost Information System</a></strong>, set up in 1984.</p>

<p><strong>MN All-Payer Claims Database (APCD):</strong> A 2008 law led to the <a href="https://www.health.state.mn.us/data/apcd/index.html" target="_blank" rel="noopener">APCD</a>, a statewide database of health claims with names removed. It is mostly a research tool, not a way to look up your own bill.</p>

<p><strong>Hospital charge website:</strong> State law (<a href="https://www.revisor.mn.gov/statutes/cite/62J.82" target="_blank" rel="noopener">Minn. Stat. 62J.82</a>) tells the Minnesota Hospital Association to run a free website with average charges at each hospital. It covers the 50 most common inpatient diagnosis groups and the 25 most common outpatient surgeries.</p>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<p>Under the federal <strong>Hospital Price Transparency Rule</strong> (effective January 2021), all Minnesota hospitals must publish machine-readable files containing negotiated rates for all services. CMS can impose penalties of up to $5,500 per day for noncompliance. Check your hospital&rsquo;s pricing at <a href="/hospitals/">BillKarma&rsquo;s hospital directory</a> for markup comparisons and transparency compliance grades.</p>

<h2 id="insurance-complaints">6. Minnesota insurance complaint process</h2>

<p>The path for filing an insurance complaint in Minnesota depends on the type of plan:</p>

<p><strong>State-regulated plans (individual, small group, MNsure marketplace, MinnesotaCare):</strong></p>

<ol>
    <li><strong>File a complaint with the Minnesota Department of Commerce</strong> at <a href="https://mn.gov/commerce" target="_blank" rel="noopener">mn.gov/commerce</a> or call 651-539-1500. The Commerce Department regulates health insurers. If your plan is an HMO, contact the Minnesota Department of Health instead.</li>
    <li><strong>Request an external review</strong> if your claim was denied for medical necessity or clinical reasons. You have 6 months after the denial to ask for an independent review under <a href="https://www.revisor.mn.gov/statutes/cite/62Q.73" target="_blank" rel="noopener">Minn. Stat. 62Q.73</a>. The decision binds the health plan but not you. This law does not cover Medical Assistance or MinnesotaCare, which have their own appeals.</li>
    <li><strong>Escalate to the Attorney General</strong> if you believe the insurer engaged in deceptive or unfair practices. The AG&rsquo;s consumer protection division investigates patterns of wrongful denials.</li>
</ol>

<p><strong>Self-funded employer plans (ERISA-governed):</strong></p>

<ol>
    <li><strong>File an internal appeal</strong> with your plan administrator. ERISA requires at least one level of internal appeal with a response within 30 days (standard) or 72 hours (urgent).</li>
    <li><strong>File an external review</strong> under the ACA&rsquo;s external review provisions, which apply to most self-funded plans.</li>
    <li><strong>File a complaint with the U.S. Department of Labor</strong> Employee Benefits Security Administration if the plan fails to follow ERISA appeal procedures.</li>
</ol>

<p><strong>HMO vs. PPO complaint paths:</strong> In Minnesota, the commissioner of health regulates HMOs under the HMO law (<a href="https://www.revisor.mn.gov/statutes/cite/62D.02" target="_blank" rel="noopener">Minn. Stat. 62D.02</a>). Other insurers, including most PPO plans, are regulated by Commerce. Check your insurance card or call your plan to find out which type you have, then file with that agency.</p>

<h2 id="dispute-steps">7. How to dispute a Minnesota hospital bill</h2>

<p>Follow these steps to dispute a hospital bill using Minnesota-specific agencies and resources:</p>

<ol>
    <li><strong>Request an itemized bill.</strong> Minnesota hospitals must give you a free itemized bill within 30 days after you are discharged (<a href="https://www.revisor.mn.gov/statutes/cite/144.591" target="_blank" rel="noopener">Minn. Stat. 144.591</a>). This law does not cover some patients, such as those on Medicare or Medical Assistance. Do not accept a summary statement. Review every line item, CPT code, and revenue code.</li>
    <li><strong>Request the Explanation of Benefits (EOB).</strong> If insured, get the EOB from your insurer for the same date of service. Compare the hospital&rsquo;s charges against the insurer&rsquo;s allowed amounts and your cost-sharing obligations.</li>
    <li><strong>Check for common billing errors.</strong> <a href="/scan">Upload your bill to BillKarma</a> to automatically flag duplicate charges, unbundled services, upcoded E&amp;M levels, and charges exceeding Medicare benchmarks.</li>
    <li><strong>Apply for financial assistance.</strong> If the charges are accurate but unaffordable, apply to the hospital&rsquo;s Financial Assistance Program within 240 days of the first billing statement. Gather proof of income (pay stubs, tax return) and household size documentation.</li>
    <li><strong>File a written dispute.</strong> Send a written dispute letter to the hospital&rsquo;s billing department via certified mail. Cite the specific errors, reference the applicable Minnesota statute (62Q.556 for surprise billing, chapter 332C for unfair medical debt collection), and request a corrected bill within 30 days.</li>
    <li><strong>File a complaint with the MN Department of Commerce</strong> if the dispute involves your insurer &mdash; denied claims, incorrect cost-sharing calculations, or surprise billing violations. Call 651-539-1500 or file online at mn.gov/commerce.</li>
    <li><strong>File a complaint with the MN Attorney General</strong> if the hospital or collector engages in deceptive practices, threatens legal action on time-barred debt, or refuses to honor financial assistance obligations. The AG&rsquo;s office accepts complaints at ag.state.mn.us.</li>
    <li><strong>Request external review</strong> for insurance denials based on medical necessity. Send the request to Commerce or the Health Department, depending on your plan. The decision is binding on the insurer.</li>
</ol>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Twin Cities Regional Medical Center &mdash; Date of Service: 01/15/2026</div>
    <div class="line-item error">
        <span>99285 &mdash; Emergency Dept Visit, High Severity + Balance Bill from OON Emergency Physician &nbsp; &#10060; <em>Balance billing for emergency services violates MN Statute 62Q.556. You owe only in-network cost-sharing regardless of the physician&rsquo;s network status.</em></span>
        <span>$2,400.00 (balance billed: $1,600)</span>
    </div>
    <div class="line-item flagged">
        <span>76700 &mdash; Abdominal Ultrasound, Complete &nbsp; &#9888; <em>Charged at $1,840 vs. Medicare rate of $189. Markup of 9.7&times;. Request an explanation and compare against the hospital&rsquo;s published price transparency file.</em></span>
        <span>$1,840.00</span>
    </div>
    <div class="line-item">
        <span>85025 &mdash; Complete Blood Count</span>
        <span>$340.00</span>
    </div>
    <div class="line-item">
        <span>80053 &mdash; Comprehensive Metabolic Panel</span>
        <span>$420.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$5,000.00</span>
    </div>
    <div class="line-total">
        <span>IDENTIFIED ERRORS (illegal balance bill, excessive ultrasound markup)</span>
        <span>Up to &minus;$3,251 in correctable charges</span>
    </div>
</div>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case Study 1: Charity care screening eliminates $14,200 ER bill</h3>
    <p><strong>Situation:</strong> A Minneapolis resident working as a freelance graphic designer was uninsured when she visited Hennepin Healthcare&rsquo;s emergency department for severe abdominal pain. She was diagnosed with acute appendicitis and underwent an emergency appendectomy. Total billed: <strong>$14,200</strong>. Her annual income was $28,000 &mdash; approximately 179% FPL for a single adult.</p>
    <p><strong>Action:</strong> A patient financial counselor at Hennepin Healthcare screened her, as Minnesota Statutes 144.587 requires. She qualified for MinnesotaCare, but that coverage does not go back to cover past care. So the counselor also helped her apply for the hospital&rsquo;s charity care, and signed her up for MinnesotaCare through MNsure for the future.</p>
    <p><strong>Outcome:</strong> The hospital&rsquo;s charity care program wrote off the full bill, because her income was under 200% FPL. <strong>Savings: $14,200.</strong> She now pays $28/month in MinnesotaCare premiums for comprehensive coverage including dental and mental health.</p>
</div>

<div class="case-study">
    <h3>Case Study 2: Surprise billing arbitration &mdash; $6,800 anesthesiology balance bill eliminated under 62Q.556</h3>
    <p><strong>Situation:</strong> A St. Paul patient had a scheduled knee arthroscopy at an in-network surgical center. The surgeon and facility were both in-network with her HealthPartners plan. After the procedure, she received a separate bill of <strong>$6,800</strong> from the anesthesiologist, who was out of network. The anesthesiologist&rsquo;s practice balance-billed her for the difference between their charge and the amount HealthPartners paid.</p>
    <p><strong>Action:</strong> The patient filed a complaint with the Minnesota Department of Commerce citing MN Statute 62Q.556. She documented that she had not been notified before the procedure that the anesthesiologist was out of network and had no meaningful choice of anesthesia provider. The Commerce Department opened an investigation and contacted both HealthPartners and the anesthesiology practice.</p>
    <p><strong>Outcome:</strong> The Commerce Department determined the balance bill violated 62Q.556. The anesthesiologist&rsquo;s practice was required to withdraw the $6,800 balance bill. The patient owed only her in-network copay of $150. <strong>Savings: $6,650.</strong> HealthPartners and the anesthesiology group resolved the payment dispute between themselves, as the statute requires.</p>
</div>

<div class="case-study">
    <h3>Case Study 3: Mayo Clinic affiliate charity care &mdash; $31,000 cardiac bill reduced to $4,200</h3>
    <p><strong>Situation:</strong> A Rochester-area patient was admitted to Mayo Clinic Hospital &ndash; Saint Marys Campus for a cardiac catheterization and stent placement after presenting with chest pain. Total billed: <strong>$31,000</strong>. The patient had a high-deductible health plan with a $6,500 deductible and 20% coinsurance. After insurance adjustments, patient responsibility was $12,400. The patient was a self-employed carpenter earning $52,000 annually for a household of three &mdash; approximately 215% FPL.</p>
    <p><strong>Action:</strong> The patient applied to Mayo Clinic&rsquo;s financial assistance program within 30 days of the first billing statement. He submitted his most recent tax return, three months of bank statements, and a letter documenting seasonal income variability. Mayo&rsquo;s financial counselor determined he qualified for a 66% reduction under Mayo&rsquo;s sliding-scale FAP for patients between 200% and 300% FPL.</p>
    <p><strong>Outcome:</strong> The $12,400 patient responsibility was reduced by 66% to <strong>$4,216</strong>. Mayo also offered a 12-month interest-free payment plan. <strong>Savings from financial assistance: $8,184.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does Minnesota have its own surprise billing law separate from the federal No Surprises Act?</h3>
        <p>Yes. Minnesota passed 62Q.556 in 2017 and updated it in 2023. It bans balance billing for emergency care and for out-of-network providers at in-network hospitals and surgical centers, unless you gave proper written consent. For self-funded employer plans, the federal No Surprises Act applies. Under either law, you owe only in-network cost-sharing &mdash; the provider and insurer must resolve the payment dispute between themselves.</p>
    </div>

    <div class="faq-item">
        <h3>What is MinnesotaCare and who qualifies?</h3>
        <p>MinnesotaCare is Minnesota&rsquo;s public health insurance program for residents earning between 138% and 200% FPL &mdash; roughly $21,600 to $31,200 for a single adult in 2026. It covers hospital, physician, prescription, dental, mental health, and preventive services with income-based premiums from $0 to $80/month. Apply at mnsure.org. MinnesotaCare does not cover past care, so apply early. Medical Assistance can go back up to 3 months.</p>
    </div>

    <div class="faq-item">
        <h3>What is Minnesota&rsquo;s statute of limitations on medical debt?</h3>
        <p>A collector has 6 years to sue under Minnesota Statutes 541.05 and 541.053. After that, a payment or promise does not revive a consumer debt. If sued on expired debt, file a written Answer asserting the SOL defense &mdash; never ignore a summons, as a default judgment will be entered regardless of whether the SOL has passed.</p>
    </div>

    <div class="faq-item">
        <h3>Are Minnesota hospitals required to provide charity care or financial assistance?</h3>
        <p>Minnesota sets no income limit for free care. But hospitals must screen uninsured patients for charity care and help them apply before using collections (144.587). Charges for uninsured care are limited if your household income is under $125,000 (144.589). Nonprofit hospitals must also follow IRS Section 501(r), with a written policy and a 240-day application window. Major systems include Hennepin Healthcare (up to 300% FPL), Mayo Clinic (up to 400% FPL), Allina Health (up to 300% FPL), and M Health Fairview (up to 300% FPL). The Minnesota AG can enforce the $125,000 charge limit.</p>
    </div>

    <div class="faq-item">
        <h3>How do I file an insurance complaint in Minnesota?</h3>
        <p>For state-regulated plans, file with the Minnesota Department of Commerce at mn.gov/commerce or call 651-539-1500. If your plan is an HMO, go to the Minnesota Department of Health. Both agencies take external review requests for the plans they regulate and enforce the 62Q.556 surprise billing law. For self-funded employer plans, file with the U.S. Department of Labor. For deceptive collection practices, contact the Minnesota Attorney General&rsquo;s consumer protection division.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.revisor.mn.gov/statutes/cite/62Q.556" target="_blank" rel="noopener">MN Statute 62Q.556 &mdash; Balance Billing Prohibition (Minnesota Surprise Billing Law)</a></li>
    <li><a href="https://www.revisor.mn.gov/statutes/cite/541.05" target="_blank" rel="noopener">MN Statute 541.05 &mdash; Statute of Limitations for Contracts and Debts</a></li>
    <li><a href="https://www.revisor.mn.gov/statutes/cite/541.053" target="_blank" rel="noopener">Minn. Stat. 541.053: Time limit for consumer debt lawsuits</a></li>
    <li><a href="https://www.revisor.mn.gov/statutes/cite/144.587" target="_blank" rel="noopener">Minn. Stat. 144.587: Charity care screening</a></li>
    <li><a href="https://www.revisor.mn.gov/statutes/cite/144.589" target="_blank" rel="noopener">Minn. Stat. 144.589: Billing of uninsured patients</a></li>
    <li><a href="https://www.revisor.mn.gov/statutes/cite/571.922" target="_blank" rel="noopener">Minn. Stat. 571.922: Wage garnishment limits</a></li>
    <li><a href="https://hcopub.dhs.state.mn.us/epm/1_2_5.htm" target="_blank" rel="noopener">Minnesota DHS: Retroactive eligibility</a></li>
    <li><a href="https://www.revisor.mn.gov/statutes/cite/332C.03" target="_blank" rel="noopener">Minn. Stat. 332C.03: Medical debt and credit reports</a></li>
    <li><a href="https://www.revisor.mn.gov/statutes/cite/510.02" target="_blank" rel="noopener">MN Statute 510.02 &mdash; Minnesota Homestead Exemption</a></li>
    <li><a href="https://mn.gov/commerce/" target="_blank" rel="noopener">Minnesota Department of Commerce &mdash; Insurance Complaints and External Review</a></li>
    <li><a href="https://www.mnsure.org/" target="_blank" rel="noopener">MNsure &mdash; Minnesota Health Insurance Marketplace (MinnesotaCare and MA Applications)</a></li>
    <li><a href="https://www.health.state.mn.us/data/economics/index.html" target="_blank" rel="noopener">Minnesota Department of Health &mdash; Health Care Cost Information System and Hospital Price Data</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS &mdash; No Surprises Act: Federal Balance Billing Protections</a></li>
    <li><a href="https://www.ag.state.mn.us/consumer/" target="_blank" rel="noopener">Minnesota Attorney General &mdash; Consumer Protection Division</a></li>
    <li><a href="https://www.hennepinhealthcare.org/patients-visitors/financial-services/" target="_blank" rel="noopener">Hennepin Healthcare &mdash; Financial Assistance and Charity Care Program</a></li>
</ul>
""",
})
