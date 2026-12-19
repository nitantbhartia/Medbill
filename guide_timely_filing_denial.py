"""Guide: Claim Denied for Timely Filing (CO-29): Who Pays?."""

from guides import register

register("timely-filing-denial-co-29", {
    "title": "Claim Denied for Timely Filing (CO-29): Who Pays?",
    "meta_description": "CO-29 means the claim reached your plan after the filing deadline. What the code says about who is responsible, the Medicare rule, and what to ask for.",
    "published": "2026-12-18",
    "reviewed_on": "2026-12-18",
    "author": "BillKarma Team",
    "category": "Appeals & Disputes",
    "faqs": [
        {
            "q": "What does CO-29 mean on my EOB?",
            "a": "Reason code 29 means the time limit for filing the claim has expired. The plan received the claim after its deadline. The CO group code assigns the unpaid amount to the provider, so ask the provider to write it off rather than bill you.",
        },
        {
            "q": "Can a provider bill me if they filed my Medicare claim too late?",
            "a": "Medicare's Claims Processing Manual says that when the provider is responsible for not filing a timely claim, the provider may not charge the beneficiary for the services, except for the deductible and coinsurance that would have applied if Medicare had paid. If you get a bill, quote that rule and ask the provider to correct it.",
        },
        {
            "q": "How long does a provider have to file a Medicare claim?",
            "a": "Original Medicare claims must generally be filed no later than 1 calendar year after the date of service, under 42 CFR 424.44. There are narrow exceptions, such as an error by Medicare or its contractor, or Medicare entitlement granted retroactively.",
        },
        {
            "q": "What if the late filing was my fault?",
            "a": "If you gave the provider the wrong insurance, or no insurance, and the claim went in late because of that, the provider may hold you responsible. Ask the plan whether it will accept the claim late with an explanation, and ask the provider to resubmit with your correct details.",
        },
        {
            "q": "Can I appeal a timely filing denial?",
            "a": "For Original Medicare, the manual says a denial for late filing is not an initial determination and is not subject to appeal. For private plans, you can ask the plan to reconsider, especially if the provider can show it sent the claim on time. Your denial notice lists your appeal rights.",
        },
    ],
    "body": """
<p class="lead">A <a href="/denial-codes/co-29/">CO-29</a> denial means your plan got the claim after its filing deadline, so it did not pay. This is usually about the provider&rsquo;s paperwork, not your care. The <strong>CO</strong> group code assigns the unpaid amount to the provider. Your first step: call the billing office, point to the CO-29 line on your EOB, and ask them to write it off instead of billing you.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#what-it-means">What a CO-29 denial means</a></li>
        <li><a href="#medicare">The Medicare rule</a></li>
        <li><a href="#private-plans">Private plans and in-network contracts</a></li>
        <li><a href="#your-fault">When the delay was on your side</a></li>
        <li><a href="#steps">What to do, step by step</a></li>
        <li><a href="#gather">What to gather</a></li>
        <li><a href="#deadlines">Deadlines and their sources</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="what-it-means">1. What a CO-29 denial means</h2>

<p>Every plan sets a deadline for providers to send in claims. The X12 reason code list describes code 29 simply as: the time limit for filing has expired. The plan didn&rsquo;t look at whether the care was covered. It stopped at the date the claim arrived.</p>

<p>The two letters in front of the number matter most. X12 group code <strong>CO</strong> stands for Contractual Obligation. CMS says the CO group &ldquo;assigns responsibility to the provider.&rdquo; If your EOB shows <strong>PR-29</strong> instead (patient responsibility), call the plan and ask why. That pairing is unusual and worth questioning. New to these codes? Start with our <a href="/guides/eob-denial-codes-explained/">EOB denial codes guide</a>.</p>

<p>Late claims happen for ordinary reasons: a billing backlog, a claim sent to the wrong plan, a claim rejected for an error and not fixed in time, or a provider that didn&rsquo;t know about your coverage.</p>

<h2 id="medicare">2. The Medicare rule</h2>

<p>For Original Medicare (Part A and Part B), a claim must generally be filed no later than the end of the period ending <strong>1 calendar year after the date of service</strong> (42 CFR 424.44(a)(1)). Medicare can extend that limit only in narrow cases, such as when the late filing was caused by an error of Medicare or its contractor, or when your Medicare entitlement was granted retroactively (42 CFR 424.44(b)).</p>

<p>CMS&rsquo;s Medicare Claims Processing Manual (chapter 1, section 70.4) adds two points that matter to you:</p>

<ul>
    <li>A denial for late filing is not an &ldquo;initial determination,&rdquo; so it is <strong>not subject to appeal</strong>.</li>
    <li>When the provider is responsible for not filing a timely claim, the manual says the provider <strong>may not charge the beneficiary</strong> for the services, except for the deductible and coinsurance you would have owed if Medicare had paid.</li>
</ul>

<p>So if a Medicare provider bills you the full charge after a timely filing denial, ask them to correct the bill. Quote the manual section by number. If they won&rsquo;t, call 1-800-MEDICARE. Our <a href="/guides/medicare-summary-notice-vs-hospital-bill/">Medicare Summary Notice guide</a> shows how to match the notice to the bill.</p>

<p>Medicare Advantage and Medicaid plans have their own filing rules. Medicaid rules vary by state, so ask your state Medicaid agency or plan what applies.</p>

<h2 id="private-plans">3. Private plans and in-network contracts</h2>

<p>For job-based and individual plans, there is no single federal filing deadline for providers. The deadline comes from the plan&rsquo;s contract with the provider. Some states also regulate claim filing; the rules vary by state.</p>

<p>Network contracts commonly bar in-network providers from billing patients for claims they filed too late. We can&rsquo;t see your provider&rsquo;s contract, so ask:</p>

<ul>
    <li>Ask the <strong>plan</strong>: &ldquo;Was this provider in network on my date of service? Does the contract let them bill me for a claim denied for timely filing?&rdquo;</li>
    <li>Ask the <strong>provider</strong>: &ldquo;The EOB assigns this amount to you with group code CO. Will you write it off?&rdquo;</li>
</ul>

<p>Out-of-network providers may not have a contract with your plan. If an out-of-network provider missed the deadline, ask the plan whether it will accept the claim late. Also ask the provider whether they can show proof they sent it on time, such as a clearinghouse acceptance report.</p>

<h3>When you file the claim yourself</h3>

<p>If you saw an out-of-network provider and paid up front, you may have to file the claim with your plan yourself. Then <strong>you</strong> are bound by the plan&rsquo;s deadline. Find it in your plan documents (for job-based plans, the summary plan description) or call the number on your card. Don&rsquo;t wait for the end of the window.</p>

<h2 id="your-fault">4. When the delay was on your side</h2>

<p>The CO code describes how the plan processed the claim. It doesn&rsquo;t settle every dispute between you and the provider. If the claim went in late because you gave the provider old insurance, the wrong member ID, or no insurance at all, the provider may say the delay was yours.</p>

<p>Medicare&rsquo;s manual reflects this idea. Its rule protects you when you asked for payment on time, or when the provider knew or had reason to believe you had Medicare and didn&rsquo;t act on it.</p>

<p>If the delay was partly yours, ask the plan whether it will accept a late claim with an explanation. Ask the provider to resubmit with your correct details. If you had two plans, see our <a href="/guides/coordination-of-benefits-dual-insurance/">coordination of benefits guide</a>. For typos in your name or ID, see our guide to <a href="/guides/wrong-info-hospital-bill-claim-denied/">fixing wrong patient information</a>.</p>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>A CO-29 line assigns the amount to the provider. Ask the provider to write it off, and don&rsquo;t pay that line while you sort it out. The exception is when the late filing traces back to wrong or missing insurance details you gave.</p>
</div>

<h2 id="steps">5. What to do, step by step</h2>

<ol>
    <li><strong>Find the line.</strong> On your EOB or Medicare Summary Notice, find the service with code 29 and note the group code (CO or PR) and the amount.</li>
    <li><strong>Compare it with the bill.</strong> Get an <a href="/guides/how-to-get-itemized-hospital-bill/">itemized bill</a> and check whether the provider is billing you for that line.</li>
    <li><strong>Call the plan.</strong> Ask what date the claim arrived, what the filing deadline was, and whether the provider was in network.</li>
    <li><strong>Call the provider&rsquo;s billing office.</strong> Say: &ldquo;My EOB shows CO-29 on [DATE OF SERVICE]. The CO group assigns this to the provider. Please write off [AMOUNT] and send me a corrected statement.&rdquo;</li>
    <li><strong>Ask for a hold.</strong> Ask them to pause billing and collections on the account while this is reviewed.</li>
    <li><strong>Put it in writing.</strong> Follow up with a short letter or portal message that repeats your request and attaches the EOB.</li>
    <li><strong>Escalate if needed.</strong> For Medicare, call 1-800-MEDICARE. For a private plan, file a grievance or appeal with the plan, or contact your state insurance department.</li>
</ol>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your denial letter or EOB and BillKarma&rsquo;s free check reads the reason and the codes, and shows who the code assigns the amount to, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="gather">6. What to gather</h2>

<ul>
    <li>The EOB or Medicare Summary Notice showing code 29 and its group code</li>
    <li>The provider&rsquo;s bill, itemized if possible</li>
    <li>Proof you gave the provider your insurance on time, such as an intake form, a copy of your card, or a portal screenshot</li>
    <li>Your coverage dates and member ID</li>
    <li>Notes from every call: date, name and reference number</li>
    <li>Any letter from a collection agency, if the account was sent to one</li>
</ul>

<h2 id="deadlines">7. Deadlines and their sources</h2>

<ul>
    <li><strong>Medicare provider filing limit:</strong> 1 calendar year after the date of service (42 CFR 424.44(a)(1)), with limited exceptions (42 CFR 424.44(b)).</li>
    <li><strong>Medicare timely filing denials:</strong> not appealable, per the Medicare Claims Processing Manual, chapter 1, section 70.4. Other denials on the same notice may still be appealable by the date on your notice.</li>
    <li><strong>Private plan internal appeal:</strong> if you want the plan to reconsider, job-based plans must give you at least 180 days after you receive the denial (29 CFR 2560.503-1(h)(3)(i)). Most individual plans follow the same rule through 45 CFR 147.136(b).</li>
    <li><strong>Your own claim filing deadline:</strong> set by your plan documents. Check it before you file.</li>
</ul>

<p>For other denials on the same bill, see <a href="/guides/insurance-claim-denied-what-to-do/">what to do when a claim is denied</a>.</p>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Most timely filing problems are settled with a phone call and a written request, not an appeal. Keep records, and if a collector calls about a CO-29 amount, send them the EOB and ask them to pause collection.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>What does CO-29 mean on my EOB?</h3>
        <p>Reason code 29 means the time limit for filing the claim has expired. The plan received the claim after its deadline. The CO group code assigns the unpaid amount to the provider, so ask the provider to write it off rather than bill you.</p>
    </div>
    <div class="faq-item">
        <h3>Can a provider bill me if they filed my Medicare claim too late?</h3>
        <p>Medicare&rsquo;s Claims Processing Manual says that when the provider is responsible for not filing a timely claim, the provider may not charge the beneficiary for the services, except for the deductible and coinsurance that would have applied if Medicare had paid. If you get a bill, quote that rule and ask the provider to correct it.</p>
    </div>
    <div class="faq-item">
        <h3>How long does a provider have to file a Medicare claim?</h3>
        <p>Original Medicare claims must generally be filed no later than 1 calendar year after the date of service, under 42 CFR 424.44. There are narrow exceptions, such as an error by Medicare or its contractor, or Medicare entitlement granted retroactively.</p>
    </div>
    <div class="faq-item">
        <h3>What if the late filing was my fault?</h3>
        <p>If you gave the provider the wrong insurance, or no insurance, and the claim went in late because of that, the provider may hold you responsible. Ask the plan whether it will accept the claim late with an explanation, and ask the provider to resubmit with your correct details.</p>
    </div>
    <div class="faq-item">
        <h3>Can I appeal a timely filing denial?</h3>
        <p>For Original Medicare, the manual says a denial for late filing is not an initial determination and is not subject to appeal. For private plans, you can ask the plan to reconsider, especially if the provider can show it sent the claim on time. Your denial notice lists your appeal rights.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://x12.org/codes/claim-adjustment-reason-codes" target="_blank" rel="noopener">X12 &mdash; Claim Adjustment Reason Codes</a></li>
    <li><a href="https://x12.org/codes/claim-adjustment-group-codes" target="_blank" rel="noopener">X12 &mdash; Claim Adjustment Group Codes</a></li>
    <li><a href="https://www.cms.gov/medicare/coding-billing/electronic-billing/health-care-payment-remittance-advice" target="_blank" rel="noopener">CMS &mdash; Health Care Payment and Remittance Advice</a></li>
    <li><a href="https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/downloads/clm104c01.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, Chapter 1 (section 70)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/42/424.44" target="_blank" rel="noopener">42 CFR 424.44 &mdash; Time limits for filing claims (via Cornell LII)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener">29 CFR 2560.503-1 &mdash; Claims procedure (via Cornell LII)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener">45 CFR 147.136 &mdash; Internal claims and appeals and external review processes (via Cornell LII)</a></li>
</ul>
""",
})
