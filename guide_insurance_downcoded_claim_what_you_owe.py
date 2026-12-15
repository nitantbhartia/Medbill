"""Guide: Insurance Downcoded Your Claim: What Do You Owe?"""

from guides import register

register("insurance-downcoded-claim-what-you-owe", {
    "title": "Insurance Downcoded Your Claim: What Do You Owe?",
    "meta_description": "If your insurer downcoded a doctor visit, an in-network office usually can't bill you the difference. How to spot it on your EOB and what to say.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Insurance & Coverage",
    "faqs": [
        {
            "q": "Is a downcoded claim the same as a denied claim?",
            "a": "No. A denied claim is not paid. A downcoded claim is paid, but at the rate for a lower-level service than the one your doctor billed. Your share is worked out from the lower amount.",
        },
        {
            "q": "Does downcoding mean my doctor overbilled?",
            "a": "Not by itself. Insurers often make the change from the claim alone, without reading the visit notes. The doctor can send records to show that the higher level was right.",
        },
        {
            "q": "Can a doctor make me sign a form to pay the difference?",
            "a": "An in-network office's contract with your plan generally controls what it can collect from you for covered care. Before signing anything that promises extra payment, call the number on your insurance card and ask whether it is allowed.",
        },
        {
            "q": "Will downcoding lower my copay?",
            "a": "Usually not if you pay a flat copay, because the copay is the same for any level of office visit. It matters more if you pay a deductible or a percentage.",
        },
    ],
    "body": """
<p class="lead">If your insurer downcoded a claim from an in-network doctor, you generally owe only the share shown on your Explanation of Benefits (EOB), not the gap between what the doctor billed and what the plan paid. In many cases downcoding lowers your share. An out-of-network doctor is a different story, because that office may be able to bill you the rest.</p>

<p><strong>Downcoding</strong> means the insurer pays a claim as if it were for a simpler visit than the one billed. It mostly hits office visits, which are billed in levels: 99213 is a mid-level visit for an existing patient, 99214 is a step up, and 99215 is the highest.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#who">Which insurers do this</a></li>
        <li><a href="#spot">What it looks like on your paperwork</a></li>
        <li><a href="#difference">Who pays the difference</a></li>
        <li><a href="#billed">If the office bills you anyway</a></li>
        <li><a href="#appeal">Whose appeal is it?</a></li>
        <li><a href="#states">States are starting to push back</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="who">Which insurers do this</h2>

<ul>
    <li><strong>Cigna</strong> set a policy called R49 to start October 1, 2025. It may move certain higher-level visits <a href="https://static.cigna.com/assets/chcp/secure/pdf/resourceLibrary/clinReimPolsModifiers/R49_Evaluation_and_Management_Coding_Accuracy.pdf" target="_blank" rel="noopener">down one level</a>, such as 99214 to 99213. Cigna says it applies only to providers with <a href="https://providernewsroom.com/cigna-healthcare/new-reimbursement-policy-for-professional-evaluation-and-management-services-claims-effective-october-1-2025/" target="_blank" rel="noopener">a consistent pattern</a> of billing higher levels than their peers, and that almost 99% of in-network providers aren&rsquo;t affected. A medical society reported that month that Cigna had <a href="https://aasm.org/cigna-temporarily-pauses-downcoding-policy/" target="_blank" rel="noopener">agreed to a temporary pause</a>, and Maryland later ordered it to stop there. We could not confirm where the policy applies today, so ask Cigna about your claim.</li>
    <li><strong>Aetna</strong> has told doctors it may adjust payment when claim details don&rsquo;t support the level billed, <a href="https://www.nbcnews.com/news/amp/rcna230714" target="_blank" rel="noopener">NBC News reported</a> in October 2025.</li>
    <li><strong>Anthem, Humana and Molina</strong> have also acknowledged downcoding some higher-level office visits, according to the same report.</li>
</ul>

<p>Doctors&rsquo; groups say the visits are being cut without anyone reading the chart. Insurers say they are guarding against overbilling. As a patient you don&rsquo;t have to settle that fight. You only need to know who pays for it.</p>

<h2 id="spot">What it looks like on your paperwork</h2>

<p>Your EOB may never use the word &ldquo;downcoded.&rdquo; Compare these:</p>

<table>
    <thead>
        <tr><th>Where to look</th><th>Sign of downcoding</th></tr>
    </thead>
    <tbody>
        <tr><td>Procedure code on the doctor&rsquo;s bill and on the EOB</td><td>They don&rsquo;t match. The bill says 99214 and the EOB says 99213.</td></tr>
        <tr><td>Allowed amount</td><td>Lower than on your past visits of the same level at the same office.</td></tr>
        <tr><td>Remark or reason code</td><td>Wording like "information submitted <a href="https://x12.org/codes/claim-adjustment-reason-codes" target="_blank" rel="noopener">does not support this level of service</a>."</td></tr>
        <tr><td>Letters in front of the reason code</td><td><a href="https://x12.org/codes/claim-adjustment-group-codes" target="_blank" rel="noopener">CO</a> means contractual obligation, which is the provider&rsquo;s side. PR means patient responsibility, which is yours.</td></tr>
    </tbody>
</table>

<p>Some EOBs show only &ldquo;office visit&rdquo; with no code. Call the insurer and ask which code was billed and which was paid. Our guide to <a href="/guides/eob-denial-codes-explained/">EOB codes</a> decodes the rest.</p>

<div class="key-takeaway">
    <h3>Was the higher code right to begin with?</h3>
    <p>Look up what Medicare pays for both levels with the <a href="/calculator">rate calculator</a>, then read what a <a href="/guides/cpt-99214-office-visit-level-4/">level 4 office visit</a> is supposed to involve. It tells you how much money is really in dispute.</p>
</div>

<h2 id="difference">Who pays the difference</h2>

<table>
    <thead>
        <tr><th>Your situation</th><th>Can the office bill you the gap?</th></tr>
    </thead>
    <tbody>
        <tr><td>In-network, covered visit</td><td>Generally no. HealthCare.gov says a preferred provider <a href="https://www.healthcare.gov/glossary/balance-billing/" target="_blank" rel="noopener">may not balance bill you</a> for covered services. You owe your copay, deductible or coinsurance.</td></tr>
        <tr><td>Out-of-network visit you chose</td><td>Often yes. An out-of-network office may bill you for the amount above what your plan allows.</td></tr>
        <tr><td>The line is marked PR on the EOB</td><td>That amount is your share under the plan. Ask the insurer which part of your benefits it comes from.</td></tr>
        <tr><td>The office appeals and wins</td><td>Your share can go up, because it is recalculated on the higher level. You&rsquo;d get a new EOB.</td></tr>
    </tbody>
</table>

<div class="bill-example">
    <p><strong>Example (made-up numbers)</strong></p>
    <p>You&rsquo;re in-network with 20% coinsurance, and your deductible is met.</p>
    <table>
        <thead>
            <tr><th></th><th>As billed (99214)</th><th>As paid (99213)</th></tr>
        </thead>
        <tbody>
            <tr><td>Plan&rsquo;s allowed amount</td><td>$160</td><td>$110</td></tr>
            <tr><td>Your 20%</td><td>$32</td><td>$22</td></tr>
            <tr><td>Plan pays</td><td>$128</td><td>$88</td></tr>
        </tbody>
    </table>
    <p>Your share falls by $10. If the office sends a bill for $72, that is your $22 plus the $50 cut in the allowed amount. The $50 is the part to question.</p>
</div>

<h2 id="billed">If the office bills you anyway</h2>

<p>Don&rsquo;t pay the extra amount first and ask later. Send this to the billing office, and copy your insurer:</p>

<blockquote>
    <p>&ldquo;I received a bill for $[amount] for my visit on [date]. My EOB, claim number [number], shows that my plan processed the visit as [code] and that my responsibility is $[EOB amount]. You are in my plan&rsquo;s network. Please adjust the balance to match the EOB, or explain in writing which term of your contract lets you bill me more. I&rsquo;m enclosing the EOB.&rdquo;</p>
</blockquote>

<p>If the balance stays, call the insurer&rsquo;s member services and say: &ldquo;An in-network provider is billing me above my EOB responsibility because you reduced the code. Please contact the office.&rdquo; Insurers usually have staff who handle this. Write down the date and a reference number.</p>

<div class="key-takeaway">
    <h3>A visit at a hospital-owned clinic?</h3>
    <p>You may have two charges, one for the doctor and one for the building. Only the doctor&rsquo;s part is usually downcoded. <a href="/scan">Check the bill free</a> to see each charge next to its Medicare rate, and read about <a href="/guides/hospital-facility-fees-explained/">facility fees</a>.</p>
</div>

<h2 id="appeal">Whose appeal is it?</h2>

<p>The doctor&rsquo;s, in most cases. The payment fight is between the office and the plan, and Cigna&rsquo;s policy says an office can <a href="https://static.cigna.com/assets/chcp/secure/pdf/resourceLibrary/clinReimPolsModifiers/R49_Evaluation_and_Management_Coding_Accuracy.pdf" target="_blank" rel="noopener">send medical records</a> that support the original level. You don&rsquo;t have to help, though the office may ask.</p>

<p>You do have your own appeal if the plan&rsquo;s decision raised what <em>you</em> owe, or if it denied any part of the visit. HealthCare.gov gives you <a href="https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/" target="_blank" rel="noopener">180 days</a> from the notice to file an internal appeal.</p>

<h2 id="states">States are starting to push back</h2>

<ul>
    <li><strong>Maryland</strong> fined Cigna $80,000 and <a href="https://adanews.ada.org/ada-news/2026/april/maryland-orders-cigna-to-stop-automatic-downcoding-issues-80000-fine/" target="_blank" rel="noopener">ordered it to stop</a> automatic downcoding of these visits, the American Dental Association reported in April 2026.</li>
    <li><strong>Indiana</strong> passed a law effective July 1, 2026. It bars insurers from downcoding a claim <a href="https://billtexts.s3.amazonaws.com/_data/in/https-iga-in-gov-pdf-documents-124-2026-house-bills-HB1271-HB1271-07-ENRS-pdf.pdf" target="_blank" rel="noopener">based solely on the diagnosis code</a> and makes them tell the provider that a claim was downcoded and why.</li>
</ul>

<p>These rules are written for providers and insurers, and state rules often don&rsquo;t reach self-funded employer plans. If an in-network office keeps billing you above your EOB, your state insurance department can still take a complaint or point you to the right agency.</p>

<div class="key-takeaway">
    <h3>Keep the pair together</h3>
    <p>Save the bill and the EOB for the same visit in one place. If they disagree on more than the code, our guide on <a href="/guides/why-you-owe-after-insurance-paid/">why you owe after insurance paid</a> walks through the other common reasons.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Is a downcoded claim the same as a denied claim?</h3>
        <p>No. A denied claim is not paid. A downcoded claim is paid, but at the rate for a lower-level service than the one your doctor billed. Your share is worked out from the lower amount.</p>
    </div>
    <div class="faq-item">
        <h3>Does downcoding mean my doctor overbilled?</h3>
        <p>Not by itself. Insurers often make the change from the claim alone, without reading the visit notes. The doctor can send records to show that the higher level was right.</p>
    </div>
    <div class="faq-item">
        <h3>Can a doctor make me sign a form to pay the difference?</h3>
        <p>An in-network office's contract with your plan generally controls what it can collect from you for covered care. Before signing anything that promises extra payment, call the number on your insurance card and ask whether it is allowed.</p>
    </div>
    <div class="faq-item">
        <h3>Will downcoding lower my copay?</h3>
        <p>Usually not if you pay a flat copay, because the copay is the same for any level of office visit. It matters more if you pay a deductible or a percentage.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://static.cigna.com/assets/chcp/secure/pdf/resourceLibrary/clinReimPolsModifiers/R49_Evaluation_and_Management_Coding_Accuracy.pdf" target="_blank" rel="noopener">Cigna &mdash; Reimbursement Policy R49, Evaluation and Management Coding Accuracy</a></li>
    <li><a href="https://providernewsroom.com/cigna-healthcare/new-reimbursement-policy-for-professional-evaluation-and-management-services-claims-effective-october-1-2025/" target="_blank" rel="noopener">Cigna Healthcare Provider Newsroom &mdash; New policy effective October 1, 2025</a></li>
    <li><a href="https://www.nbcnews.com/news/amp/rcna230714" target="_blank" rel="noopener">NBC News &mdash; Inside the fight over "downcoding" (October 9, 2025)</a></li>
    <li><a href="https://www.healthcare.gov/glossary/balance-billing/" target="_blank" rel="noopener">HealthCare.gov &mdash; Balance billing</a></li>
    <li><a href="https://x12.org/codes/claim-adjustment-reason-codes" target="_blank" rel="noopener">X12 &mdash; Claim adjustment reason codes</a></li>
    <li><a href="https://x12.org/codes/claim-adjustment-group-codes" target="_blank" rel="noopener">X12 &mdash; Claim adjustment group codes</a></li>
    <li><a href="https://aasm.org/cigna-temporarily-pauses-downcoding-policy/" target="_blank" rel="noopener">American Academy of Sleep Medicine &mdash; Cigna temporarily pauses downcoding policy</a></li>
    <li><a href="https://adanews.ada.org/ada-news/2026/april/maryland-orders-cigna-to-stop-automatic-downcoding-issues-80000-fine/" target="_blank" rel="noopener">ADA News &mdash; Maryland orders Cigna to stop automatic downcoding (April 2026)</a></li>
    <li><a href="https://billtexts.s3.amazonaws.com/_data/in/https-iga-in-gov-pdf-documents-124-2026-house-bills-HB1271-HB1271-07-ENRS-pdf.pdf" target="_blank" rel="noopener">Indiana House Enrolled Act 1271 (2026)</a></li>
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/" target="_blank" rel="noopener">HealthCare.gov &mdash; Internal appeals</a></li>
</ul>
""",
})
