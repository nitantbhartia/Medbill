"""Guide: Medicare Prescription Payment Plan 2027: Should You Opt In?"""

from guides import register

register("medicare-prescription-payment-plan-2027", {
    "title": "Medicare Prescription Payment Plan 2027: Worth It?",
    "meta_description": "It spreads Part D costs over the year but saves no money. Who should opt in for 2027, who should skip it, sample monthly bills, and auto-renewal.",
    "published": "2026-12-16",
    "reviewed_on": "2026-12-16",
    "author": "BillKarma Team",
    "category": "Insurance & Coverage",
    "faqs": [
        {
            "q": "Is there a fee or interest?",
            "a": "No. Medicare says there is no cost to participate, and you won't pay interest or fees on what you owe, even if a payment is late.",
        },
        {
            "q": "Does it cover my plan premium or Part B drugs?",
            "a": "No. It covers your out-of-pocket costs for drugs covered by Part D. You still pay your plan premium separately, and drugs billed under Part B, such as many given in a clinic, are outside it.",
        },
        {
            "q": "Can I put only one expensive drug on the payment plan?",
            "a": "No. Once you opt in, your cost sharing for all covered Part D drugs goes through the program.",
        },
        {
            "q": "Why does my bill change from month to month?",
            "a": "Each new prescription adds to your balance, and there are fewer months left to spread it over. The bill is your remaining balance plus new costs, divided by the months left in the year.",
        },
    ],
    "body": """
<p class="lead">Opt in if your drug costs are high early in the year and you would rather pay them in monthly pieces. Skip it if your costs are low or about the same each month, or if you get Extra Help. The Medicare Prescription Payment Plan does not lower what you owe: it only changes when you pay. If you were in it for 2026 and kept the same drug plan, you <strong>renew automatically</strong> for 2027.</p>

<h2 id="decide">Find yourself in this table</h2>

<table>
    <thead>
        <tr><th>Your situation</th><th>Likely answer</th></tr>
    </thead>
    <tbody>
        <tr><td>You expect to hit the $2,400 cap in the first months of 2027</td><td><strong>Yes.</strong> This is who it was built for.</td></tr>
        <tr><td>One pricey drug, with a large bill in January to pay the deductible</td><td><strong>Probably.</strong> It turns one big bill into 12 smaller ones.</td></tr>
        <tr><td>You have been leaving a drug at the pharmacy because of the first payment</td><td><strong>Worth a call.</strong> Ask the plan to estimate your monthly bill.</td></tr>
        <tr><td>Low costs, or about the same each month</td><td><strong>No.</strong> There is little to smooth out.</td></tr>
        <tr><td>It is already fall</td><td><strong>Usually no.</strong> Few months are left to spread costs over.</td></tr>
        <tr><td>You get or may qualify for Extra Help or a Medicare Savings Program</td><td><strong>Apply for that first.</strong> Those programs cut what you owe.</td></tr>
        <tr><td>A state drug program or charity pays part of your costs</td><td><strong>Ask first.</strong> Medicare lists this as a reason it may not suit you.</td></tr>
    </tbody>
</table>

<p>These follow Medicare&rsquo;s own <a href="https://www.medicare.gov/prescription-payment-plan/before-payment-option" target="_blank" rel="noopener">list of who benefits and who may not</a>.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#decide">Find yourself in this table</a></li>
        <li><a href="#cap">The $2,400 cap applies either way</a></li>
        <li><a href="#math">What the monthly bills look like</a></li>
        <li><a href="#renewal">Already in it? Check whether you switched plans</a></li>
        <li><a href="#join">How to opt in, and how fast it works</a></li>
        <li><a href="#missed">If you miss a payment</a></li>
        <li><a href="#extra-help">Extra Help is the one that lowers costs</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="cap">The $2,400 cap applies either way</h2>

<p>In 2027, your out-of-pocket costs for covered Part D drugs are <a href="https://www.medicare.gov/publications/10050-medicare-and-you.pdf" target="_blank" rel="noopener">capped at $2,400</a>, up from <a href="https://www.medicare.gov/prescription-payment-plan/before-payment-option" target="_blank" rel="noopener">$2,100 in 2026</a>. A plan&rsquo;s deductible can be no more than $700. You get the cap whether or not you join the payment plan. Other 2027 changes are in our <a href="/guides/medicare-2027-costs-what-changes/">Medicare 2027 costs guide</a>.</p>

<h2 id="math">What the monthly bills look like</h2>

<p>All plans use the same formula. The first bill has its own rule:</p>

<ul>
    <li><strong>First month:</strong> take the yearly cap, subtract anything you already paid this year, and divide by the months left. You pay that amount or your actual drug costs, whichever is less.</li>
    <li><strong>Every month after:</strong> take your unpaid balance, add new costs, and divide by the months left.</li>
</ul>

<div class="bill-example">
<p><strong>Example (made-up drug costs, 2027 cap).</strong> Your covered drugs cost you $600 a month until you reach $2,400 in April. You opt in for January.</p>
<table>
    <thead>
        <tr><th>Month</th><th>At the pharmacy without the plan</th><th>Monthly bill with the plan</th><th>How it is figured</th></tr>
    </thead>
    <tbody>
        <tr><td>January</td><td>$600</td><td>$200.00</td><td>$2,400 &divide; 12</td></tr>
        <tr><td>February</td><td>$600</td><td>$90.91</td><td>($400 + $600) &divide; 11</td></tr>
        <tr><td>March</td><td>$600</td><td>$150.91</td><td>($909.09 + $600) &divide; 10</td></tr>
        <tr><td>April to December</td><td>$600 in April, then $0</td><td>about $217.58 a month</td><td>($1,358.18 + $600) &divide; 9</td></tr>
        <tr><td><strong>Year</strong></td><td><strong>$2,400</strong></td><td><strong>$2,400</strong></td><td>Same total</td></tr>
    </tbody>
</table>
<p><strong>Same person, late start.</strong> Suppose your only cost all year is a $1,200 drug in October and you opt in that month. The first-month limit is $2,400 &divide; 3 = $800, so you pay $800 in October and $200 in each of November and December. That is not much of a spread.</p>
</div>

<p>Notice that February is lower than January and the later bills are higher. That is normal. Medicare posts <a href="https://www.medicare.gov/prescription-payment-plan/examples" target="_blank" rel="noopener">more worked examples</a>.</p>

<div class="key-takeaway">
    <h3>Hospital drugs are a separate bill</h3>
    <p>This plan only touches Part D prescriptions. Drugs on a hospital or clinic bill go through other parts of Medicare. If one of those bills looks off, <a href="/scan">upload it free</a> and we&rsquo;ll compare the charges with the Medicare rate.</p>
</div>

<h2 id="renewal">Already in it? Check whether you switched plans</h2>

<p>This is the part that trips people up in January:</p>

<ul>
    <li><strong>Same plan as 2026:</strong> the handbook says your participation <a href="https://www.medicare.gov/publications/10050-medicare-and-you.pdf" target="_blank" rel="noopener">renews automatically for 2027</a>. Your plan must send a renewal notice before the year ends. You can opt out at any time.</li>
    <li><strong>New plan for 2027:</strong> your participation <a href="https://www.medicare.gov/prescription-payment-plan/using-payment-option" target="_blank" rel="noopener">ended with the old plan</a>. You have to opt in again with the new one, or you will be asked to pay in full at the pharmacy. You still owe any balance to the old plan.</li>
</ul>

<h2 id="join">How to opt in, and how fast it works</h2>

<p>Contact your drug plan, not Medicare or the pharmacy. Under <a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol3/pdf/CFR-2025-title42-vol3-sec423-137.pdf" target="_blank" rel="noopener">federal rules</a>, plans must take requests on paper, online or by phone. Once the plan year has started, the plan must process a complete request within 24 hours.</p>

<p><strong>Can&rsquo;t wait 24 hours?</strong> If waiting could seriously harm your health, pay for the drug and ask for a <em>retroactive election</em> within 72 hours of the claim. If approved, the plan must pay back your share within 45 days and put it on the payment plan.</p>

<p><strong>Got a notice at the pharmacy?</strong> Plans flag people who are likely to benefit, including anyone facing $600 or more out of pocket for a single drug. It is a prompt, not a bill or a sign-up.</p>

<p><strong>What to say:</strong> &ldquo;I want to opt in to the Medicare Prescription Payment Plan for 2027. Before you process it, what would my first three monthly bills be with my current prescriptions? When will my pharmacy see that I&rsquo;m enrolled?&rdquo;</p>

<div class="key-takeaway">
    <h3>Still choosing how to handle Part D?</h3>
    <p>The payment plan can&rsquo;t fix a drug that your plan doesn&rsquo;t cover or puts on a high tier. Start with <a href="/guides/medicare-part-d-explained/">how Part D works</a>, then look at timing.</p>
</div>

<h2 id="missed">If you miss a payment</h2>

<ol>
    <li>Within 15 days of the due date, your plan must send a notice.</li>
    <li>You then get a <strong>grace period of at least two months</strong>, starting the first day of the month after that notice.</li>
    <li>Pay the overdue balance in that window and you stay in the program.</li>
    <li>If you don&rsquo;t, you are removed from the payment plan, but <strong>not from your drug coverage</strong>. You still owe the balance, and you can pay it monthly. There is no interest or late fee.</li>
    <li>The same company can keep you out of the program in a later year while you still owe an overdue balance.</li>
</ol>

<p>If you can&rsquo;t pay both bills, Medicare says to <a href="https://www.medicare.gov/prescription-payment-plan/using-payment-option" target="_blank" rel="noopener">pay your plan premium first</a>, so you don&rsquo;t lose your drug coverage.</p>

<h2 id="extra-help">Extra Help is the one that lowers costs</h2>

<table>
    <thead>
        <tr><th></th><th>Payment plan</th><th>Extra Help</th></tr>
    </thead>
    <tbody>
        <tr><td>Lowers what you owe?</td><td>No</td><td>Yes</td></tr>
        <tr><td>Income and resource limits?</td><td>None</td><td>Yes. The 2027 resource limit for full help is $17,210 if single and $34,340 if married.</td></tr>
        <tr><td>What you pay in 2027</td><td>Your normal share, spread out</td><td>Generally no more than $5.80 per generic and $14.40 per brand-name drug</td></tr>
        <tr><td>Who to contact</td><td>Your drug plan</td><td>Social Security</td></tr>
    </tbody>
</table>

<p>The copay figures are in the <a href="https://www.medicare.gov/publications/10050-medicare-and-you.pdf" target="_blank" rel="noopener">2027 handbook</a> and the resource limits in a <a href="https://www.cms.gov/files/document/cy2027-lis-resource-limits-memo-g-pdf.pdf" target="_blank" rel="noopener">CMS memo</a>. CMS says it will post 2027 income limits early in the year. Your State Health Insurance Assistance Program (SHIP) gives free help with both choices.</p>

<div class="key-takeaway">
    <h3>Hospital bills competing with your drug bill?</h3>
    <p>A hospital&rsquo;s financial assistance program may reduce what you owe after Medicare pays. <a href="/hospitals/">Look up your hospital</a>, and see our guide to <a href="/guides/cant-afford-medical-bill/">bills you can&rsquo;t afford</a>.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Is there a fee or interest?</h3>
        <p>No. Medicare says there is no cost to participate, and you won't pay interest or fees on what you owe, even if a payment is late.</p>
    </div>
    <div class="faq-item">
        <h3>Does it cover my plan premium or Part B drugs?</h3>
        <p>No. It covers your out-of-pocket costs for drugs covered by Part D. You still pay your plan premium separately, and drugs billed under Part B, such as many given in a clinic, are outside it.</p>
    </div>
    <div class="faq-item">
        <h3>Can I put only one expensive drug on the payment plan?</h3>
        <p>No. Once you opt in, your cost sharing for all covered Part D drugs goes through the program.</p>
    </div>
    <div class="faq-item">
        <h3>Why does my bill change from month to month?</h3>
        <p>Each new prescription adds to your balance, and there are fewer months left to spread it over. The bill is your remaining balance plus new costs, divided by the months left in the year.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.medicare.gov/publications/10050-medicare-and-you.pdf" target="_blank" rel="noopener">Medicare.gov &mdash; Medicare &amp; You 2027</a></li>
    <li><a href="https://www.medicare.gov/prescription-payment-plan" target="_blank" rel="noopener">Medicare.gov &mdash; What&rsquo;s the Medicare Prescription Payment Plan?</a></li>
    <li><a href="https://www.medicare.gov/prescription-payment-plan/before-payment-option" target="_blank" rel="noopener">Medicare.gov &mdash; Before using this payment option</a></li>
    <li><a href="https://www.medicare.gov/prescription-payment-plan/using-payment-option" target="_blank" rel="noopener">Medicare.gov &mdash; Using this payment option</a></li>
    <li><a href="https://www.medicare.gov/prescription-payment-plan/examples" target="_blank" rel="noopener">Medicare.gov &mdash; Examples of this payment option</a></li>
    <li><a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol3/pdf/CFR-2025-title42-vol3-sec423-137.pdf" target="_blank" rel="noopener">Code of Federal Regulations &mdash; 42 CFR 423.137, Medicare Prescription Payment Plan</a></li>
    <li><a href="https://www.cms.gov/files/document/cy2027-lis-resource-limits-memo-g-pdf.pdf" target="_blank" rel="noopener">CMS &mdash; 2027 Resource and Cost-Sharing Limits for the Low-Income Subsidy</a></li>
</ul>
""",
})
