"""Guide: Claim Denied for No Prior Authorization After Care."""

from guides import register

register("claim-denied-no-prior-authorization", {
    "title": "Claim Denied for No Prior Authorization After Care",
    "meta_description": "Your care already happened and the claim was denied for no prior authorization. Who was responsible, retro-authorization, emergencies and how to appeal.",
    "published": "2026-12-18",
    "reviewed_on": "2026-12-18",
    "author": "BillKarma Team",
    "category": "Appeals & Disputes",
    "faqs": [
        {
            "q": "Who is responsible when nobody got prior authorization?",
            "a": "It depends on your plan and the provider's contract. In-network providers usually request prior authorization, and their contracts with the plan often limit billing the patient when the provider skipped that step. Out-of-network, the job may fall to you. Ask the provider and the plan, and get the answer in writing.",
        },
        {
            "q": "What does CO-197 mean on my EOB?",
            "a": "Reason code 197 means precertification, authorization, notification or pre-treatment was absent. The CO group usually assigns the amount to the provider. Ask the provider whether it requested approval and whether it will appeal or ask for retro-authorization.",
        },
        {
            "q": "Can prior authorization be approved after the care?",
            "a": "Some plans accept a retroactive authorization request, often only in limited situations or within a set time after the service. Ask the plan whether it allows one for your claim, and ask the provider to submit it with the medical records.",
        },
        {
            "q": "Does emergency care need prior authorization?",
            "a": "Under the No Surprises Act, most private plans must cover emergency services without any prior authorization determination, whether or not the provider is in network. If an emergency claim was denied for no prior authorization, appeal and cite that rule.",
        },
        {
            "q": "How long do I have to appeal?",
            "a": "For most job-based and individual plans, at least 180 days after you receive the denial. Medicare Advantage members have 65 days from the date on the notice. Original Medicare appeals are due by the date on your Medicare Summary Notice. Medicaid deadlines vary by state.",
        },
    ],
    "body": """
<p class="lead">If you already got care and your claim was denied because &ldquo;no prior authorization&rdquo; was on file, the key question is <strong>who was supposed to get it</strong>. With in-network care, that is usually the provider, and its contract with your plan often limits what it can bill you for its own missed step. First, call the provider&rsquo;s billing office and ask whether it requested approval, and whether it will appeal or seek a retroactive authorization. Do not pay the disputed amount while you sort that out.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#what-it-means">What this denial means</a></li>
        <li><a href="#who-was-responsible">Who was responsible for getting approval</a></li>
        <li><a href="#emergency">Emergency care: no prior authorization allowed</a></li>
        <li><a href="#steps">What to do, step by step</a></li>
        <li><a href="#gather">What to gather</a></li>
        <li><a href="#deadlines">Deadlines and where they come from</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="what-it-means">1. What this denial means</h2>

<p>Many plans require approval before certain care, such as planned surgeries, advanced imaging, some drugs and hospital stays. This is called prior authorization, precertification or pre-approval. Our <a href="/guides/prior-authorization/">prior authorization guide</a> explains how it works before care.</p>

<p>This guide is about the situation after care: the service is done, and the claim came back denied because the approval was missing or did not match. On an EOB, you may see:</p>

<ul>
    <li><a href="/denial-codes/co-197/">CO-197</a>: precertification, authorization, notification or pre-treatment absent.</li>
    <li><a href="/denial-codes/co-198/">CO-198</a>: precertification, notification, authorization or pre-treatment exceeded. The approval existed, but the care went beyond it (more visits, more days, a different service).</li>
    <li><a href="/denial-codes/co-15/">CO-15</a>: the authorization number is missing, invalid, or does not apply to the billed services or provider. X12 lists a stop date of May 1, 2018 for this code, so newer EOBs more often use 197.</li>
</ul>

<p>It is a common problem. KFF looked at HealthCare.gov plans in 2023. Among plans that reported a reason, 9% of in-network denials were due to lack of prior authorization or referral.</p>

<p>If your request was denied <em>before</em> care, see <a href="/guides/insurance-prior-authorization-denied/">prior authorization denied</a> instead. For how long approvals normally take, see <a href="/guides/how-long-does-prior-authorization-take/">how long prior authorization takes</a>.</p>

<h2 id="who-was-responsible">2. Who was responsible for getting approval</h2>

<p>This decides who ends up with the bill, so sort it out first.</p>

<ul>
    <li><strong>In-network provider.</strong> In most plans, the in-network doctor or hospital requests prior authorization. Their contracts with the plan often say the provider cannot bill the member when the provider failed to get a required approval. This is not a universal law, and contracts differ. Ask the provider directly, and ask the plan what your EOB says you owe. If the code group is CO, the plan has assigned the amount to the provider.</li>
    <li><strong>Out-of-network provider.</strong> If you used a provider outside the network, your plan documents may make getting approval your job. You may face a penalty or denial. Read your plan&rsquo;s prior authorization section.</li>
    <li><strong>Mixed cases.</strong> A referral from your doctor to a specialist, an add-on service during surgery, or a hospital stay that ran longer than approved can each create gaps. Ask who handled each step.</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Look at the group code. CO means the plan put the amount on the provider. PR means the plan put it on you. If you see PR on a no-authorization denial from an in-network provider, ask both the plan and the provider why.</p>
</div>

<h2 id="emergency">3. Emergency care: no prior authorization allowed</h2>

<p>Under the No Surprises Act, most private health plans must cover emergency services &ldquo;without the need for any prior authorization determination,&rdquo; whether or not the provider is in network (42 U.S.C. 300gg-111(a)(1); 45 CFR 149.110). Cost sharing cannot be higher than it would be in network. If an emergency visit was denied for no prior authorization, that is grounds to appeal. For help, CMS&rsquo;s medical bill rights help line is 1-800-985-3059.</p>

<h2 id="steps">4. What to do, step by step</h2>

<ol>
    <li><strong>Read the EOB.</strong> Note the reason code, the group code (CO or PR), and the amount.</li>
    <li><strong>Call the provider&rsquo;s billing office.</strong> Ask: Did you request prior authorization? Do you have a reference number? Was this care urgent? Will you appeal or request retro-authorization? Ask them to hold the bill while this is open.</li>
    <li><strong>Call the plan.</strong> Ask whether an authorization is on file, whether it allows a retroactive authorization for this service, and what you owe under the EOB. Write down the date, name and reference number.</li>
    <li><strong>Check for an error.</strong> Sometimes the approval exists but was linked to the wrong date, provider, location or code. The provider can fix and resubmit the claim.</li>
    <li><strong>Ask for retro-authorization.</strong> Some plans allow it in limited cases, such as when care was urgent or a delay was out of your control. The provider usually submits it with records.</li>
    <li><strong>File an appeal.</strong> If retro-authorization is not possible, appeal. Explain who was responsible, attach the records, and argue that the care was medically necessary and covered. The provider can appeal too, and you can ask it to.</li>
    <li><strong>Escalate if needed.</strong> For most non-grandfathered plans, a denial that involves medical judgment can go to external review after the internal appeal. You can also contact your state insurance department.</li>
</ol>

<p>For the full appeal process, see <a href="/guides/how-to-appeal-insurance-denial/">how to appeal a health insurance claim denial</a>.</p>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your denial letter or EOB and BillKarma&rsquo;s free check reads the authorization reason and the codes, and shows what the denial means, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="gather">5. What to gather</h2>

<ul>
    <li>The EOB and any denial letter</li>
    <li>The bill from the provider (ask for an itemized bill)</li>
    <li>Your plan&rsquo;s prior authorization rules and network status of the provider</li>
    <li>Any authorization or reference number, and the dates it covered</li>
    <li>Records showing the care was needed, and whether it was urgent or an emergency</li>
    <li>Notes from calls with the provider and plan</li>
    <li>Any written statement from the provider about whether it requested approval</li>
</ul>

<p>A starting point for a note to the provider (edit to fit):</p>

<pre>
To: [PROVIDER NAME] Billing Office
Patient: [YOUR NAME], account [ACCOUNT NUMBER]
Date of service: [DATE]

My plan denied this claim for no prior authorization (code [CODE]).
Please tell me in writing whether you requested authorization, and
whether you will appeal or request retroactive authorization.
Please hold billing on this account while that is pending.

[YOUR SIGNATURE], [DATE], [PHONE OR EMAIL]
</pre>

<h2 id="deadlines">6. Deadlines and where they come from</h2>

<ul>
    <li><strong>Internal appeal (job-based plans):</strong> at least 180 days after you receive the denial (29 CFR 2560.503-1(h)(3)(i)). Most non-grandfathered individual plans follow the same rules through 45 CFR 147.136.</li>
    <li><strong>Plan decision on a post-service appeal, one level of appeal:</strong> 60 days (29 CFR 2560.503-1(i)(2)(iii)).</li>
    <li><strong>Federal external review request:</strong> within four months after you receive the final denial (HealthCare.gov).</li>
    <li><strong>Medicare Advantage:</strong> 65 days from the date on the denial notice (Medicare.gov).</li>
    <li><strong>Original Medicare:</strong> by the date on your Medicare Summary Notice (Medicare.gov).</li>
    <li><strong>Medicaid:</strong> varies by state and plan type. Use the date on your notice.</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>A missing authorization is often a paperwork problem between the provider and the plan. Find out who was responsible, ask for retro-authorization, and appeal before the deadline.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Who is responsible when nobody got prior authorization?</h3>
        <p>It depends on your plan and the provider&rsquo;s contract. In-network providers usually request prior authorization, and their contracts with the plan often limit billing the patient when the provider skipped that step. Out-of-network, the job may fall to you. Ask the provider and the plan, and get the answer in writing.</p>
    </div>
    <div class="faq-item">
        <h3>What does CO-197 mean on my EOB?</h3>
        <p>Reason code 197 means precertification, authorization, notification or pre-treatment was absent. The CO group usually assigns the amount to the provider. Ask the provider whether it requested approval and whether it will appeal or ask for retro-authorization.</p>
    </div>
    <div class="faq-item">
        <h3>Can prior authorization be approved after the care?</h3>
        <p>Some plans accept a retroactive authorization request, often only in limited situations or within a set time after the service. Ask the plan whether it allows one for your claim, and ask the provider to submit it with the medical records.</p>
    </div>
    <div class="faq-item">
        <h3>Does emergency care need prior authorization?</h3>
        <p>Under the No Surprises Act, most private plans must cover emergency services without any prior authorization determination, whether or not the provider is in network. If an emergency claim was denied for no prior authorization, appeal and cite that rule.</p>
    </div>
    <div class="faq-item">
        <h3>How long do I have to appeal?</h3>
        <p>For most job-based and individual plans, at least 180 days after you receive the denial. Medicare Advantage members have 65 days from the date on the notice. Original Medicare appeals are due by the date on your Medicare Summary Notice. Medicaid deadlines vary by state.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://x12.org/codes/claim-adjustment-reason-codes" target="_blank" rel="noopener">X12 &mdash; Claim Adjustment Reason Codes</a></li>
    <li><a href="https://www.kff.org/private-insurance/issue-brief/claims-denials-and-appeals-in-aca-marketplace-plans-in-2023/" target="_blank" rel="noopener">KFF &mdash; Claims Denials and Appeals in ACA Marketplace Plans in 2023</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/42/300gg-111" target="_blank" rel="noopener">42 U.S.C. 300gg-111 &mdash; Preventing surprise medical bills (via Cornell LII)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/149.110" target="_blank" rel="noopener">45 CFR 149.110 &mdash; Preventing surprise medical bills for emergency services (via Cornell LII)</a></li>
    <li><a href="https://www.cms.gov/medical-bill-rights" target="_blank" rel="noopener">CMS &mdash; Medical bill rights</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener">29 CFR 2560.503-1 &mdash; Claims procedure (via Cornell LII)</a></li>
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/external-review/" target="_blank" rel="noopener">HealthCare.gov &mdash; External review</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Medicare health plans</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Original Medicare</a></li>
</ul>
""",
})
