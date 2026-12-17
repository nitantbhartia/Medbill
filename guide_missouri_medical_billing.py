"""Guide: Missouri Medical Billing Rights: State Laws and Patient Protections."""

from guides import register, _embed

register("missouri-medical-billing", {
    "title": "Missouri Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Learn 7 patient rights, MO HealthNet Medicaid eligibility, charity care options, and how to dispute your bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-17",
    "author": "BillKarma Team",
    "category": "Patient Rights",
    "faqs": [
        {
            "q": "Does Missouri have state surprise billing protections?",
            "a": "Yes. Missouri has a state law for emergency visits to in-network hospitals (RSMo 376.690). If an out-of-network doctor treats you there, from the time you arrive with an emergency until you are discharged, you owe only your in-network cost-sharing. The federal No Surprises Act (NSA) goes further. It covers emergency care at any hospital and most out-of-network care at in-network facilities. File NSA complaints with the Missouri Department of Commerce and Insurance (DCI) or the CMS No Surprises Help Desk at 1-800-985-3059.",
        },
        {
            "q": "Who qualifies for MO HealthNet (Missouri Medicaid) after the 2021 expansion?",
            "a": "Missouri voters approved Medicaid expansion (Amendment 2) in August 2020, and the state began processing applications in October 2021. MO HealthNet now covers adults aged 19&ndash;64 with household incomes up to 138% of the Federal Poverty Level &mdash; roughly $22,025 for a single person or $45,540 for a family of four in 2026. Children qualify at higher income levels. Apply online at mydss.mo.gov or at a local Missouri Family Support Division office. Coverage can go back up to 3 months before you apply. For applications on or after January 1, 2027, that drops to 1 month for expansion adults and 2 months for other groups.",
        },
        {
            "q": "Do Missouri nonprofit hospitals have to provide free or reduced-cost care?",
            "a": "Yes. All nonprofit hospitals in Missouri must comply with IRS 501(r) rules, which require a written Financial Assistance Policy (FAP), plain-language summary, and application form. We did not find a Missouri law that sets charity care income limits. Each hospital sets its own, so ask about help with large medical bills even if you earn more.",
        },
        {
            "q": "How do I dispute a medical bill with BJC HealthCare or Mercy in Missouri?",
            "a": "Start by requesting a complete itemized bill in writing. Then compare each CPT code to Medicare rates using BillKarma&rsquo;s free calculator. For BJC and Mercy (both nonprofits), apply for their Financial Assistance Program before disputing charges &mdash; it can eliminate the bill entirely for qualifying patients. Submit a written dispute identifying specific overcharges, with Medicare rate comparisons as supporting evidence. If the hospital does not respond within 30 days, escalate to the Missouri DCI or the Missouri Attorney General&rsquo;s Consumer Protection Division.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Missouri?",
            "a": "Missouri has a 10-year statute of limitations for written contracts (RSMo 516.110), which includes most hospital bills where you signed a financial responsibility form. For other contracts, such as oral agreements, it is 5 years (RSMo 516.120). After that, you can raise the time limit as a defense if you are sued. A promise to pay counts as restarting the clock only if it is in a signed writing (RSMo 516.320), but a payment can also affect it. Check the dates before paying any old medical debt.",
        },
    ],
    "body": f"""
<p class="lead">Missouri did not open its Medicaid expansion until October 2021, and MO HealthNet (Missouri Medicaid) still covers only a fraction of the uninsured population. But state and federal laws give Missouri patients real tools to fight back: a state surprise billing law for emergencies, the federal No Surprises Act, mandatory nonprofit hospital charity care under IRS 501(r), MO HealthNet for adults up to 138% FPL, and Missouri Legal Aid for low-income patients who need advocacy help.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#mo-healthnet">MO HealthNet: Missouri Medicaid after the 2021 expansion</a></li>
        <li><a href="#charity-care">Nonprofit hospital charity care in Missouri</a></li>
        <li><a href="#surprise-billing">Surprise billing protections in Missouri</a></li>
        <li><a href="#pricing">Missouri hospital pricing data</a></li>
        <li><a href="#rights">Missouri patient rights at a glance</a></li>
        <li><a href="#complaints">Filing complaints in Missouri</a></li>
        <li><a href="#how-to-dispute">How to dispute a Missouri medical bill</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="mo-healthnet">1. MO HealthNet: Missouri Medicaid after the 2021 expansion</h2>

<p>Missouri voters approved Medicaid expansion (Amendment 2) in August 2020, and the state <a href="https://dss.mo.gov/adult-medicaid-expansion-faqs-providers-0" target="_blank" rel="noopener">began processing applications in October 2021</a>. This opened coverage to an estimated 275,000 additional Missourians. Adults with household incomes up to <strong>138% FPL</strong> now qualify &mdash; roughly $22,025 for a single person and $45,540 for a family of four in 2026.</p>

<p>If you have an unpaid Missouri hospital bill, apply for MO HealthNet immediately. Coverage can go back up to 3 months, which may cover the visit that led to your bill. Apply soon: for applications on or after January 1, 2027, <a href="https://dss.mo.gov/hr1-implementation" target="_blank" rel="noopener">that drops to 1 month</a> for expansion adults and 2 months for other groups. Apply at <a href="https://mydss.mo.gov" target="_blank" rel="noopener">mydss.mo.gov</a> or through the hospital&rsquo;s financial counselor.</p>

<table>
    <caption>MO HealthNet (Medicaid) eligibility categories and income limits (2026)</caption>
    <thead>
        <tr><th>Eligibility group</th><th>Income limit (% FPL)</th><th>Single person annual limit</th><th>Family of 4 annual limit</th></tr>
    </thead>
    <tbody>
        <tr><td>Adults 19&ndash;64 (expansion)</td><td>138% FPL</td><td>$22,025</td><td>$45,540</td></tr>
        <tr><td>Pregnant women</td><td>196% FPL</td><td>$31,282</td><td>$64,680</td></tr>
        <tr><td>Children (0&ndash;18)</td><td>150% FPL</td><td>$23,940</td><td>$49,500</td></tr>
        <tr><td>Infants (0&ndash;1)</td><td>196% FPL</td><td>$31,282</td><td>$64,680</td></tr>
        <tr><td>Seniors and disabled (SSI-related)</td><td>Varies by program</td><td>Contact DSS</td><td>Contact DSS</td></tr>
        <tr><td>Adults above 138% FPL</td><td>Not eligible (see ACA marketplace)</td><td>&mdash;</td><td>&mdash;</td></tr>
    </tbody>
</table>

<p><em>FPL figures reflect 2026 HHS guidelines. Verify current thresholds at <a href="https://mydss.mo.gov" target="_blank" rel="noopener">mydss.mo.gov</a>.</em></p>

<p>Missouri residents above 138% FPL can apply for ACA marketplace plans at healthcare.gov. Premium tax credits are available for incomes up to approximately 400% FPL, and cost-sharing reductions apply up to 250% FPL during open enrollment (November&ndash;January).</p>

<h2 id="charity-care">2. Nonprofit hospital charity care in Missouri</h2>

<p>We did not find a Missouri law that sets charity care income limits for hospitals. However, all nonprofit hospitals &mdash; which make up the majority of Missouri&rsquo;s hospital market, including BJC HealthCare, Mercy, SSM Health, and CoxHealth &mdash; must comply with IRS 501(r). Under these rules, nonprofit hospitals must maintain a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written Financial Assistance Policy (FAP)</a> and cannot charge FAP-eligible patients more than the amounts generally billed (AGB) to insured patients.</p>

<p><strong>Each hospital sets its own income limits.</strong> Some policies also help people with higher incomes whose medical bills are very large. Ask the hospital for its policy and read the rules on large medical expenses.</p>

<table>
    <caption>Income limits in Missouri hospital policies</caption>
    <thead>
        <tr><th>Hospital system</th><th>Free care up to</th><th>Discounts up to</th></tr>
    </thead>
    <tbody>
        <tr><td><a href="https://www.bjc.org/sites/bjc/files/2026-02/3259250-Financial-Assistance-Policy-Large.pdf" target="_blank" rel="noopener">BJC HealthCare</a> (includes Barnes-Jewish)</td><td>200% FPL</td><td>300% FPL</td></tr>
        <tr><td><a href="https://www.mercy.net/patients-visitors/billing/financial-assistance/" target="_blank" rel="noopener">Mercy</a></td><td>200% FPL</td><td>300% FPL</td></tr>
        <tr><td><a href="https://www.ssmhealth.com/SSMHealth/media/Documents/patients-and-visitors/financial-assistance/english-charity-care.pdf" target="_blank" rel="noopener">SSM Health</a></td><td>200% FPL</td><td>400% FPL</td></tr>
        <tr><td><a href="https://www.coxhealth.com/patients-and-visitors/financial-assistance/schedule-2/" target="_blank" rel="noopener">CoxHealth</a> (Springfield)</td><td>None listed; 95% off up to 100% FPL</td><td>300% FPL; 600% FPL for very large bills</td></tr>
        <tr><td><a href="https://www.childrensmercy.org/siteassets/media-documents-for-depts-section/documents-for-your-visit/billing-and-insurance/financial-assistance-income-guidelines.pdf" target="_blank" rel="noopener">Children&rsquo;s Mercy</a> (Kansas City)</td><td>300% FPL</td><td>None listed</td></tr>
        <tr><td><a href="https://www.muhealth.org/billing/financial-assistance" target="_blank" rel="noopener">MU Health Care</a> hospital bills</td><td>250% FPL</td><td>400% FPL</td></tr>
        <tr><td>MU Health Care doctor bills</td><td>150% FPL</td><td>250% FPL</td></tr>
    </tbody>
</table>

<p><em>Read from each hospital&rsquo;s own policy in December 2026. Many also look at savings, where you live, or whether you have insurance. Policies change, so ask for the current one before you apply.</em></p>

<div class="key-takeaway">
    <strong>Think you might qualify for charity care at a Missouri hospital?</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we identify your likely eligibility, flag charges above Medicare rates, and draft a charity care application letter with the right income documentation checklist.
</div>

<h2 id="surprise-billing">3. Surprise billing protections in Missouri</h2>

<p>Missouri has its own law for emergency visits, <a href="https://revisor.mo.gov/main/OneSection.aspx?section=376.690" target="_blank" rel="noopener">RSMo 376.690</a>. It applies when you go to an in-network hospital with an emergency and an out-of-network doctor treats you. From the time you arrive until you are discharged, that doctor can bill you only your in-network cost-sharing. If the doctor and insurer disagree on payment, they go to arbitration. You do not have to take part.</p>

<p>The federal No Surprises Act (NSA), effective January 1, 2022, goes further. It covers employer-sponsored plans and ACA marketplace plans. Key protections:</p>

<ul>
    <li><strong>Emergency services:</strong> Any out-of-network provider treating you in an emergency cannot charge more than your in-network cost-sharing. This covers both emergency physicians and facility charges at out-of-network ERs.</li>
    <li><strong>Non-emergency care at in-network facilities:</strong> If your surgeon, hospital, and most providers are in-network but an anesthesiologist, radiologist, or assistant surgeon is out-of-network &mdash; and you did not actively choose that provider &mdash; the NSA prohibits balance billing. You owe only your in-network cost-sharing.</li>
    <li><strong>Consent exception:</strong> Some providers can balance bill for scheduled care if they give you written notice and you sign a consent form. Ancillary providers, such as anesthesiologists and radiologists, cannot ask you to do this.</li>
    <li><strong>Good Faith Estimate:</strong> Uninsured and self-pay patients are entitled to a Good Faith Estimate of expected charges before any scheduled service. Request it at least 3 business days in advance.</li>
</ul>

<p>To file an NSA complaint in Missouri, contact the <strong>Missouri Department of Commerce and Insurance (DCI)</strong> at <a href="https://insurance.mo.gov" target="_blank" rel="noopener">insurance.mo.gov</a> or the federal CMS No Surprises Help Desk at 1-800-985-3059.</p>

<h2 id="pricing">4. Missouri hospital pricing data</h2>

<p>List prices vary widely between Missouri hospitals, so compare each charge on your bill with the Medicare rate.</p>

{_embed(mode="markup", title="Compare your Missouri hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup.", height="420")}

<p>Check your specific Missouri hospital&rsquo;s markup, charity care grade, and price transparency compliance in our <a href="/hospitals/">hospital directory</a>.</p>

<h2 id="rights">5. Missouri patient rights at a glance</h2>

<table>
    <caption>Missouri patient billing rights &mdash; key protections and how to enforce them</caption>
    <thead>
        <tr><th>Right</th><th>Source</th><th>How to enforce</th></tr>
    </thead>
    <tbody>
        <tr><td>Request and receive itemized bill</td><td>Good practice; we did not find a Missouri statute that requires it</td><td>Written request to billing dept.; keep a copy</td></tr>
        <tr><td>Charity care at nonprofit hospitals</td><td>IRS 501(r) / 501(c)(3)</td><td>Request FAP application; file IRS Form 13909 if FAP is denied</td></tr>
        <tr><td>No balance billing for emergency care (commercial)</td><td>RSMo 376.690 (in-network hospitals) and the federal No Surprises Act</td><td>File with MO DCI or CMS Help Desk 1-800-985-3059</td></tr>
        <tr><td>No balance billing at in-network facility (no consent)</td><td>Federal No Surprises Act (2022)</td><td>File with MO DCI or CMS Help Desk</td></tr>
        <tr><td>Good Faith Estimate before scheduled care (uninsured)</td><td>Federal No Surprises Act (2022)</td><td>Request in writing 3+ business days before service</td></tr>
        <tr><td>MO HealthNet Medicaid eligibility screening</td><td>Missouri DSS Medicaid policy</td><td>Ask financial counselor; apply at mydss.mo.gov</td></tr>
        <tr><td>FDCPA protections for third-party debt collectors</td><td>Federal FDCPA</td><td>Send debt validation letter; file with MO AG Consumer Protection</td></tr>
    </tbody>
</table>

<h2 id="complaints">6. Filing complaints in Missouri</h2>

<p>Missouri has several agencies that handle medical billing and insurance complaints:</p>

<h3>Missouri Department of Commerce and Insurance (DCI)</h3>
<p>The DCI regulates commercial health insurance plans sold in Missouri. File a complaint if your insurer denied a covered claim, is not applying the No Surprises Act correctly, or is not counting payments toward your deductible or out-of-pocket maximum. File online at <a href="https://insurance.mo.gov" target="_blank" rel="noopener">insurance.mo.gov</a> or call 573-751-4126.</p>

<h3>Missouri Department of Social Services (DSS)</h3>
<p>For MO HealthNet (Medicaid) billing errors, denied claims, or enrollment problems, contact the Missouri DSS Family Support Division at <a href="https://mydss.mo.gov" target="_blank" rel="noopener">mydss.mo.gov</a> or 855-373-4636.</p>

<h3>Missouri Attorney General &mdash; Consumer Protection Division</h3>
<p>For billing fraud, deceptive collection practices, or hospitals that violate their own Financial Assistance Policy, file a complaint with the Missouri AG at <a href="https://ago.mo.gov/consumer-complaints" target="_blank" rel="noopener">ago.mo.gov/consumer-complaints</a> or call 1-800-392-8222.</p>

<h3>Missouri Legal Aid</h3>
<p>Low-income Missouri patients facing lawsuits, wage garnishment, or liens from hospital debt can contact Legal Services of Eastern Missouri (314-534-4200), Legal Aid of Western Missouri (816-474-6750), or the Missouri Bar Lawyer Referral Service (573-636-3635) for free or reduced-cost legal assistance.</p>

<div class="key-takeaway">
    <strong>Use BillKarma&rsquo;s free calculator</strong> to compare every line item on your Missouri hospital bill to the Medicare rate. <a href="/calculator">Open the calculator</a> &mdash; any charge above 4&times; Medicare is a strong target for negotiation.
</div>

<h2 id="how-to-dispute">7. How to dispute a Missouri medical bill</h2>

<h3>Step 1: Request an itemized bill in writing</h3>
<p>Call the billing department and confirm your request in writing by email or certified mail. We did not find a Missouri law that sets a deadline, but most hospitals will respond within 10&ndash;15 business days. Your itemized bill should list every CPT code, revenue code, description, quantity, unit price, and total.</p>

<h3>Step 2: Compare charges to Medicare rates</h3>
<p>Use the <a href="/calculator">BillKarma calculator</a> to look up the Medicare rate for each CPT code. Flag duplicate charges (same CPT code billed more than once) and charges for services not documented in your medical records.</p>

<h3>Step 3: Apply for financial assistance first</h3>
<p>If you are uninsured or underinsured, apply for the hospital&rsquo;s FAP before disputing charges. Nonprofit hospitals cannot pursue aggressive collections while your application is under review. Submit proof of income and any documentation of extraordinary expenses. If you earn too much for the standard limits, ask if the policy helps with very large medical bills.</p>

<h3>Step 4: Send a formal written dispute</h3>
<p>Write a formal dispute letter citing specific line items, CPT codes, Medicare rate comparisons, and any duplicate or unsupported charges. Send by certified mail with return receipt to the hospital billing department. Request a response within 30 days. Keep copies of everything.</p>

<h3>Step 5: Escalate if the hospital does not respond</h3>
<ul>
    <li><strong>NSA violation / insurance complaint:</strong> <a href="https://insurance.mo.gov" target="_blank" rel="noopener">Missouri DCI</a> (573-751-4126)</li>
    <li><strong>MO HealthNet billing error:</strong> Missouri DSS at 855-373-4636</li>
    <li><strong>Billing fraud / deceptive practices:</strong> Missouri AG Consumer Protection at 1-800-392-8222</li>
    <li><strong>Need legal help:</strong> Missouri Legal Aid or Missouri Bar Referral Service (573-636-3635)</li>
</ul>

<p>Our <a href="/guides/dispute-bill/">bill dispute guide</a> has sample letter templates and step-by-step instructions.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does Missouri have state surprise billing protections?</h3>
        <p>Yes. Missouri has a state law for emergency visits to in-network hospitals (RSMo 376.690). If an out-of-network doctor treats you there, from the time you arrive with an emergency until you are discharged, you owe only your in-network cost-sharing. The federal No Surprises Act also covers emergency care at any hospital and most out-of-network care at in-network facilities. File complaints with the Missouri DCI (573-751-4126) or the CMS No Surprises Help Desk (1-800-985-3059).</p>
    </div>

    <div class="faq-item">
        <h3>Who qualifies for MO HealthNet after the 2021 expansion?</h3>
        <p>Voters approved expansion in August 2020, and the state began processing applications in October 2021. Adults 19&ndash;64 qualify at incomes up to 138% FPL &mdash; about $22,025 for a single person or $45,540 for a family of four in 2026. Apply at <a href="https://mydss.mo.gov" target="_blank" rel="noopener">mydss.mo.gov</a> or through a hospital financial counselor. Coverage can go back up to 3 months. For applications on or after January 1, 2027, that drops to 1 month for expansion adults.</p>
    </div>

    <div class="faq-item">
        <h3>Do Missouri nonprofit hospitals have to provide free or reduced-cost care?</h3>
        <p>Yes. All nonprofit hospitals must comply with IRS 501(r), requiring a written Financial Assistance Policy and application available in the billing office and online. Each hospital sets its own income limits. Ask whether the policy also helps people with very large medical bills.</p>
    </div>

    <div class="faq-item">
        <h3>How do I dispute a bill with BJC HealthCare or Mercy in Missouri?</h3>
        <p>Request an itemized bill in writing, then compare each charge to Medicare rates using our <a href="/calculator">free calculator</a>. Apply for the hospital&rsquo;s financial assistance program before disputing &mdash; it may eliminate the bill entirely. Send a written dispute identifying specific overcharges with Medicare rate comparisons. Escalate to the Missouri DCI or Missouri AG if the hospital does not respond within 30 days.</p>
    </div>

    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in Missouri?</h3>
        <p>Missouri has a 10-year statute of limitations for written agreements to pay money (<a href="https://revisor.mo.gov/main/OneSection.aspx?section=516.110" target="_blank" rel="noopener">RSMo 516.110</a>) &mdash; which covers most hospital bills where you signed a financial responsibility form. For other contracts, it is <a href="https://revisor.mo.gov/main/OneSection.aspx?section=516.120" target="_blank" rel="noopener">5 years (RSMo 516.120)</a>. After that, you can raise the time limit as a defense if you are sued. A payment or a signed, written promise may affect the clock, so check the dates before paying old medical debt.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://mydss.mo.gov" target="_blank" rel="noopener">Missouri Department of Social Services: MO HealthNet / Medicaid Eligibility and Applications</a></li>
    <li><a href="https://insurance.mo.gov" target="_blank" rel="noopener">Missouri Department of Commerce and Insurance: Consumer Complaints and Insurance Resources</a></li>
    <li><a href="https://ago.mo.gov/consumer-complaints" target="_blank" rel="noopener">Missouri Attorney General: Consumer Protection Division Complaints</a></li>
    <li><a href="https://www.irs.gov/charities-non-profits/community-health-needs-assessment-for-charitable-hospital-organizations-section-501r3" target="_blank" rel="noopener">IRS: Section 501(r) Requirements for Charitable Hospitals</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Patient Protections and Complaint Process</a></li>
    <li><a href="https://revisor.mo.gov/main/OneSection.aspx?section=516.110" target="_blank" rel="noopener">RSMo 516.110: Missouri Statute of Limitations &mdash; Written Contracts (10 years)</a></li>
    <li><a href="https://revisor.mo.gov/main/OneSection.aspx?section=516.120" target="_blank" rel="noopener">RSMo 516.120: Other contracts (5 years)</a></li>
    <li><a href="https://revisor.mo.gov/main/OneSection.aspx?section=376.690" target="_blank" rel="noopener">RSMo 376.690: Unanticipated out-of-network care</a></li>
    <li><a href="https://dss.mo.gov/hr1-implementation" target="_blank" rel="noopener">Missouri DSS: H.R. 1 Medicaid changes, including retroactive coverage</a></li>
    <li><a href="https://www.kff.org/medicaid/medicaid-and-chip-eligibility-enrollment-and-renewal-policies-as-states-prepare-for-major-medicaid-policy-changes/" target="_blank" rel="noopener">KFF: Medicaid and CHIP Eligibility, Enrollment, and Renewal Policies</a></li>
</ul>
""",
})
