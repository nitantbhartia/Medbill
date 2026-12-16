"""Guide: Medical Billing Errors: 2026 Statistics, Types, and What They Cost You."""

from guides import register, _embed

register("medical-billing-errors-statistics-2026", {
    "title": "Medical Billing Errors: How Common Are They in 2026?",
    "meta_description": "What the evidence says about medical billing errors: federal audit results, a national patient survey, and why the 80% claim has no study behind it.",
    "published": "2026-02-27",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Billing Basics",
    "faqs": [
        {
            "q": "What percentage of medical bills contain errors?",
            "a": "No one has a reliable national figure. The often-quoted 80% is a billing advocates' estimate, and we could not find a published study behind it. The best official measure covers Original Medicare: CMS estimated that 6.55% of payments in fiscal year 2025, or $28.83 billion, were improper. Improper includes missing paperwork, so it is not the same as overcharged.",
        },
        {
            "q": "How much do billing errors cost patients each year?",
            "a": "There is no reliable national total for patients. CMS estimated $28.83 billion in improper Original Medicare payments in fiscal year 2025, but that counts payments that did not meet program requirements, including ones with missing paperwork. It does not measure what patients overpaid.",
        },
        {
            "q": "What is the most common type of medical billing error?",
            "a": "No national count ranks them. Common ones to check for are duplicate charges, upcoding (billing a higher-level service than the record supports), unbundling, wrong quantities, wrong patient or insurance information, and charges for services you did not receive.",
        },
        {
            "q": "What happens if I dispute a billing error?",
            "a": "Your odds are good if the mistake is real. In a 2023 national survey published in JAMA Health Forum, 74% of people who contacted a billing office about a mistake said it was corrected. Point to the specific line, date and code, and ask for a written answer.",
        },
        {
            "q": "Do I need a professional billing advocate to dispute an error?",
            "a": "Not for most errors. Simple mistakes like duplicate charges, wrong patient information, and math errors can usually be resolved with a single phone call to the billing department. For complex disputes involving upcoding, unbundling, or large dollar amounts, a professional advocate can help — but tools like BillKarma can flag the same errors automatically so you know exactly what to dispute and why.",
        },
        {
            "q": "Which types of medical bills should I check most carefully?",
            "a": "Long or complex ones: emergency room visits, surgery and multi-day hospital stays. They have more line items and more codes, so there are more places for a mistake. We found no reliable error rate by type of care.",
        },
    ],
    "body": f"""
<p class="lead">You may have read that 80% of medical bills contain errors. That figure is an estimate from billing advocates, and <strong>we could not find a published study behind it</strong>. Better evidence exists, and it is still a good reason to check your bill: in a national survey, <strong>74% of people who contacted a billing office about a mistake said it was corrected</strong>. Here is what the data does and does not show.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#key-statistics">Key statistics at a glance</a></li>
        <li><a href="#common-errors">10 common billing errors</a></li>
        <li><a href="#error-rates-by-care">Which bills to check first</a></li>
        <li><a href="#who-catches">How many people speak up</a></li>
        <li><a href="#financial-impact">What an error can cost</a></li>
        <li><a href="#check-your-bill">How to check your bill for errors</a></li>
        <li><a href="#dispute-outcomes">What happens when you dispute</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="key-statistics">1. Key statistics at a glance</h2>

<p>These figures come from pages we opened and read. Each one measures something different, so read the last column too.</p>

<table>
    <thead>
        <tr><th>Finding</th><th>Figure</th><th>What it does and does not mean</th></tr>
    </thead>
    <tbody>
        <tr><td>Original Medicare payments that were improper, fiscal year 2025 (<a href="https://www.cms.gov/newsroom/fact-sheets/fiscal-year-2025-improper-payments-fact-sheet" target="_blank" rel="noopener">CMS</a>)</td><td><strong>6.55%</strong> ($28.83 billion)</td><td>Payments that did not meet program requirements. Missing paperwork counts, so this is not an overcharge rate.</td></tr>
        <tr><td>Medicare office and hospital visit claims coded wrong in 2010 (<a href="https://oig.hhs.gov/reports/all/2014/improper-payments-for-evaluation-and-management-services-cost-medicare-billions-in-2010/" target="_blank" rel="noopener">HHS Inspector General</a>)</td><td><strong>42%</strong></td><td>Includes codes that were too low as well as too high. The data is old.</td></tr>
        <tr><td>People who reported a billing mistake and said it was corrected (<a href="https://schaeffer.usc.edu/research/challenging-medical-bills-cost-study/" target="_blank" rel="noopener">USC Schaeffer Center</a>)</td><td><strong>74%</strong></td><td>A 2023 national survey, based on what patients reported.</td></tr>
        <tr><td>People who tried to negotiate and said the price dropped (same survey)</td><td><strong>62%</strong></td><td>Also self-reported.</td></tr>
        <tr><td>People who said they could not afford a bill, asked, and got some relief (same survey)</td><td><strong>76%</strong></td><td>Also self-reported. The survey counted any form of relief.</td></tr>
    </tbody>
</table>

<h3>What about the 80% claim?</h3>

<p>You will see claims that 80%, 49% or 30% of medical bills contain errors, or that errors cost patients $210 billion a year. We looked for the studies behind them and could not find one that supports the number for ordinary patients&rsquo; bills. We have removed those figures from this guide.</p>

<div class="key-takeaway">
    <strong>Think your bill might be wrong?</strong> <a href="/scan">Upload your bill to BillKarma</a> and we&rsquo;ll automatically flag duplicate charges, upcoding, unbundling, and charges that exceed the Medicare rate &mdash; in minutes, not hours.
</div>

<h2 id="common-errors">2. 10 common billing errors</h2>

<p>Some errors are easy to spot and others take a closer look at the codes. These are the ones worth checking for. The order is not a ranking.</p>

<table>
    <thead>
        <tr>
            <th>Error Type</th>
            <th>What It Means</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Upcoding</strong></td>
            <td>Billing a higher-level service code than the care actually warranted</td>
        </tr>
        <tr>
            <td><strong>Duplicate charges</strong></td>
            <td>Same service or supply billed more than once</td>
        </tr>
        <tr>
            <td><strong>Unbundling</strong></td>
            <td>Billing component procedures separately instead of using the correct bundled code</td>
        </tr>
        <tr>
            <td><strong>Wrong patient information</strong></td>
            <td>Incorrect name, DOB, insurance ID, or group number causing claim denials</td>
        </tr>
        <tr>
            <td><strong>Incorrect quantity</strong></td>
            <td>Billing for more units, doses, or supplies than were actually administered</td>
        </tr>
        <tr>
            <td><strong>Services not rendered</strong></td>
            <td>Charges for consultations, tests, or medications that never occurred</td>
        </tr>
        <tr>
            <td><strong>Incorrect modifier usage</strong></td>
            <td>Wrong or missing CPT modifiers that change how a service is priced or processed</td>
        </tr>
        <tr>
            <td><strong>Wrong date of service</strong></td>
            <td>Charges dated on a day the patient was not present or had been discharged</td>
        </tr>
        <tr>
            <td><strong>Balance billing violations</strong></td>
            <td>Out-of-network providers billing beyond what the No Surprises Act or state law allows</td>
        </tr>
        <tr>
            <td><strong>Coordination of benefits errors</strong></td>
            <td>When a patient has two insurance plans and the billing order is wrong or one plan is not billed</td>
        </tr>
    </tbody>
</table>

<h3>Error 1: Upcoding &mdash; the biggest dollar-impact error</h3>

<p>Upcoding is the single most costly billing error for patients. It means your visit or procedure was billed at a higher complexity level than the care you actually received. The most common example is ER visit level coding:</p>

<table>
    <thead>
        <tr>
            <th>ER Visit Level</th>
            <th>CPT Code</th>
            <th>Medicare Rate (2026)</th>
            <th>Typical Hospital Charge</th>
        </tr>
    </thead>
    <tbody>
        <tr><td>Level 3 (moderate)</td><td>99283</td><td>$106</td><td>$900&ndash;$1,800</td></tr>
        <tr><td>Level 4 (high severity)</td><td>99284</td><td>$176</td><td>$1,800&ndash;$3,200</td></tr>
        <tr><td>Level 5 (life-threatening)</td><td>99285</td><td>$227</td><td>$2,800&ndash;$5,000+</td></tr>
    </tbody>
</table>

<p>If you visited the ER for a straightforward issue (sprained ankle, minor laceration, UTI) and were billed at Level 4 or 5, request a coding review.</p>

<h3>Error 2: Duplicate charges &mdash; the most frequent error</h3>

<p>Duplicate charges are the error type patients encounter most often, especially on multi-day inpatient stays. They happen when different hospital departments independently log the same service: the lab bills a CBC and the floor nurse&rsquo;s charting system also generates a CBC charge for the same day. IV medications, daily labs, and routine supplies are the most frequently duplicated items. Sorting your itemized bill by date and CPT code makes duplicates immediately visible.</p>

<h3>Error 3: Unbundling &mdash; hidden overcharges in procedure bills</h3>

<p>Unbundling inflates your bill by breaking a single procedure into its component parts and billing each one separately. CMS publishes over 200,000 NCCI code pairs specifically to prevent this. A common example: a colonoscopy with biopsy should be billed as CPT 45380 (Medicare rate: $198), but unbundling would bill the colonoscopy and biopsy as separate line items with separate charges totaling more than the bundled rate. BillKarma&rsquo;s analyzer checks every bill against the NCCI edit list automatically. Learn more about unbundling and other common hospital billing errors in our <a href="/guides/common-hospital-billing-errors/">hospital billing errors guide</a>.</p>

<div class="key-takeaway">
    <strong>See exactly what Medicare pays for any procedure.</strong> Use our <a href="/calculator">Medicare rate calculator</a> to look up the benchmark rate for any CPT code on your bill &mdash; then compare it to what you were charged.
</div>

{_embed(mode="markup", title="Check if your charge looks right", subtitle="Enter a CPT code and the amount you were charged to compare against Medicare rates.", height="420")}

<h2 id="error-rates-by-care">3. Which bills to check first</h2>

<p>We found no reliable error rate by type of care. But longer, more complex bills have more lines and more codes, so there are more places for a mistake:</p>

<table>
    <thead>
        <tr><th>Care type</th><th>What to look for</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Emergency room</strong></td><td>A visit level higher than your record supports</td></tr>
        <tr><td><strong>Inpatient surgery</strong></td><td>Unbundled codes and duplicate charges</td></tr>
        <tr><td><strong>Outpatient procedures</strong></td><td>Wrong modifiers and facility fees</td></tr>
        <tr><td><strong>Lab and pathology</strong></td><td>Duplicate charges and wrong quantities</td></tr>
        <tr><td><strong>Imaging (MRI, CT, X-ray)</strong></td><td>Wrong code, such as with or without contrast</td></tr>
    </tbody>
</table>

<p>Start with emergency room bills. The visit level (CPT 99281&ndash;99285) depends on judgment, and it sets a large part of the price.</p>

<p>Surgical bills have many separate parts: the surgeon&rsquo;s professional fee, the anesthesia fee, the facility fee, individual supply charges, recovery room charges, and post-operative care. Each component is an opportunity for an error &mdash; or an opportunity to unbundle what should be a single charge into several.</p>

<h2 id="who-catches">4. How many people speak up</h2>

<p>In the <a href="https://schaeffer.usc.edu/research/challenging-medical-bills-cost-study/" target="_blank" rel="noopener">USC survey</a>, about 1 in 5 people said they had recently received a bill they disagreed with or could not afford. About 6 in 10 of them contacted the billing office. Of those who called about a mistake, 74% said it was corrected.</p>

<div class="key-takeaway">
    <strong>Check before you pay.</strong> <a href="/scan">Upload your bill to BillKarma</a> to compare each line with Medicare rates and look for duplicates and unbundled codes.
</div>

<h2 id="financial-impact">5. What an error can cost</h2>

<p>The cost depends on the line that is wrong. A duplicate lab test may add a small amount, while a wrong surgery or visit code can change the bill by hundreds or thousands of dollars. These examples show how that works.</p>

<h3>Case study: ER visit for a child&rsquo;s broken arm</h3>

<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>The Carter family &mdash; Austin, Texas</h3>
    <p>Their 8-year-old fell off a swing and broke her forearm. The ER visit included an X-ray (CPT 73060), a splint application (CPT 29125), and a prescription for ibuprofen. Time in the ER: 2 hours. Clinical complexity: straightforward, no surgery needed.</p>
    <p><strong>Billed:</strong> CPT 99285 (Level 5 ER visit) at $4,200, plus X-ray at $380 and splint at $520. <strong>Total: $5,100.</strong></p>
    <p><strong>What it should have been:</strong> A simple fracture with an X-ray and a splint is consistent with a Level 3 ER visit (CPT 99283). At the hospital&rsquo;s own pricing, Level 3 would have been $1,400 instead of $4,200.</p>
    <p><strong>After dispute:</strong> The family requested a coding review citing the clinical complexity criteria. The hospital downgraded to Level 4 (CPT 99284, $2,800). <strong>Savings: $1,400 on the ER visit charge alone.</strong> Their out-of-pocket share dropped from $1,530 to $1,110 after insurance adjustments.</p>
</div>

<h3>Case study: knee surgery with duplicate charges</h3>

<div class="case-study">
    <h3>Maria S. &mdash; Columbus, Ohio</h3>
    <p>Maria had an arthroscopic knee surgery (CPT 29881, Medicare rate: $458) at an in-network surgery center. The total bill was $18,400. When she requested an itemized statement, she found:</p>
    <ul>
        <li>The surgical procedure was billed twice on the same date &mdash; <strong>duplicate charge of $3,200</strong></li>
        <li>IV ketorolac was billed for 6 units when her medical record showed 2 were administered &mdash; <strong>overcharge of $340</strong></li>
        <li>A cardiology consultation appeared on the bill, but Maria has no cardiac history and no cardiologist visited her &mdash; <strong>phantom charge of $580</strong></li>
    </ul>
    <p><strong>Total errors: $4,120.</strong> Maria called the billing department with each item listed by date and CPT code. The duplicate and phantom charges were removed immediately. The medication quantity was corrected. Her out-of-pocket responsibility dropped from <strong>$4,600 to $2,980</strong>.</p>
</div>

<h3>Case study: lab bills after a routine physical</h3>

<div class="case-study">
    <h3>James T. &mdash; Denver, Colorado</h3>
    <p>James had an annual physical with routine bloodwork: a comprehensive metabolic panel (CPT 80053) and a lipid panel (CPT 80061). Both are standard preventive screenings covered at 100% under the ACA with no patient cost-sharing.</p>
    <p><strong>Billed:</strong> The lab coded the visit as a diagnostic visit (ICD-10 code R73.09, abnormal glucose) rather than a preventive visit (ICD-10 Z00.00, routine exam). This caused his insurance to apply the charges to his deductible instead of covering them at 100%. <strong>Result: a $480 bill for tests that should have cost $0.</strong></p>
    <p><strong>After dispute:</strong> James called the lab and asked for the diagnosis code to be corrected to the preventive code. The claim was reprocessed, and his bill was <strong>reduced to $0</strong>.</p>
</div>

<p>In each example, the fix started with one specific line on an itemized bill. Use our <a href="/calculator">calculator</a> to check the Medicare rate for any CPT code on your bill.</p>

{_embed(mode="cost", title="Look up any procedure cost", subtitle="Enter a CPT code to see what Medicare pays in your area.", height="380")}

<h2 id="check-your-bill">6. How to check your bill for errors</h2>

<p>You do not need a professional medical billing advocate to catch most errors. Follow this five-step process:</p>

<h3>Step 1: Get your itemized bill</h3>

<p>Call the billing department and request an itemized bill with CPT codes. A summary showing only &ldquo;Lab Services: $1,200&rdquo; is not enough. You need every individual charge on its own line with the CPT or HCPCS code, date, description, quantity, and dollar amount.</p>

<div class="key-takeaway"><strong>Federal law gives you the right</strong> to an itemized statement. If the billing department resists, cite the No Surprises Act requirement for good-faith estimates and itemized billing. For a full walkthrough, see our guide on <a href="/guides/how-to-read-your-medical-bill/">how to read your medical bill</a>.</div>

<h3>Step 2: Compare to your Explanation of Benefits</h3>

<p>Pull up the EOB from your insurance company for the same dates of service. The patient responsibility on the EOB should match what the provider is billing you. If the numbers differ, one of them is wrong. Common discrepancies include the provider not applying insurance adjustments or billing you the full charge before insurance has processed the claim.</p>

<h3>Step 3: Look for the obvious errors</h3>

<p>Scan the bill for the three easiest-to-spot error types:</p>
<ul>
    <li><strong>Duplicates:</strong> Same CPT code on the same date appearing twice</li>
    <li><strong>Wrong dates:</strong> Charges on a date you were not present or had been discharged</li>
    <li><strong>Services you don&rsquo;t recognize:</strong> Consultations, tests, or medications you have no recollection of receiving</li>
</ul>

<h3>Step 4: Check CPT codes against Medicare rates</h3>

<p>Look up the Medicare rate for the highest-dollar CPT codes on your bill. While hospitals charge more than Medicare pays, the ratio tells you whether the charge is in a reasonable range. A charge that is 10&ndash;15x the Medicare rate is almost always worth questioning. Use our <a href="/calculator">calculator</a> to look up any CPT code instantly.</p>

<h3>Step 5: Check for unbundling</h3>

<p>If you had a procedure, look for multiple CPT codes from the same clinical area on the same date. These may be component codes that should have been billed as a single bundled code. BillKarma&rsquo;s analyzer checks your bill against the CMS NCCI edit list automatically, or you can search the <a href="https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits" target="_blank" rel="noopener">CMS NCCI tools page</a> directly.</p>

<div class="key-takeaway"><strong>Want to skip the manual work?</strong> <a href="/scan">Upload your bill to BillKarma</a> and our analyzer runs all five checks automatically. You&rsquo;ll get a flagged line-item report showing every potential error with the Medicare rate comparison for each code. For a more detailed walkthrough, see our <a href="/guides/medical-bill-audit-checklist/">medical bill audit checklist</a>.</div>

<h2 id="dispute-outcomes">7. What happens when you dispute</h2>

<p>Speaking up often works. In a <a href="https://schaeffer.usc.edu/research/challenging-medical-bills-cost-study/" target="_blank" rel="noopener">2023 national survey</a>, 74% of people who contacted a billing office about a mistake said it was corrected, and 62% of those who tried to negotiate said the price dropped. These are patients&rsquo; own reports, not a guarantee.</p>

<p>Duplicate charges and wrong quantities are the simplest to settle, because the bill or your record shows the problem. Upcoding is harder, because the visit level involves clinical judgment. Ask for a coding review and point to what your record says.</p>

<h3>Timeline</h3>

<p>Most billing disputes follow this timeline:</p>
<ul>
    <li><strong>Day 1:</strong> Phone call to the billing department identifying specific errors by line item</li>
    <li><strong>Days 1&ndash;10:</strong> Simple errors (duplicates, data entry) often resolved on the first call or within 10 business days</li>
    <li><strong>Days 10&ndash;30:</strong> Coding reviews (upcoding, unbundling) typically take 2&ndash;4 weeks for the hospital to complete</li>
    <li><strong>Days 30&ndash;60:</strong> Written disputes and formal billing reviews, if the phone call did not resolve the issue</li>
    <li><strong>Days 60&ndash;90:</strong> Escalation to insurance company, state insurance commissioner, or Medicare Administrative Contractor if needed</li>
</ul>

<p>The key: <strong>do not pay the disputed amount while the dispute is open</strong>. Ask the billing department to place the disputed charges on hold. Most hospitals will not send an account to collections while a formal billing review is pending.</p>

<p>For a step-by-step guide to the dispute process with letter templates, see our <a href="/guides/how-to-dispute-a-medical-bill/">complete guide to disputing a medical bill</a>.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>What percentage of medical bills contain errors?</h3>
        <p>No one has a reliable national figure. The often-quoted 80% is a billing advocates&rsquo; estimate, and we could not find a published study behind it. The best official measure covers Original Medicare: CMS estimated that 6.55% of payments in fiscal year 2025, or $28.83 billion, were improper. Improper includes missing paperwork, so it is not the same as overcharged.</p>
    </div>

    <div class="faq-item">
        <h3>How much do billing errors cost patients each year?</h3>
        <p>There is no reliable national total for patients. CMS estimated $28.83 billion in improper Original Medicare payments in fiscal year 2025, but that counts payments that did not meet program requirements, including ones with missing paperwork. It does not measure what patients overpaid.</p>
    </div>

    <div class="faq-item">
        <h3>What is the most common type of medical billing error?</h3>
        <p>No national count ranks them. Common ones to check for are duplicate charges, upcoding, unbundling, wrong quantities, wrong patient or insurance information, and charges for services you did not receive. Use our <a href="/calculator">calculator</a> to check if a CPT code charge looks reasonable.</p>
    </div>

    <div class="faq-item">
        <h3>What happens if I dispute a billing error?</h3>
        <p>Your odds are good if the mistake is real. In a 2023 national survey published in JAMA Health Forum, 74% of people who contacted a billing office about a mistake said it was corrected. Point to the specific line, date and code, and ask for a written answer. See our <a href="/guides/how-to-dispute-a-medical-bill/">dispute guide</a> for letter templates and step-by-step instructions.</p>
    </div>

    <div class="faq-item">
        <h3>Do I need a professional billing advocate?</h3>
        <p>Not for most errors. Duplicates, wrong information, and math errors can usually be resolved with a phone call. For complex disputes involving upcoding or unbundling, tools like <a href="/scan">BillKarma</a> flag the specific errors and provide the Medicare rate benchmarks you need to make your case. Professional advocates typically charge 25&ndash;35% of savings and are worth considering for bills over $10,000 with multiple complex issues.</p>
    </div>

    <div class="faq-item">
        <h3>Which types of medical bills should I check most carefully?</h3>
        <p>Long or complex ones: emergency room visits, surgery and multi-day hospital stays. They have more line items and more codes, so there are more places for a mistake. We found no reliable error rate by type of care. For a complete checklist, see our <a href="/guides/medical-bill-audit-checklist/">audit checklist guide</a>.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/fiscal-year-2025-improper-payments-fact-sheet" target="_blank" rel="noopener">CMS &mdash; Fiscal Year 2025 Improper Payments Fact Sheet</a></li>
    <li><a href="https://oig.hhs.gov/reports/all/2014/improper-payments-for-evaluation-and-management-services-cost-medicare-billions-in-2010/" target="_blank" rel="noopener">HHS Office of Inspector General &mdash; Improper Payments for Evaluation and Management Services (2014)</a></li>
    <li><a href="https://schaeffer.usc.edu/research/challenging-medical-bills-cost-study/" target="_blank" rel="noopener">USC Schaeffer Center &mdash; It&rsquo;s Worth Challenging That Troubling Medical Bill (2024)</a></li>
    <li><a href="https://doi.org/10.1001/jamahealthforum.2024.2744" target="_blank" rel="noopener">JAMA Health Forum &mdash; Duffy et al., patient survey on medical bills (2024)</a></li>
    <li><a href="https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits" target="_blank" rel="noopener">CMS &mdash; National Correct Coding Initiative (NCCI) Edits</a></li>
</ul>
""",
})
