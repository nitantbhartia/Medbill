"""Guide: Michigan Hospital Billing Rights."""

from guides import register, _embed

register("michigan-hospital-billing-rights", {
    "title": "Michigan Hospital Billing Rights: Patients' Rights Act",
    "meta_description": "Michigan law lets you appeal a denied claim to the state, limits surprise bills, and gives you a bill explanation. Learn the rules and time limits.",
    "published": "2026-02-22",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "What is Michigan's Patients' Bill of Rights for hospital billing?",
            "a": "MCL 333.20201 says Michigan hospitals must adopt and post a policy on patient rights. You are entitled to receive and examine an explanation of your bill, no matter who is paying. If you ask, the hospital must also give you information about financial help. You can present grievances and learn how the complaint process works. For hospital patients, the law does not promise an itemized bill by name, but you can ask for one as part of the explanation. If a hospital will not explain your bill, send a written complaint to the Michigan Department of Licensing and Regulatory Affairs (LARA).",
        },
        {
            "q": "Can Michigan hospitals garnish my wages for medical debt?",
            "a": "Yes, after a court judgment. Michigan allows wage garnishment under MCL 600.4012. Federal law sets the cap: the lesser of 25% of your disposable earnings or the amount above 30 times the federal minimum wage each week. A creditor must first sue you and win a court judgment. A letter is not enough. Michigan's general homestead exemption is small: it covers up to $3,500 of a home's value (MCL 600.6023). The best strategy is to apply for financial assistance, negotiate a payment plan, or dispute billing errors before a lawsuit is filed — preventing a judgment avoids garnishment entirely.",
        },
        {
            "q": "What is Michigan's statute of limitations on medical debt?",
            "a": "Michigan gives a creditor 6 years to sue for breach of a contract under MCL 600.5807. The clock starts when the claim accrues, which is generally when you failed to pay on time. After 6 years, you can raise the time limit as a defense if you are sued. A signed, written acknowledgment or promise to pay can revive an old debt (MCL 600.5866). Check the debt date before you sign anything or pay.",
        },
        {
            "q": "Does Michigan require hospitals to provide charity care?",
            "a": "Michigan has no state law that mandates specific charity care income thresholds, but nonprofit Michigan hospitals must comply with IRS Section 501(r), which requires a written Financial Assistance Policy (FAP), limits on charges for qualifying patients, and a 240-day application window. Major Michigan health systems publish their own thresholds — Henry Ford Health offers financial assistance up to 400% FPL, and Beaumont Health extends assistance up to 300% FPL. Michigan passed its Medicaid expansion law, now the Healthy Michigan Plan, in 2013. It covers adults ages 19 to 64 with income up to 133% FPL.",
        },
        {
            "q": "How do I file an independent review appeal for a denied Michigan insurance claim?",
            "a": "Under the Michigan Patients' Right to Independent Review Act (MCL 550.1901 et seq.), if your insurer denies a claim for medical necessity, experimental treatment, or similar reasons, you have the right to request an external independent medical review. File a written appeal with your insurer first. If the insurer says no, or misses its deadline, you can ask the Michigan Department of Insurance and Financial Services (DIFS) for an external review. DIFS says you must file within 127 days of the insurer's final decision. An independent review organization may study the case and make a recommendation, and the DIFS director makes the decision. You or the insurer can ask a circuit court to review that decision within 60 days.",
        },
    ],
    "body": f"""
<p class="lead">If your insurer denies a claim, Michigan&rsquo;s independent review process gives you a second look from the state. Michigan also has a patient rights law, a surprise billing law, and Medicaid expansion. Here is how to use them.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#patients-bill-of-rights">Michigan Patients&rsquo; Bill of Rights (MCL 333.20201)</a></li>
        <li><a href="#independent-review">Independent review for denied insurance claims</a></li>
        <li><a href="#charity-care">Michigan charity care: IRS rules</a></li>
        <li><a href="#wage-garnishment">Michigan wage garnishment rules for medical debt</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on Michigan medical debt</a></li>
        <li><a href="#bill-example">Annotated Michigan hospital outpatient bill</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="patients-bill-of-rights">1. Michigan Patients&rsquo; Bill of Rights (MCL 333.20201)</h2>

<p>Michigan&rsquo;s <strong>Public Health Code (MCL 333.20201)</strong> requires licensed hospitals to adopt and post a policy on patient rights. You can read it at <a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-20201" target="_blank" rel="noopener">MCL 333.20201</a>. The rights that matter most for bills are:</p>

<ul>
    <li><strong>Right to an explanation of your bill</strong>: You can receive and examine an explanation of your bill, no matter who is paying. Ask for an itemized bill as part of it. The law does not use that term for hospital patients.</li>
    <li><strong>Right to financial help information</strong>: If you ask, the hospital must tell you about financial help.</li>
    <li><strong>Right to raise a grievance</strong>: You can present grievances and get information about the complaint process.</li>
    <li><strong>Right to privacy and dignity</strong>: You are entitled to privacy, as far as your care allows, and to be treated with respect.</li>
    <li><strong>Free language help (federal rule)</strong>: Hospitals that get federal health funds must give free language help to patients with limited English (<a href="https://www.law.cornell.edu/cfr/text/45/92.201" target="_blank" rel="noopener">45 CFR 92.201</a>).</li>
</ul>

<p>If a hospital will not explain your bill, send a written complaint to the <strong>Michigan Department of Licensing and Regulatory Affairs (LARA)</strong>, which licenses hospitals. LARA must look into each written complaint and write back with the result (<a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-20176" target="_blank" rel="noopener">MCL 333.20176</a>).</p>

<p><strong>Surprise bills:</strong> Michigan also has its own surprise billing law. Under <a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-24507" target="_blank" rel="noopener">MCL 333.24507</a>, an out-of-network provider can collect only your in-network cost-sharing for covered emergency care. The same rule covers other care at an in-network facility if you had no chance to pick an in-network provider, or did not get the written notice the law requires. The federal No Surprises Act adds protection. Its help desk is 1-800-985-3059.</p>

<div class="key-takeaway">
    <strong>Michigan hospital bill arrived without an itemized breakdown?</strong> Ask for one in writing. You have a legal right to an explanation of your bill. <a href="/scan">Upload your bill to BillKarma</a> first &mdash; we flag duplicate charges, E&amp;M upcoding, and unbundled services that commonly inflate Michigan hospital bills by thousands of dollars.
</div>

<h2 id="independent-review">2. Independent review for denied Michigan insurance claims</h2>

<p>Michigan&rsquo;s <strong>Patients&rsquo; Right to Independent Review Act (MCL 550.1901 et seq.)</strong> lets you ask the state to review a denied claim. See <a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-550-1911" target="_blank" rel="noopener">MCL 550.1911</a> for how the review works.</p>

<p>The independent review process applies to denials based on:</p>

<ul>
    <li><strong>Medical necessity</strong> &mdash; Your insurer says the treatment was not medically necessary</li>
    <li><strong>Experimental or investigational treatment</strong> &mdash; Your insurer says the treatment is not proven</li>
    <li><strong>Coverage disputes</strong> &mdash; Certain disagreements about whether a service is covered under your plan</li>
</ul>

<p>How to use it:</p>

<ol>
    <li><strong>File an internal appeal first.</strong> Submit a written internal appeal to your insurer with your physician&rsquo;s letter of medical necessity and relevant clinical notes. Under <a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-500-2213" target="_blank" rel="noopener">MCL 500.2213</a>, your insurer has 30 days to make a final decision if you have not had the care yet, or 60 days if you have.</li>
    <li><strong>Request external review if denied.</strong> After an internal denial, file a request for external independent review with the <strong>Michigan Department of Insurance and Financial Services (DIFS)</strong>. DIFS says you must file <a href="https://www.michigan.gov/difs/consumers/insurance/health-insurance/individual/appealing" target="_blank" rel="noopener">within 127 days</a> of the insurer&rsquo;s final decision. DIFS can send the case to an Independent Review Organization (IRO).</li>
    <li><strong>The DIFS director decides.</strong> The IRO has 14 days to make a recommendation. The director then issues the decision. You or the insurer can ask a circuit court to review it within 60 days (<a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-550-1915" target="_blank" rel="noopener">MCL 550.1915</a>).</li>
</ol>



<table>
    <thead>
        <tr><th>Michigan Insurance Appeal Type</th><th>Timeline</th><th>Who Decides</th><th>Binding?</th></tr>
    </thead>
    <tbody>
        <tr><td>Internal appeal (standard)</td><td>30 days before care; 60 days after care</td><td>Your insurance company</td><td>Not externally enforceable</td></tr>
        <tr><td>Internal appeal (urgent/expedited)</td><td>72 hours</td><td>Your insurance company</td><td>Not externally enforceable</td></tr>
        <tr><td>External independent review (DIFS)</td><td>IRO recommends within 14 days (standard) / 72 hours (expedited)</td><td>DIFS director, after the IRO&rsquo;s recommendation</td><td>Yes, unless a circuit court changes it</td></tr>
    </tbody>
</table>

<h2 id="charity-care">3. Michigan charity care: IRS rules</h2>

<p>We did not find a Michigan statute that sets income limits for hospital charity care. Federal tax rules are the main protection:</p>

<p><strong>IRS Section 501(r)</strong> governs Michigan&rsquo;s nonprofit hospitals (which represent the majority of Michigan hospital beds) and requires:</p>

<ul>
    <li>A publicly posted written <strong>Financial Assistance Policy (FAP)</strong> (<a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4</a>). Each hospital sets its own income limits.</li>
    <li>Charges to qualifying patients limited to <strong>amounts generally billed (AGB)</strong> to insured patients</li>
    <li>Acceptance of financial assistance applications for at least <strong>240 days</strong> after the first billing statement</li>
    <li>No extraordinary collection actions without first notifying patients of financial assistance availability</li>
</ul>

<p>Major Michigan health systems publish substantial financial assistance programs. <strong>Henry Ford Health</strong> offers financial assistance to patients earning up to 400% FPL. <strong>Beaumont Health</strong> (now Corewell Health) extends assistance to 300% FPL. <strong>Ascension Michigan</strong> has a published FAP covering patients up to 350% FPL.</p>

{_embed(mode="markup", title="How does your Michigan hospital bill compare to Medicare?", subtitle="Enter a CPT code and amount from your bill to see the Medicare benchmark.")}

<h2 id="wage-garnishment">4. Michigan wage garnishment rules for medical debt</h2>

<p>Michigan allows wage garnishment for medical debt after a court judgment. <a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-4012" target="_blank" rel="noopener">MCL 600.4012</a> covers how it works. The cap comes from <a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">federal law (15 U.S.C. 1673)</a>: the lesser of 25% of disposable earnings or the amount above 30 times the federal minimum wage ($217.50 a week).</p>

<p>Michigan&rsquo;s key property protections:</p>

<ul>
    <li><strong>Homestead exemption:</strong> Only up to $3,500 of your home&rsquo;s value is protected under <a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-6023" target="_blank" rel="noopener">MCL 600.6023</a>, so a judgment can put a home at risk</li>
    <li><strong>Tenancy by the entirety:</strong> A home owned by both spouses this way is protected from a judgment against only one of them (<a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-6023a" target="_blank" rel="noopener">MCL 600.6023a</a>)</li>
    <li><strong>Retirement accounts:</strong> Most Michigan retirement accounts are exempt from creditor claims</li>
    <li><strong>Life insurance cash value:</strong> A policy payable to your spouse or children, including its cash value, is generally exempt from your creditors (<a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-500-2207" target="_blank" rel="noopener">MCL 500.2207</a>)</li>
</ul>

<p>A court judgment is always required before garnishment begins. Collectors cannot garnish Michigan wages simply by contacting you or sending collection letters. Applying for financial assistance or negotiating before a lawsuit is filed is the most effective way to avoid garnishment exposure.</p>

<h2 id="statute-of-limitations">5. Statute of limitations on Michigan medical debt</h2>

<p>Michigan gives a creditor <strong>6 years</strong> to sue for breach of a contract under <a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-5807" target="_blank" rel="noopener">MCL 600.5807</a>. This covers most medical debt. The clock starts when the claim accrues, which is generally when you failed to pay on time. A signed, written promise to pay can revive an old debt (<a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-5866" target="_blank" rel="noopener">MCL 600.5866</a>).</p>

<p>After 6 years, the debt is time-barred. If a collector sues on an expired Michigan medical debt, file a written Answer asserting the SOL as an affirmative defense. Never ignore a lawsuit summons &mdash; a default judgment will be entered against you if you do not respond, regardless of whether the SOL has passed.</p>

<div class="key-takeaway">
    <strong>Contacted about old Michigan medical debt?</strong> Verify the original service date and last payment date before taking any action. Use our <a href="/calculator">free calculator</a> to check whether the original charges were accurate &mdash; inflated charges are grounds for dispute even while evaluating the SOL defense.
</div>

<h2 id="bill-example">6. Annotated Michigan hospital outpatient bill</h2>

<p>Michigan hospital outpatient bills frequently contain four common error patterns. Here is an annotated example:</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Michigan Regional Medical Center Outpatient Clinic &mdash; Date of Service: 01/22/2026</div>
    <div class="line-item error">
        <span>99213 &mdash; Office/Outpatient Visit (Physician Fee) + 99213 &mdash; Office/Outpatient Visit (Facility Fee &mdash; same visit) &nbsp; &#10060; <em>Duplicate E&amp;M charge: physician bill and hospital facility bill both include an E&amp;M code for the same visit. The physician&rsquo;s professional fee and the hospital facility fee are separate, but the same E&amp;M code billed twice for one visit may constitute a duplicate. Request an explanation and documentation supporting both charges before paying.</em></span>
        <span>$640.00 &times; 2 = $1,280.00</span>
    </div>
    <div class="line-item error">
        <span>90837 &mdash; Individual Psychotherapy, 60 min &mdash; Denied: &ldquo;Not Medically Necessary&rdquo; &nbsp; &#10060; <em>Insurance denied mental health therapy claim. Michigan insurance law (MCL 500.3406hh) and the federal Mental Health Parity and Addiction Equity Act (MHPAEA) prohibit applying stricter medical necessity standards to mental health care than to comparable medical/surgical care. This denial may be a parity violation. File an internal appeal and, if denied, request Michigan DIFS external review under MCL 550.1901.</em></span>
        <span>$340.00 (denied)</span>
    </div>
    <div class="line-item flagged">
        <span>Coinsurance billed: $480 (20% of $2,400 facility fee) &nbsp; &#9888; <em>Verify that the 20% coinsurance was applied to the correct allowed amount. If the insurer negotiated the facility fee to a lower allowed amount (e.g., $1,600), the correct coinsurance is $320, not $480. Request the Explanation of Benefits (EOB) to confirm the allowed amount used in the coinsurance calculation.</em></span>
        <span>$480.00</span>
    </div>
    <div class="line-item flagged">
        <span>Revenue Code 0510 &mdash; Clinic Facility Fee (HOPD rate) &nbsp; &#9888; <em>Clinic visit billed at Hospital Outpatient Department facility fee rate. Verify that this clinic is actually a provider-based HOPD and not a freestanding clinic &mdash; freestanding clinics should not carry a facility fee. Check the CMS Provider Enrollment lookup for the specific location&rsquo;s certification type.</em></span>
        <span>$2,400.00</span>
    </div>
    <div class="line-item">
        <span>93000 &mdash; Electrocardiogram</span>
        <span>$280.00</span>
    </div>
    <div class="line-item">
        <span>85025 &mdash; Complete Blood Count</span>
        <span>$260.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$4,500.00</span>
    </div>
    <div class="line-total">
        <span>IDENTIFIED ERRORS (duplicate E&amp;M, parity denial, incorrect coinsurance, potential improper HOPD fee)</span>
        <span>Up to &minus;$3,120.00 in correctable charges + potential insurance parity claim</span>
    </div>
</div>

<p>To identify errors on your Michigan hospital bill and generate a dispute letter citing Michigan law, <a href="/scan">upload your bill to BillKarma</a>.</p>

<table>
    <thead>
        <tr><th>Michigan Hospital Billing Error Type</th><th>Frequency</th><th>Average Overcharge</th><th>How to Dispute</th></tr>
    </thead>
    <tbody>
        <tr><td>Duplicate E&amp;M charge (physician + facility same visit)</td><td>Very common</td><td>$400&ndash;$900</td><td>Request itemized bill; ask billing to explain both charges</td></tr>
        <tr><td>Mental health parity denial (<a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-500-3406hh" target="_blank" rel="noopener">MCL 500.3406hh</a>)</td><td>Common</td><td>$340&ndash;$7,400+ per episode</td><td>Internal appeal + DIFS external review</td></tr>
        <tr><td>Incorrect coinsurance calculation</td><td>Common</td><td>$100&ndash;$500</td><td>Request EOB; compare allowed amount to coinsurance applied</td></tr>
        <tr><td>HOPD facility fee for freestanding clinic</td><td>Moderate</td><td>$1,200&ndash;$4,000</td><td>Verify CMS certification type; dispute non-grandfathered HOPD rate</td></tr>
        <tr><td>No Surprises Act balance bill</td><td>Moderate</td><td>$800&ndash;$5,000+</td><td>File CMS No Surprises Help Desk complaint</td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <strong>Michigan insurance denial for mental health or medical necessity?</strong> You can ask the state to review it under MCL 550.1901, and the DIFS decision stands unless a court changes it. <a href="/hospitals/">Check your hospital&rsquo;s billing grade</a> in BillKarma&rsquo;s directory before you appeal &mdash; prior denial rates by health system can strengthen your case.
</div>

<h2 id="case-studies">7. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case Study 1: Michigan mental health insurance denial overturned via independent review &mdash; $7,400 covered</h3>
    <p><strong>Situation:</strong> A Detroit-area patient was enrolled in a Michigan Blue Cross Blue Shield plan. Her insurer denied coverage for 12 weeks of individual psychotherapy sessions, citing &ldquo;lack of medical necessity.&rdquo; Total denied: <strong>$7,400</strong>. Her psychiatrist had documented a diagnosis of major depressive disorder with suicidal ideation requiring ongoing therapy.</p>
    <p><strong>Action:</strong> The patient filed an internal appeal with her insurer, supported by her psychiatrist&rsquo;s letter of medical necessity and clinical session notes. The insurer upheld the denial after 30 days. She then filed a request for external independent review with the Michigan DIFS under MCL 550.1901. The IRO reviewed the case and advised DIFS that the insurer had applied a stricter medical necessity standard to mental health care than it applied to comparable medical/surgical conditions &mdash; a violation of the federal Mental Health Parity and Addiction Equity Act.</p>
    <p><strong>Outcome:</strong> The DIFS director overturned the denial. The insurer was required to cover all 12 therapy sessions. <strong>Amount covered: $7,400. Patient owed only her standard copay.</strong></p>
</div>

<div class="case-study">
    <h3>Case Study 2: $3,800 Michigan HOPD facility fee eliminated &mdash; procedure performed at freestanding clinic</h3>
    <p><strong>Situation:</strong> An Ann Arbor patient had a follow-up outpatient consultation at a clinic affiliated with Michigan Medicine (University of Michigan Health). Her bill included a facility fee of $3,800 billed at the Hospital Outpatient Department rate. The clinic was located in an office building approximately 2 miles from the main hospital campus.</p>
    <p><strong>Action:</strong> The patient used the CMS Provider Enrollment lookup to verify the certification type of the specific clinic address. The lookup showed the off-campus clinic was listed as a provider-based HOPD but had been acquired after the November 2015 grandfathering cutoff established under the Bipartisan Budget Act of 2015. Off-campus HOPDs acquired after that date are generally paid at the lower physician fee schedule rate. The patient submitted a written dispute citing this CMS rule.</p>
    <p><strong>Outcome:</strong> Michigan Medicine agreed to rebill the facility fee at the non-grandfathered OPPS rate, reducing the facility charge from $3,800 to $0 (the clinic was ultimately reclassified). <strong>Savings: $3,800.</strong></p>
</div>

<div class="case-study">
    <h3>Case Study 3: $24,000 Michigan hospital bill negotiated to $8,600 under Henry Ford Health financial assistance</h3>
    <p><strong>Situation:</strong> A Detroit patient was hospitalized for 4 days for a pulmonary embolism. Total billed: <strong>$24,000</strong>. The patient was self-employed with an income of $58,000 per year for a family of two, approximately 270% FPL. She had a high-deductible plan with a $7,000 deductible, leaving her fully responsible for the first $7,000 and 20% coinsurance on the remainder.</p>
    <p><strong>Action:</strong> After receiving the bill, the patient applied to Henry Ford Health&rsquo;s financial assistance program. Henry Ford Health&rsquo;s published policy extends discounts to patients up to 400% FPL on a sliding scale. At 270% FPL, she qualified for a 64% reduction on the patient responsibility portion of the bill.</p>
    <p><strong>Outcome:</strong> The $24,000 total was first adjusted by insurance; the remaining patient responsibility was $13,400. Henry Ford applied a 64% financial assistance reduction to that balance. <strong>Final patient balance: $4,824. Total savings from financial assistance alone: $8,576.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>What is Michigan&rsquo;s Patients&rsquo; Bill of Rights for hospital billing?</h3>
        <p>MCL 333.20201 gives hospital patients the right to receive and examine an explanation of their bill, to get information about financial help if they ask, and to present grievances. It does not promise hospital patients an itemized bill by name, but you can ask for one. If a hospital will not explain your bill, send a written complaint to LARA, which licenses hospitals.</p>
    </div>

    <div class="faq-item">
        <h3>Can Michigan hospitals garnish my wages for medical debt?</h3>
        <p>Yes, after a court judgment. Federal law caps garnishment at the lesser of 25% of disposable earnings or the amount above $217.50 a week. Michigan&rsquo;s general homestead exemption covers only up to $3,500 of a home&rsquo;s value. Most retirement accounts are exempt. Applying for financial assistance or negotiating before a lawsuit is filed prevents reaching the judgment stage.</p>
    </div>

    <div class="faq-item">
        <h3>What is Michigan&rsquo;s statute of limitations on medical debt?</h3>
        <p>A creditor has 6 years to sue for breach of a contract (MCL 600.5807). The clock generally starts when you failed to pay on time. A signed, written acknowledgment or promise can revive an old debt (MCL 600.5866). If sued on time-barred Michigan medical debt, file a written Answer asserting the SOL defense &mdash; never ignore a lawsuit summons.</p>
    </div>

    <div class="faq-item">
        <h3>Does Michigan require hospitals to provide charity care?</h3>
        <p>Michigan has no state-mandated income threshold law for charity care, but nonprofit Michigan hospitals must comply with IRS Section 501(r) &mdash; requiring a written FAP, charge limits for qualifying patients, and a 240-day application window. Major systems like Henry Ford Health (up to 400% FPL) and Corewell Health (up to 300% FPL) have substantial published programs. Michigan passed its Medicaid expansion law in 2013. The <a href="https://www.michigan.gov/healthymiplan" target="_blank" rel="noopener">Healthy Michigan Plan</a> covers adults ages 19 to 64 up to 133% FPL.</p>
    </div>

    <div class="faq-item">
        <h3>How do I file an independent review appeal for a denied Michigan insurance claim?</h3>
        <p>Under MCL 550.1901, first file an internal appeal with your insurer. If denied, ask the Michigan Department of Insurance and Financial Services (DIFS) for an external review within 127 days. An Independent Review Organization may make a recommendation, and the DIFS director decides. Either side can ask a circuit court to review the decision within 60 days. Bring your physician&rsquo;s letter of medical necessity and all relevant clinical documentation.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-20201" target="_blank" rel="noopener">MCL 333.20201: Patient rights policy</a></li>
    <li><a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-24507" target="_blank" rel="noopener">MCL 333.24507: Limits on surprise bills</a></li>
    <li><a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-550-1911" target="_blank" rel="noopener">MCL 550.1911: External review of denied claims</a></li>
    <li><a href="https://www.michigan.gov/difs/consumers/insurance/health-insurance/individual/appealing" target="_blank" rel="noopener">DIFS: Appealing a decision by your health insurer</a></li>
    <li><a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-6023" target="_blank" rel="noopener">MCL 600.6023: Property exempt from judgments</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">15 U.S.C. 1673: Federal garnishment limits</a></li>
    <li><a href="https://www.michigan.gov/difs/consumers" target="_blank" rel="noopener">Michigan Department of Insurance and Financial Services: Consumers</a></li>
    <li><a href="https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-600-5807" target="_blank" rel="noopener">MCL 600.5807: Time limit for contract claims</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS &mdash; No Surprises Act: Balance Billing Protections for Patients</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
</ul>
""",
})
