"""Guide: Can I Pay the Cash Price Instead of Using Insurance?"""

from guides import register

register("use-cash-price-instead-of-insurance", {
    "title": "Can I Pay the Cash Price Instead of Using Insurance?",
    "meta_description": "You can ask a hospital not to bill your insurance if you pay in full. How the HIPAA rule works, what it doesn't cover, and when it costs you more.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Insurance & Coverage",
    "faqs": [
        {
            "q": "Can I switch to the cash price after insurance has processed the claim?",
            "a": "You can ask, but it's much harder. The plan already has the claim, so the privacy right no longer does what you want, and an in-network provider is usually expected to charge the plan's rate. Decide before the visit if you can.",
        },
        {
            "q": "Will the hospital's cash price cover every doctor involved?",
            "a": "Often not. Radiologists, pathologists and anesthesiologists may bill on their own. Ask for a list of everyone who will bill, then make the same request to each of them.",
        },
        {
            "q": "Can someone else pay the cash price for me?",
            "a": "Yes. The federal rule also applies when a family member or another person pays in full on your behalf.",
        },
        {
            "q": "Can I do this if I have Medicare?",
            "a": "Federal privacy regulators have said a person with Medicare can refuse to let a provider bill Medicare for a service and pay out of pocket. You would give up Medicare's payment, so ask 1-800-MEDICARE or your State Health Insurance Assistance Program first.",
        },
    ],
    "body": """
<p class="lead">Yes, you can ask. If you pay a provider in full for a service, federal privacy rules generally require it to honor your request not to send that claim to your health plan. But the rule doesn&rsquo;t entitle you to the advertised cash price, and the payment usually won&rsquo;t count toward your deductible.</p>

<p>That makes this two separate requests: &ldquo;don&rsquo;t bill my insurance&rdquo; and &ldquo;charge me the cash price.&rdquo; You need a yes to both, in writing, before the service.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#right">What the federal rule promises</a></li>
        <li><a href="#contract">&ldquo;Our insurance contract won&rsquo;t let us&rdquo;</a></li>
        <li><a href="#deductible">What you give up</a></li>
        <li><a href="#decide">Cash or insurance? A decision table</a></li>
        <li><a href="#math">The same MRI in two different years</a></li>
        <li><a href="#how">How to make the request stick</a></li>
        <li><a href="#wrong">If they bill your insurance anyway</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="right">What the federal rule promises</h2>

<p>The rule is part of HIPAA, the health privacy law. A provider <a href="https://www.law.cornell.edu/cfr/text/45/164.522" target="_blank" rel="noopener">must agree to your request</a> to keep information from your health plan when all of these are true:</p>

<ul>
    <li>The information would go to the plan for payment or the plan&rsquo;s business operations.</li>
    <li>No other law requires the provider to share it.</li>
    <li>It&rsquo;s only about an item or service that you, or someone paying for you, has paid for in full.</li>
</ul>

<p>&ldquo;In full&rdquo; matters. A deposit or a payment plan doesn&rsquo;t meet the test. If your payment bounces, the provider can bill your plan after making a <a href="https://www.govinfo.gov/content/pkg/FR-2013-01-25/html/2013-01073.htm" target="_blank" rel="noopener">reasonable effort to reach you</a> and get paid.</p>

<h2 id="contract">&ldquo;Our insurance contract won&rsquo;t let us&rdquo;</h2>

<p>You may hear this at the front desk. Federal regulators addressed it when they wrote the rule. They said a <a href="https://www.govinfo.gov/content/pkg/FR-2013-01-25/html/2013-01073.htm" target="_blank" rel="noopener">contract requirement to submit a claim</a> to an HMO doesn&rsquo;t excuse a provider from honoring the request.</p>

<p>There are two real limits, though:</p>

<ul>
    <li><strong>State or other law.</strong> If a law bars an HMO provider from taking more than your normal cost share, the provider may tell you to go out of network instead.</li>
    <li><strong>The price.</strong> The privacy rule says nothing about what you&rsquo;ll be charged. A hospital may limit its cash rate to people without coverage, or may offer it to anyone who signs a self-pay form. Ask for the written policy.</li>
</ul>

<div class="key-takeaway">
    <h3>Is the cash price any good?</h3>
    <p>Look up the procedure code in the <a href="/calculator">rate calculator</a> to see what Medicare pays for it. Then read our guide to <a href="/guides/hospital-cash-pay-self-pay-discount/">hospital cash prices</a> for how to find and negotiate one.</p>
</div>

<h2 id="deductible">What you give up</h2>

<p>Your deductible is what you pay for <a href="https://www.healthcare.gov/glossary/deductible/" target="_blank" rel="noopener">covered services</a> before your plan starts to pay. Your plan counts those payments by processing claims. With no claim, there&rsquo;s normally nothing to count, toward the deductible or the <a href="https://www.healthcare.gov/glossary/out-of-pocket-maximum-limit/" target="_blank" rel="noopener">out-of-pocket limit</a>.</p>

<p>Some plans let members submit a receipt for a cash payment. Ask yours: &ldquo;If I pay cash to an in-network provider, is there a form to have it credited to my deductible? How much would be credited?&rdquo; Sending that receipt gives your plan the information, so don&rsquo;t do it if privacy was the point.</p>

<h2 id="decide">Cash or insurance? A decision table</h2>

<table>
    <thead>
        <tr><th>Your situation</th><th>Usually the better choice</th><th>Why</th></tr>
    </thead>
    <tbody>
        <tr><td>Deductible already met</td><td>Insurance</td><td>You&rsquo;d pay only a copay or coinsurance</td></tr>
        <tr><td>Preventive service your plan covers at no cost</td><td>Insurance</td><td>Your share may be $0</td></tr>
        <tr><td>Surgery, pregnancy or ongoing treatment expected this year</td><td>Insurance</td><td>You&rsquo;ll likely reach the deductible, so each payment helps</td></tr>
        <tr><td>One simple test, large deductible, healthy year</td><td>Compare both prices</td><td>Cash wins only if it&rsquo;s lower than your plan&rsquo;s rate</td></tr>
        <tr><td>Service your plan won&rsquo;t cover</td><td>Cash</td><td>It wouldn&rsquo;t count anyway</td></tr>
        <tr><td>You want to keep a service private from the plan</td><td>Cash, with a written request</td><td>That&rsquo;s what the rule is for</td></tr>
        <tr><td>Care that could grow, such as an operation</td><td>Insurance</td><td>Complications can cost far more than the quoted price</td></tr>
    </tbody>
</table>

<h2 id="math">The same MRI in two different years</h2>

<div class="bill-example">
    <p><strong>Example (made-up numbers)</strong></p>
    <p>Your plan&rsquo;s rate for an MRI is $900. The cash price is $550. You have $2,000 left on your deductible and then pay 20%.</p>
    <table>
        <thead>
            <tr><th></th><th>Use insurance</th><th>Pay cash</th></tr>
        </thead>
        <tbody>
            <tr><td><strong>Quiet year:</strong> MRI only</td><td>$900</td><td>$550</td></tr>
            <tr><td><strong>Busy year:</strong> MRI</td><td>$900</td><td>$550</td></tr>
            <tr><td>Later surgery, plan rate $10,000</td><td>$1,100 left on deductible + 20% of $8,900 = $2,880</td><td>$2,000 deductible + 20% of $8,000 = $3,600</td></tr>
            <tr><td><strong>Busy year total</strong></td><td><strong>$3,780</strong></td><td><strong>$4,150</strong></td></tr>
        </tbody>
    </table>
    <p>Cash saves $350 in the quiet year and costs $370 more in the busy one.</p>
</div>

<p>To run this yourself, you need three numbers: your plan&rsquo;s rate for that code at that location, the written cash price, and what&rsquo;s left on your deductible. Your insurer can give you the first and last.</p>

<div class="key-takeaway">
    <h3>Compare locations too</h3>
    <p>A different in-network hospital or imaging center may beat the cash price and still count toward your deductible. <a href="/hospitals/">Look up hospitals near you</a> before deciding.</p>
</div>

<h2 id="how">How to make the request stick</h2>

<ol>
    <li><strong>Ask before you check in.</strong> Once a claim goes out, it&rsquo;s hard to pull back.</li>
    <li><strong>Get the price in writing.</strong> If you&rsquo;re insured but don&rsquo;t want a claim filed, you count as <a href="https://www.law.cornell.edu/cfr/text/45/149.610" target="_blank" rel="noopener">self-pay for that service</a> under the good faith estimate rules. Ask for the estimate. If a provider&rsquo;s bill comes in <a href="https://www.cms.gov/medical-bill-rights/help/dispute-a-bill" target="_blank" rel="noopener">at least $400 over it</a>, you may be able to dispute it.</li>
    <li><strong>Hand over the request below</strong> and keep a copy.</li>
    <li><strong>Pay in full</strong> and get a receipt that names the service and date.</li>
    <li><strong>Watch for an Explanation of Benefits.</strong> If one arrives for that service, a claim was sent.</li>
</ol>

<blockquote>
    <p>&ldquo;I am asking you not to disclose information about [service] on [date] to my health plan, [plan name], for payment or health care operations. I am paying for this service in full. This request is made under 45 CFR 164.522(a)(1)(vi). Please mark my record, do not submit a claim, and confirm in writing that the total price is $[amount].&rdquo;</p>
</blockquote>

<p>Think about related services as well. A prescription, a lab or a follow-up visit can tell your plan about the first one. The pharmacy and lab are separate, so each needs its own request and payment. If several services are billed as one package, the provider may ask you to <a href="https://www.govinfo.gov/content/pkg/FR-2013-01-25/html/2013-01073.htm" target="_blank" rel="noopener">pay for the whole bundle</a> yourself.</p>

<h2 id="wrong">If they bill your insurance anyway</h2>

<p>Write to the provider&rsquo;s privacy officer, not just billing. Attach your request and receipt, and ask how the claim will be withdrawn. Then check that you aren&rsquo;t charged twice, once in cash and once as a cost share. You can also file a complaint with the Office for Civil Rights at the U.S. Department of Health and Human Services.</p>

<div class="key-takeaway">
    <h3>Paid cash and then got another bill?</h3>
    <p><a href="/scan">Scan the new bill free</a> to look for duplicate charges. If you did pay twice, see how to <a href="/guides/hospital-credit-balance-refund/">request a credit balance refund</a>. If the price grew, start with our guide to <a href="/guides/hospital-bill-higher-than-estimate/">bills higher than the estimate</a>.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Can I switch to the cash price after insurance has processed the claim?</h3>
        <p>You can ask, but it's much harder. The plan already has the claim, so the privacy right no longer does what you want, and an in-network provider is usually expected to charge the plan's rate. Decide before the visit if you can.</p>
    </div>
    <div class="faq-item">
        <h3>Will the hospital's cash price cover every doctor involved?</h3>
        <p>Often not. Radiologists, pathologists and anesthesiologists may bill on their own. Ask for a list of everyone who will bill, then make the same request to each of them.</p>
    </div>
    <div class="faq-item">
        <h3>Can someone else pay the cash price for me?</h3>
        <p>Yes. The federal rule also applies when a family member or another person pays in full on your behalf.</p>
    </div>
    <div class="faq-item">
        <h3>Can I do this if I have Medicare?</h3>
        <p>Federal privacy regulators have said a person with Medicare can refuse to let a provider bill Medicare for a service and pay out of pocket. You would give up Medicare's payment, so ask 1-800-MEDICARE or your State Health Insurance Assistance Program first.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.law.cornell.edu/cfr/text/45/164.522" target="_blank" rel="noopener">45 CFR 164.522 &mdash; Right to request privacy protection</a></li>
    <li><a href="https://www.govinfo.gov/content/pkg/FR-2013-01-25/html/2013-01073.htm" target="_blank" rel="noopener">Federal Register &mdash; HIPAA final rule, January 25, 2013</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/149.610" target="_blank" rel="noopener">45 CFR 149.610 &mdash; Good faith estimates for uninsured or self-pay patients</a></li>
    <li><a href="https://www.healthcare.gov/glossary/deductible/" target="_blank" rel="noopener">HealthCare.gov &mdash; Deductible</a></li>
    <li><a href="https://www.healthcare.gov/glossary/out-of-pocket-maximum-limit/" target="_blank" rel="noopener">HealthCare.gov &mdash; Out-of-pocket maximum</a></li>
    <li><a href="https://www.cms.gov/medical-bill-rights/help/dispute-a-bill" target="_blank" rel="noopener">CMS &mdash; Dispute a medical bill</a></li>
</ul>
""",
})
