"""Guide: How to Appeal a Health Insurance Claim Denial."""

from guides import register, _embed

register("how-to-appeal-insurance-denial", {
    "title": "How to Appeal a Health Insurance Claim Denial",
    "meta_description": "Insurance claim denied? Learn exactly how to appeal a denied claim, with templates, timelines and examples, and how to ask for an independent review.",
    "published": "2026-02-20",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Insurance Basics",
    "hide_default_cta": True,
    "faqs": [
        {
            "q": "How long do I have to appeal an insurance denial?",
            "a": "Most insurance plans give you 180 days (about 6 months) from the date of the denial notice to file an internal appeal. Some plans allow less, so check your denial letter for the exact deadline. For external reviews, you typically have 4 months after exhausting internal appeals. For urgent care situations, you can request an expedited appeal that must be decided within 72 hours.",
        },
        {
            "q": "Can I appeal a denial after I have already paid the bill?",
            "a": "Yes. Paying a medical bill does not waive your right to appeal the insurance denial. If your appeal is successful, the insurance company will reimburse you or pay the provider, who will then refund your payment. Keep all receipts and proof of payment. File your appeal within the deadline on your denial notice regardless of whether you have paid.",
        },
        {
            "q": "Does it cost anything to appeal an insurance denial?",
            "a": "No. Filing an appeal is free. Both internal appeals and external reviews cost you nothing. The insurance company is required by law to provide a free and fair appeals process. You may choose to hire a medical billing advocate or attorney, but this is optional and not required to file a successful appeal.",
        },
        {
            "q": "What if my external review is also denied?",
            "a": "If the independent external reviewer upholds the denial, you still have options. You can file a complaint with your state insurance commissioner. You can ask your doctor to submit a new prior authorization with additional clinical documentation. In some cases, you can request a different treatment that is covered and achieves the same goal. You may also consult a healthcare attorney if the denied amount is large.",
        },
        {
            "q": "Can I appeal an out-of-network denial?",
            "a": "Yes. If you received emergency care, the No Surprises Act requires your insurer to cover it at in-network rates regardless of network status. For non-emergency out-of-network care, you can appeal if you believe the service was not available in-network within a reasonable distance or wait time, or if you were referred out-of-network by an in-network provider.",
        },
        {
            "q": "What is a letter of medical necessity and how do I get one?",
            "a": "A letter of medical necessity is a document from your doctor explaining why a specific treatment or service is needed for your condition. It includes your diagnosis, symptoms, treatments already tried, and clinical evidence supporting the requested service. Ask your doctor's office to write one specifically for your appeal. Be specific about what the insurer denied and why.",
        },
    ],
    "body": f"""
<p class="lead">HealthCare.gov plans denied 19% of in-network claims in 2024, and fewer than 1% of those denials were appealed, according to <a href="https://www.kff.org/patient-consumer-protections/claims-denials-and-appeals-in-aca-marketplace-plans-in-2024/" target="_blank" rel="noopener">KFF</a>. When people did appeal, insurers reversed their decision about one time in three. Most patients never appeal&mdash;which is exactly what insurers count on. An appealed MRI denial alone can save you <strong>$2,000&ndash;$4,000</strong>. This guide walks you through every step of the appeals process, with templates, timelines, and worked examples.</p>

<div class="guide-cta-inline">
    <h3>Got a denial notice like this?</h3>
    <p>Upload the denial letter or EOB. In about a minute you&rsquo;ll see why they said no, your deadline and what to gather. Free.</p>
    <a href="/appeals/">Check my denial free &rarr;</a>
</div>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#why-claims-denied">Why claims get denied (and which denials are worth appealing)</a></li>
        <li><a href="#understanding-denial">Understanding your denial notice</a></li>
        <li><a href="#three-levels">The 3 levels of appeal</a></li>
        <li><a href="#how-to-file">How to file a first-level appeal (step by step)</a></li>
        <li><a href="#appeal-letter">Appeal letter template</a></li>
        <li><a href="#external-review">External review &mdash; your ace in the hole</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="why-claims-denied">1. Why claims get denied (and which denials are worth appealing)</h2>

<p>Not all denials are the same. Some are simple paperwork errors that get fixed with a phone call. Others require a formal appeal with clinical evidence. Here are common denial reasons and whether they&rsquo;re worth your time:</p>

<table>
    <thead>
        <tr><th>Denial Reason</th><th>Worth Appealing?</th></tr>
    </thead>
    <tbody>
        <tr><td>&ldquo;Not medically necessary&rdquo;</td><td>Yes &mdash; get a letter of medical necessity from your doctor</td></tr>
        <tr><td>&ldquo;Prior authorization required&rdquo;</td><td>Yes &mdash; often a paperwork error, not a clinical decision</td></tr>
        <tr><td>&ldquo;Out of network&rdquo;</td><td>Yes &mdash; check if the <a href="/guides/no-surprises-act-explained/">No Surprises Act</a> applies</td></tr>
        <tr><td>&ldquo;Service not covered&rdquo;</td><td>Maybe &mdash; harder to win, but worth it for expensive services</td></tr>
        <tr><td>&ldquo;Coding error&rdquo;</td><td>Yes &mdash; ask for the claim to be resubmitted with the correct code</td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <strong>Bottom line:</strong> If your denied claim is worth more than $200, appeal it. The process is free, success rates are high, and the worst outcome is the same &ldquo;no&rdquo; you already have. You have nothing to lose.
</div>

<p>Before you appeal, check what Medicare pays for the denied service. This gives you a baseline for what the service is worth and strengthens your argument:</p>

{_embed(mode="cost", title="Look up your denied service", subtitle="Enter the CPT code from your denial notice to see the Medicare rate.")}

<h2 id="understanding-denial">2. Understanding your denial notice</h2>

<p>Every denial comes with a written notice&mdash;either a letter from your insurer or a section on your <a href="/guides/understanding-explanation-of-benefits/">Explanation of Benefits (EOB)</a>. This notice contains everything you need to start your appeal. Here&rsquo;s what a typical denial looks like, annotated with the key elements:</p>

<div class="bill-example">
    <p class="example-label"><strong>Made-up example.</strong> Not a real bill, patient or provider.</p>
    <div class="bill-header">Explanation of Benefits &mdash; Sample Health Plan &mdash; Claim #2026-0215-7743</div>
    <div class="line-item">
        <span><strong>Patient:</strong> Sample Patient &nbsp; <strong>Member ID:</strong> 000000000</span>
        <span><strong>Date of Service:</strong> 01/28/2026</span>
    </div>
    <div class="line-item">
        <span><strong>Provider:</strong> Sample Provider (In-Network)</span>
        <span><strong>Claim #:</strong> 2026-0215-7743</span>
    </div>
    <div class="line-item" style="border-bottom: 2px solid #D1D5DB; margin-top: 8px; padding-bottom: 8px;">
        <span><strong>Service</strong></span>
        <span><strong>Billed &rarr; Allowed &rarr; Ins. Paid &rarr; You Owe</strong></span>
    </div>
    <div class="line-item flagged">
        <span>73721 &mdash; MRI Knee w/o Contrast &nbsp; &#9888; <em>DENIED &mdash; Reason: Not medically necessary (Code: NMN-401)</em></span>
        <span>$2,800 &rarr; $0 &rarr; $0 &rarr; $2,800</span>
    </div>
    <div class="line-item" style="border-top: 2px solid #D1D5DB; margin-top: 8px; padding-top: 8px;">
        <span><strong>Denial reason:</strong> The requested service has not been determined to be medically necessary based on the clinical information provided.</span>
        <span></span>
    </div>
    <div class="line-item">
        <span><strong>Your appeal rights:</strong> You have the right to appeal this decision within 180 days. Call 1-800-555-0199 or write to: Aetna Appeals, PO Box 14463, Lexington, KY 40512.</span>
        <span></span>
    </div>
</div>

<div class="key-takeaway">
    <strong>Got a denial notice like this one?</strong> <a href="/scan">Upload your EOB to BillKarma</a> &mdash; we flag whether the underlying procedure codes were billed correctly, which can reveal the fastest path to overturning a denial.
</div>

<p>Here&rsquo;s what to look for on your denial notice:</p>

<ul>
    <li><strong>Denial reason code</strong> &mdash; A short code like &ldquo;NMN-401&rdquo; or &ldquo;PA-REQ.&rdquo; This tells you the category of denial. Call the insurer and ask them to explain the code in plain language if it&rsquo;s not clear.</li>
    <li><strong>Appeal rights section</strong> &mdash; Every denial notice must include your right to appeal. This section tells you the deadline, where to send the appeal, and the phone number for questions. If you don&rsquo;t see this section, the insurer is violating federal law.</li>
    <li><strong>Deadline for appeal</strong> &mdash; Usually 180 days from the denial date. Write this date down immediately. Missing the deadline means losing your right to appeal.</li>
    <li><strong>Contact information</strong> &mdash; The address and phone number for the appeals department. This is often different from the general customer service number.</li>
    <li><strong>Clinical criteria used</strong> &mdash; Some denials reference the specific guideline or criteria the insurer used. Ask for this in writing if it&rsquo;s not included&mdash;it tells you exactly what evidence you need to provide.</li>
</ul>

<div class="key-takeaway">
    <strong>First step after any denial:</strong> Call the number on your denial notice and ask three questions: (1) What is the specific reason for the denial? (2) What clinical documentation would you need to approve this on appeal? (3) What is my exact deadline to file? Write down the answers and the name of the person you spoke with.
</div>

<h2 id="three-levels">3. The 3 levels of appeal</h2>

<p>Federal law (the Affordable Care Act) guarantees you the right to appeal any insurance denial. There are up to three levels, and each one gives you another chance to get the decision reversed:</p>

<table>
    <thead>
        <tr><th>Level</th><th>Who Reviews</th><th>Timeline</th><th>Success Rate</th><th>How to File</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Level 1:</strong> Internal appeal</td><td>Your insurance company (a different reviewer than whoever denied it)</td><td>30 days for non-urgent; 72 hours for urgent</td><td>40&ndash;50%</td><td>Letter or form to insurer&rsquo;s appeals department</td></tr>
        <tr><td><strong>Level 2:</strong> Second internal appeal</td><td>Your insurance company (senior reviewer or medical director)</td><td>30 days for non-urgent; 72 hours for urgent</td><td>25&ndash;35%</td><td>Letter to insurer (some plans skip this level)</td></tr>
        <tr><td><strong>Level 3:</strong> External review</td><td>Independent third-party reviewer (not employed by your insurer)</td><td>45 days standard; 72 hours for urgent</td><td>~40%</td><td>Request through insurer or state insurance dept.</td></tr>
    </tbody>
</table>

<p><strong>How it works:</strong> You must start with an internal appeal (Level 1). If that&rsquo;s denied, some plans offer a second internal review. After you exhaust internal appeals, you have the right to an external review&mdash;where an independent doctor or reviewer who does not work for your insurance company examines your case. The external reviewer&rsquo;s decision is <strong>binding</strong>, meaning the insurer must comply.</p>

<p><strong>Urgent (expedited) appeals:</strong> If your doctor says waiting could seriously harm your health, you can request an expedited review. The insurer must respond within 72 hours. You can file an internal appeal and request an external review at the same time for urgent cases.</p>

<h2 id="how-to-file">4. How to file a first-level appeal (step by step)</h2>

<p>Here&rsquo;s exactly what to do, in order:</p>

<h3>Step 1: Note the deadline</h3>

<p>Find the appeal deadline on your denial notice. Most plans give you 180 days (about 6 months) from the date of the denial. Mark it on your calendar. Don&rsquo;t wait until the last week&mdash;start now so you have time to gather documentation.</p>

<h3>Step 2: Call your insurance company</h3>

<p>Call the appeals department number on your denial notice (not the general customer service line). Ask:</p>
<ul>
    <li>What is the exact reason this claim was denied?</li>
    <li>What specific clinical criteria or guidelines were used?</li>
    <li>What documentation would help overturn this denial?</li>
    <li>Where should I send my written appeal?</li>
    <li>Is there a specific appeal form I should use?</li>
</ul>

<p>Write down the name of the representative, the date and time, and any reference numbers.</p>

<h3>Step 3: Get supporting documentation from your doctor</h3>

<p>This is the most important step. Contact your doctor&rsquo;s office and ask for:</p>
<ul>
    <li><strong>A letter of medical necessity</strong> &mdash; A letter from your doctor explaining why the denied service is medically necessary for your specific condition. This should reference your diagnosis, symptoms, treatments already tried, and why the denied service is the appropriate next step.</li>
    <li><strong>Clinical notes</strong> &mdash; Office visit notes, imaging results, lab results, and any other documentation that supports the medical need for the service.</li>
    <li><strong>Peer-reviewed evidence</strong> &mdash; If available, ask your doctor to cite clinical guidelines or studies that support the treatment. Insurers respond well to evidence from organizations like the American College of Radiology or the American Academy of Orthopaedic Surgeons.</li>
</ul>

<h3>Step 4: Write your appeal letter</h3>

<p>Your appeal letter should be clear, specific, and factual. Include your claim number, the denial reason, and exactly why the denial should be overturned. See the full template in the next section.</p>

<h3>Step 5: Submit and track</h3>

<p>Send your appeal letter with all supporting documentation. Use one of these methods:</p>
<ul>
    <li><strong>Insurer&rsquo;s online portal</strong> &mdash; Creates a timestamped record. Upload your letter and all attachments.</li>
    <li><strong>Certified mail with return receipt</strong> &mdash; Proof that the insurer received it and when.</li>
    <li><strong>Fax with confirmation page</strong> &mdash; Keep the confirmation showing the fax was received.</li>
</ul>

<p>After submitting, call the appeals department 5&ndash;7 business days later to confirm receipt and ask for a timeline. The insurer must respond within 30 days for non-urgent appeals.</p>

<div class="key-takeaway">
    <strong>Wondering what the denied service actually should have cost?</strong> Use the <a href="/calculator">BillKarma pricing calculator</a> to see the Medicare benchmark for your CPT code &mdash; knowing that number before you write your appeal letter gives you a concrete figure to reference.
</div>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your denial letter or EOB and BillKarma&rsquo;s free check reads the reason and the codes, and shows what the denial means, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="appeal-letter">5. Appeal letter template</h2>

<p>Here&rsquo;s a complete sample appeal letter for a &ldquo;not medically necessary&rdquo; MRI denial. Adapt this to your situation by replacing the bracketed information:</p>


<p><strong>Tips for a strong appeal letter:</strong></p>
<ul>
    <li>Reference the specific denial code and reason&mdash;show you understand why it was denied</li>
    <li>Include concrete facts: dates, number of therapy sessions, specific test results</li>
    <li>Cite clinical guidelines by name (e.g., ACR Appropriateness Criteria)</li>
    <li>Attach every piece of supporting documentation&mdash;do not make the reviewer hunt for information</li>
    <li>Keep the tone professional and factual, not emotional or confrontational</li>
</ul>

<div class="guide-cta-inline">
    <h3>Don&rsquo;t want to write this letter yourself?</h3>
    <p>BillKarma writes it around the reason on your denial and your plan&rsquo;s rules. You review it, edit it and send it in your name.</p>
    <a href="/appeals/">Start with my denial letter &rarr;</a>
</div>

<h2 id="external-review">6. External review &mdash; your ace in the hole</h2>

<p>If your internal appeal is denied, don&rsquo;t give up. Under the Affordable Care Act (ACA), you have the right to an <strong>external review</strong> for most insurance denials. This is one of the most powerful tools patients have&mdash;and most people don&rsquo;t know it exists.</p>

<p><strong>What makes external review different:</strong></p>
<ul>
    <li><strong>Independent reviewer</strong> &mdash; The person reviewing your case does not work for your insurance company. They are typically a physician or clinical expert in the relevant specialty, hired by an independent review organization (IRO).</li>
    <li><strong>Binding decision</strong> &mdash; If the external reviewer overturns your denial, the insurance company <strong>must</strong> comply. They cannot appeal the reviewer&rsquo;s decision.</li>
    
    <li><strong>Free to you</strong> &mdash; There is no cost to request an external review.</li>
</ul>

<p><strong>How to request an external review:</strong></p>
<ol>
    <li>You must first exhaust your internal appeals (at least one internal appeal denial).</li>
    <li>Your denial letter should include instructions for requesting an external review. If it doesn&rsquo;t, call your insurer or your state insurance department.</li>
    <li>You typically have <strong>4 months</strong> from the final internal appeal denial to request an external review.</li>
    <li>Submit the same documentation you used for your internal appeal, plus any additional evidence gathered since then.</li>
    <li>The external reviewer will make a decision within <strong>45 days</strong> (72 hours for urgent cases).</li>
</ol>

<p><strong>When external review is especially effective:</strong></p>
<ul>
    <li>&ldquo;Not medically necessary&rdquo; denials where your doctor strongly supports the service</li>
    <li>Experimental or investigational treatment denials where peer-reviewed evidence supports the treatment</li>
    <li>Denials based on insurer&rsquo;s internal guidelines that differ from widely accepted clinical standards</li>
</ul>

<p>Check how your denied service compares to standard pricing. This can strengthen your case by showing the service is routine and commonly covered:</p>

{_embed(mode="markup", title="Check pricing for your denied service", subtitle="Enter the CPT code and billed amount from your denial notice.", height="420")}

<div class="key-takeaway">
    <strong>Not sure if your denial is worth fighting?</strong> <a href="/scan">Scan your bill with BillKarma</a> &mdash; we identify coding errors and overcharges that strengthen your appeal and show exactly how much money is on the table.
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long do I have to appeal an insurance denial?</h3>
        <p>Most insurance plans give you 180 days (about 6 months) from the date of the denial notice to file an internal appeal. Some plans allow less time, so check your denial letter for the exact deadline. For external reviews, you typically have 4 months after your final internal appeal is denied. For urgent situations, you can request an expedited appeal that must be decided within 72 hours.</p>
    </div>

    <div class="faq-item">
        <h3>Can I appeal a denial after I have already paid the bill?</h3>
        <p>Yes. Paying a bill does not waive your right to appeal. If your appeal succeeds, the insurer will pay the provider, and you&rsquo;ll receive a refund for what you already paid. Keep all receipts. File your appeal within the deadline regardless of whether you&rsquo;ve paid.</p>
    </div>

    <div class="faq-item">
        <h3>Does it cost anything to appeal an insurance denial?</h3>
        <p>No. Filing an internal appeal and requesting an external review are both completely free. Insurance companies are required by law to provide a fair appeals process at no cost to you. You may choose to hire a <a href="/guides/how-to-negotiate-medical-bills/">medical billing advocate</a>, but this is optional.</p>
    </div>

    <div class="faq-item">
        <h3>What if my external review is also denied?</h3>
        <p>You still have options. File a complaint with your <a href="https://content.naic.org/state-insurance-departments" target="_blank" rel="noopener">state insurance commissioner</a>. Ask your doctor about alternative treatments that achieve the same goal. For large amounts, consider consulting a healthcare attorney. You can also ask your doctor to resubmit a new prior authorization with different or additional clinical documentation.</p>
    </div>

    <div class="faq-item">
        <h3>Can I appeal an out-of-network denial?</h3>
        <p>Yes. For emergency care, the <a href="/guides/no-surprises-act-explained/">No Surprises Act</a> requires coverage at in-network rates regardless of network status. For non-emergency care, you can appeal if the service wasn&rsquo;t available in-network within a reasonable distance or wait time, or if an in-network provider referred you out of network. Document the lack of in-network availability in your appeal.</p>
    </div>

    <div class="faq-item">
        <h3>What is a letter of medical necessity and how do I get one?</h3>
        <p>A letter of medical necessity is a document from your doctor explaining why a specific service is needed for your condition. It should include your diagnosis, symptoms, treatments already tried, and clinical evidence supporting the requested service. Call your doctor&rsquo;s office and specifically ask them to write one for your appeal. Tell them the denial reason so they can address it directly.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.kff.org/private-insurance/issue-brief/claims-denials-and-appeals-in-aca-marketplace-plans/" target="_blank" rel="noopener">KFF: Claims Denials and Appeals in ACA Marketplace Plans (2023 Data)</a></li>
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/appeals/" target="_blank" rel="noopener">HealthCare.gov: How to Appeal a Health Insurance Company Decision</a></li>
    <li><a href="https://www.cms.gov/cciio/resources/consumer-assistance-grants" target="_blank" rel="noopener">CMS: Consumer Assistance Program &mdash; Appeals and External Review</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Consumer Protections</a></li>
    <li><a href="https://content.naic.org/state-insurance-departments" target="_blank" rel="noopener">NAIC: State Insurance Departments</a></li>
    <li><a href="https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/publications/filing-a-claim-for-your-health-benefits" target="_blank" rel="noopener">U.S. Department of Labor: Filing a Claim for Your Health Benefits</a></li>
</ul>

<div class="guide-cta-inline">
    <h3>Ready to dispute your denial?</h3>
    <p>Upload the denial and see your reason, your deadline and the pages that make a strong appeal, then get the letter if you want it.</p>
    <a href="/appeals/">Check my denial free &rarr;</a>
</div>
""",
})
