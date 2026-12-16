"""Guide: Oregon Medical Billing Rights."""

from guides import register, _embed

register("oregon-medical-billing", {
    "title": "Oregon Medical Billing Rights: Patient Protections Explained",
    "meta_description": "Oregon bans surprise bills at in-network facilities and makes nonprofit hospitals cut bills up to 400% of the poverty level. Learn how to use the rules.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Patient Rights",
    "faqs": [
        {
            "q": "Does Oregon have surprise billing protections?",
            "a": "Yes. Under ORS 743B.287, an out-of-network provider cannot bill you more than your in-network cost-sharing for emergency care, or for other care at an in-network facility, unless you chose the out-of-network provider for non-emergency care. Oregon also bans balance billing for ground ambulance rides under state-regulated health plans. The federal No Surprises Act covers self-funded employer plans. File complaints with the Oregon Division of Financial Regulation at dfr.oregon.gov.",
        },
        {
            "q": "How do I get free help disputing a medical bill in Oregon?",
            "a": "Call the Oregon Division of Financial Regulation (DFR) at 1-888-877-4894. DFR helps with insurance questions and complaints at no cost. It can check whether your insurer followed Oregon rules, but it cannot act as your lawyer. For hospital financial assistance, ask the hospital's financial assistance office.",
        },
        {
            "q": "What income qualifies for Oregon hospital charity care?",
            "a": "Oregon nonprofit hospitals must provide free care to patients at or below 200% of the federal poverty level (about $29,160 for a single person in 2026). They must cut the bill by at least 75% up to 300% FPL, at least 50% up to 350% FPL, and at least 25% up to 400% FPL. This applies whether or not you have insurance. Ask for the hospital&rsquo;s financial assistance application when you receive your bill.",
        },
        {
            "q": "How do I file a complaint about a hospital bill in Oregon?",
            "a": "For insurance and balance billing disputes, contact the Oregon Division of Financial Regulation at 1-888-877-4894. If a hospital denies financial assistance, appeal to the hospital first. You can also contact the Oregon Health Authority hospital program. For billing fraud or consumer protection violations, contact the Oregon DOJ Consumer Protection Hotline at 1-877-877-9392.",
        },
        {
            "q": "Are Oregon hospital prices public?",
            "a": "Yes. All Oregon hospitals must comply with CMS price transparency rules and post machine-readable price files. Oregon also requires hospitals to publish their Financial Assistance Policies on their websites.",
        },
    ],
    "body": f"""
<p class="lead">Oregon has strong patient billing protections. It <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors743B.html" target="_blank" rel="noopener">bans surprise bills</a> at in-network facilities (ORS 743B.287). It makes nonprofit hospitals <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors442.html" target="_blank" rel="noopener">cut bills for patients up to 400% FPL</a>. It also bars medical debt from credit reports. Knowing these laws can save you thousands.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">Oregon surprise billing law</a></li>
        <li><a href="#charity-care">Charity care requirements and how to apply</a></li>
        <li><a href="#real-bill">Annotated Oregon hospital bill</a></li>
        <li><a href="#consumer-assistance">Free help from the Oregon insurance regulator</a></li>
        <li><a href="#major-hospitals">Oregon hospital prices and financial help</a></li>
        <li><a href="#complaints">How to file a complaint in Oregon</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. Oregon surprise billing law</h2>

<p>Oregon&rsquo;s surprise billing law is <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors743B.html" target="_blank" rel="noopener">ORS 743B.287</a>. An out-of-network provider cannot bill you more than your in-network cost-sharing for emergency care or for other care at an in-network facility. There is one exception: non-emergency care from an out-of-network provider that you chose.</p>

<p>Under Oregon law, if you receive a surprise bill from an out-of-network provider you did not choose, you can:</p>

<ul>
    <li>Pay only your in-network cost-sharing amount</li>
    <li>Leave the rest of the bill to your insurer and the provider</li>
    <li>File a complaint with the Oregon Division of Financial Regulation if the provider continues to bill you</li>
</ul>

<p><strong>Ground ambulances:</strong> Oregon also <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors743B.html" target="_blank" rel="noopener">bans balance billing for covered ground ambulance rides</a> (ORS 743B.292). This goes further than the federal No Surprises Act, which does not cover ground ambulances.</p>

<p>State law covers state-regulated health plans. If your employer pays claims itself, the federal No Surprises Act protects you.</p>

<div class="key-takeaway">
    <strong>Received a surprise bill in Oregon?</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we flag out-of-network charges and balance billing violations that may be protected under Oregon&rsquo;s surprise billing law.
</div>

<h2 id="charity-care">2. Charity care requirements and how to apply</h2>

<p>Oregon sets minimum discounts for nonprofit hospitals in <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors442.html" target="_blank" rel="noopener">ORS 442.614</a>. The discounts cover all medically necessary care, with or without insurance. The hospital cannot make you apply for Medicaid first. It must also <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors442.html" target="_blank" rel="noopener">check some patients automatically</a> before it sends a bill, including people who are uninsured or on Medicaid (ORS 442.615).</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single (2026)</th><th>Family of Four (2026)</th><th>Minimum Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Up to 200% FPL</td><td>Up to $29,160</td><td>Up to $60,000</td><td>100% (free care)</td></tr>
        <tr><td>200&ndash;300% FPL</td><td>$29,160&ndash;$43,740</td><td>$60,000&ndash;$90,000</td><td>At least 75%</td></tr>
        <tr><td>300&ndash;350% FPL</td><td>$43,740&ndash;$51,030</td><td>$90,000&ndash;$105,000</td><td>At least 50%</td></tr>
        <tr><td>350&ndash;400% FPL</td><td>$51,030&ndash;$58,320</td><td>$105,000&ndash;$120,000</td><td>At least 25%</td></tr>
        <tr><td>Over 400% FPL</td><td>Over $58,320</td><td>Over $120,000</td><td>Varies by hospital</td></tr>
    </tbody>
</table>

<p><strong>To apply:</strong> Contact the hospital&rsquo;s financial counseling department and ask for a Financial Assistance Application. You&rsquo;ll need proof of income, Oregon residency, and your itemized bill. You can apply up to 12 months after you pay, and get a refund if you qualify. If your application is denied, you can <a href="https://www.oregon.gov/oha/HPA/ANALYTICS/HospitalReporting/Hospital%20financial%20assistance%20notice%20for%20patients.pdf" target="_blank" rel="noopener">appeal to the hospital</a>. Collections must pause during the appeal.</p>

<p><strong>Debt collection limits:</strong> Under <a href="https://www.oregonlegislature.gov/bills_laws/ors/ors646A.html" target="_blank" rel="noopener">ORS 646A.677</a>, a hospital must check if you qualify for help before it sends your bill to collections. Interest is banned if your income is at or below 200% FPL, and capped for others. No one may report an Oregon resident&rsquo;s medical debt to a credit bureau.</p>

<h2 id="real-bill">3. Annotated Oregon hospital bill</h2>

<p>Here&rsquo;s a sample bill from an Oregon hospital for a patient who had a scheduled knee MRI followed by a cortisone injection, with an out-of-network radiologist reading the scan.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Providence St. Vincent Medical Center &mdash; Date of Service: 03/20/2026</div>
    <div class="line-item">
        <span>73721 &mdash; MRI knee without contrast</span>
        <span>$3,100</span>
    </div>
    <div class="line-item flagged">
        <span>26770 &mdash; Radiology interpretation (out-of-network radiologist) &nbsp; &#9888; <em>Provider billed $680; protected under ORS 743B.287 &mdash; you owe in-network rate only</em></span>
        <span>$680</span>
    </div>
    <div class="line-item">
        <span>20610 &mdash; Aspiration/injection, large joint (knee)</span>
        <span>$890</span>
    </div>
    <div class="line-item flagged">
        <span>J3301 &mdash; Triamcinolone injection &nbsp; &#9888; <em>Charged $215; average acquisition cost $4 &mdash; markup 54x</em></span>
        <span>$215</span>
    </div>
    <div class="line-item error">
        <span>99213 &mdash; Office visit, established patient &nbsp; &#10060; <em>Office visit billed separately; should be bundled with injection code 20610</em></span>
        <span>$180</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$5,065</span>
    </div>
</div>

<p>This bill has three issues: an out-of-network radiology charge protected by Oregon&rsquo;s surprise billing law, an extreme drug markup, and an unbundled office visit. Disputing all three could reduce this bill by $700&ndash;$1,200 depending on insurance.</p>

{_embed(mode="markup", title="Check your Oregon hospital charge", subtitle="Enter a CPT code and charged amount to compare against the Medicare rate.", height="420")}

<h2 id="consumer-assistance">4. Free help from the Oregon insurance regulator</h2>

<p>The <a href="https://dfr.oregon.gov/help/complaints-licenses/Pages/file-complaint.aspx" target="_blank" rel="noopener">Oregon Division of Financial Regulation (DFR)</a> helps people with insurance problems at no cost. DFR can:</p>

<ul>
    <li>Answer questions about your health plan</li>
    <li>Take your complaint about a denied claim or a surprise bill</li>
    <li>Check whether the insurance company followed Oregon laws and rules</li>
</ul>

<p>Call <strong>1-888-877-4894</strong> or file a complaint online in English or Spanish. DFR cannot give legal advice or act as your lawyer. For help with a hospital&rsquo;s financial assistance form, call the hospital&rsquo;s financial assistance office.</p>

<div class="key-takeaway">
    <strong>Want to know if your bill was overcharged?</strong> Use our <a href="/calculator">free calculator</a> to look up what Medicare pays for any CPT code on your Oregon bill &mdash; then use that number when you talk to the hospital.
</div>

<h2 id="major-hospitals">5. Oregon hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<p>Use our <a href="/hospitals/">hospital directory</a> to see grades and markup data for specific Oregon hospitals near you.</p>

<h2 id="complaints">6. How to file a complaint in Oregon</h2>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing / balance billing</td><td>Oregon Division of Financial Regulation</td><td>dfr.oregon.gov, 1-888-877-4894</td></tr>
        <tr><td>Insurance claim denial</td><td>Oregon Division of Financial Regulation</td><td>File online at dfr.oregon.gov</td></tr>
        <tr><td>Charity care denial</td><td>The hospital first, then the Oregon Health Authority hospital program</td><td>HDD.Admin@oha.oregon.gov</td></tr>
        <tr><td>Consumer billing fraud</td><td>Oregon DOJ Consumer Protection</td><td>1-877-877-9392</td></tr>
        <tr><td>Oregon Health Plan (Medicaid)</td><td>Oregon Health Authority</td><td>1-800-273-0557</td></tr>
    </tbody>
</table>

<h2 id="case-studies">7. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Portland ER surprise bill eliminated under ORS 743B.287</h3>
    <p>A Portland patient treated at an in-network hospital ER received a $3,200 bill from an out-of-network emergency physician. The patient&rsquo;s insurer had paid $420 (the in-network rate); the provider billed the patient for the $2,780 difference. This is prohibited under ORS 743B.287.</p>
    <p>The patient filed a complaint with the Oregon Division of Financial Regulation. The complaint was resolved in 18 days, with the provider required to write off the balance. <strong>Total savings: $2,780.</strong></p>
</div>

<div class="case-study">
    <h3>OHSU charity care approved for Eugene resident</h3>
    <p>An uninsured Eugene resident earning $38,000/year (261% FPL) received a $22,400 bill after surgery at OHSU for a ruptured appendix. The patient applied for OHSU&rsquo;s financial assistance program, which follows the state minimum discounts.</p>
    <p>At 261% FPL, the patient qualified for a 75% discount, the state minimum at that income. <strong>Bill reduced from $22,400 to $5,600. Savings: $16,800.</strong></p>
</div>

<div class="case-study">
    <h3>Out-of-network specialist dispute resolved with a state complaint</h3>
    <p>A Salem patient received non-emergency knee surgery at an in-network Legacy Health facility. An out-of-network assistant surgeon billed $1,850 beyond the patient&rsquo;s in-network cost-sharing. The patient had not chosen this surgeon and called the Oregon Division of Financial Regulation.</p>
    <p>The patient filed a complaint that cited ORS 743B.287, and the provider dropped the extra charge. <strong>Patient owed only their $250 in-network specialist copay &mdash; savings of $1,600.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does Oregon have surprise billing protections?</h3>
        <p>Yes. ORS 743B.287 limits you to in-network cost-sharing for emergency care and for care at an in-network facility, unless you chose the out-of-network provider for non-emergency care. File complaints with the Oregon Division of Financial Regulation at dfr.oregon.gov or 1-888-877-4894.</p>
    </div>
    <div class="faq-item">
        <h3>How do I get free help disputing a medical bill in Oregon?</h3>
        <p>Call the <a href="https://dfr.oregon.gov/help/complaints-licenses/Pages/file-complaint.aspx" target="_blank" rel="noopener">Oregon Division of Financial Regulation</a> at 1-888-877-4894. It takes insurance complaints at no cost and checks whether your insurer followed Oregon rules. For hospital financial assistance, call the hospital&rsquo;s financial assistance office.</p>
    </div>
    <div class="faq-item">
        <h3>What income qualifies for Oregon hospital charity care?</h3>
        <p>Nonprofit hospitals must give free care up to 200% FPL (about $29,160 for a single person in 2026). The minimum discount is 75% up to 300% FPL, 50% up to 350% FPL, and 25% up to 400% FPL. You can qualify even if you have insurance. Ask for the hospital&rsquo;s financial assistance application.</p>
    </div>
    <div class="faq-item">
        <h3>How do I file a complaint about a hospital bill in Oregon?</h3>
        <p>For insurance and balance billing disputes, contact the Oregon Division of Financial Regulation at 1-888-877-4894. If a hospital denies financial assistance, appeal to the hospital first, then contact the Oregon Health Authority hospital program. For billing fraud, contact the Oregon DOJ Consumer Protection Hotline at 1-877-877-9392.</p>
    </div>
    <div class="faq-item">
        <h3>Are Oregon hospital prices public?</h3>
        <p>Yes. All Oregon hospitals must comply with CMS price transparency rules and post machine-readable price files. Oregon also requires hospitals to publish their Financial Assistance Policies online. Use BillKarma&rsquo;s <a href="/hospitals/">hospital directory</a> to compare Oregon hospital billing grades and markups.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.oregonlegislature.gov/bills_laws/ors/ors743B.html" target="_blank" rel="noopener">Oregon Revised Statutes 743B.287 and 743B.292: Surprise Billing Bans</a></li>
    <li><a href="https://www.oregonlegislature.gov/bills_laws/ors/ors442.html" target="_blank" rel="noopener">Oregon Revised Statutes 442.614 and 442.615: Hospital Financial Assistance</a></li>
    <li><a href="https://www.oregonlegislature.gov/bills_laws/ors/ors646A.html" target="_blank" rel="noopener">Oregon Revised Statutes 646A.677: Medical Debt Collection</a></li>
    <li><a href="https://www.oregon.gov/oha/HPA/ANALYTICS/HospitalReporting/Hospital%20financial%20assistance%20notice%20for%20patients.pdf" target="_blank" rel="noopener">Oregon Health Authority: Hospital Financial Assistance Information for Patients</a></li>
    <li><a href="https://dfr.oregon.gov/help/complaints-licenses/Pages/file-complaint.aspx" target="_blank" rel="noopener">Oregon Division of Financial Regulation: File a Complaint</a></li>
    <li><a href="https://www.cms.gov/priorities/key-initiatives/hospital-price-transparency" target="_blank" rel="noopener">CMS: Hospital Price Transparency</a></li>
    <li><a href="https://www.kff.org/private-insurance/surprise-medical-bills-new-protections-for-consumers-take-effect-in-2022/" target="_blank" rel="noopener">KFF: Surprise Medical Bills: New Protections for Consumers</a></li>
    <li><a href="https://www.healthcare.gov/glossary/federal-poverty-level-fpl/" target="_blank" rel="noopener">HHS: 2026 Federal Poverty Level Guidelines</a></li>
</ul>
""",
})
