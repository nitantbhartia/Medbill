"""Guide: Medical Device and Implant Billing: Why a $200 Screw Costs $20,000 at the Hospital."""

from guides import register, _embed

register("medical-device-billing", {
    "title": "Medical Device and Implant Billing",
    "meta_description": 'Implants and devices can be large lines on a hospital bill. Learn how Medicare and private plans handle them, what to ask for, and how to dispute errors.',
    "published": "2026-02-26",
    "reviewed_on": "2026-12-26",
    "author": "BillKarma Team",
    "category": "Billing Basics",
    "faqs": [
        {
            "q": 'Why can a medical device cost so much on a bill?',
            "a": 'The amount on your bill is the hospital’s charge, not what the hospital paid the maker. Charges are set by each hospital. Your insurer may have negotiated a lower amount, so check your explanation of benefits.',
        },
        {
            "q": 'Can I find out which implant I received?',
            "a": 'Ask for your operative report and implant record. They should identify the device. Ask for the maker, model and catalog or serial number, and compare them with the itemized bill.',
        },
        {
            "q": 'Does Medicare bill implants separately for a hospital stay?',
            "a": 'Medicare generally pays a hospital one amount for an inpatient stay based on its diagnosis group, rather than paying for each item. In Original Medicare you pay the Part A deductible, which is $1,736 in 2026 and $1,776 in 2027, for days 1 to 60 of a benefit period.',
        },
        {
            "q": 'How do I dispute a device charge?',
            "a": 'Ask the hospital to show the device in your medical record. Dispute charges for devices you did not receive, duplicates and wrong quantities in writing. Ask your insurer to review the claim too.',
        },
    ],
    "body": f"""
<p class="lead">An implant can be one of the largest lines on a surgery bill. You can check that it matches what you received, and ask how your plan prices it.</p>

<h2 id="how-pricing-works">1. Charge, allowed amount and cost</h2>

<p>The <strong>charge</strong> is the hospital&rsquo;s own list price. The <strong>allowed amount</strong> is what your insurer agrees the service is worth under its contract. What the hospital paid the device maker is usually not shown on your bill.</p>

<h2 id="drg-bundling">2. Bundled or itemized</h2>

<p><strong>Medicare inpatient stays:</strong> Medicare pays by <a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps" target="_blank" rel="noopener">diagnosis group, one payment per case</a>. Your share in Original Medicare is mainly the <a href="https://www.medicare.gov/coverage/inpatient-hospital-care" target="_blank" rel="noopener">Part A deductible: $1,736 in 2026 and $1,776 in 2027</a>, plus your share of doctor services.</p>

<p><strong>Private insurance:</strong> Contracts differ. Some plans pay one bundled amount and some pay for implants separately. Ask your insurer which applies.</p>

<p><strong>No insurance:</strong> Ask for a written estimate before surgery and ask what discount applies.</p>

{_embed(mode="markup", title="Check your device charge markup", subtitle="Enter the CPT code from your implant procedure to compare billed charges vs. Medicare rates.", height="420")}

<h2 id="bill-example">3. What to check on the bill</h2>

<ul>
    <li>Each implant on the bill appears in your operative report or implant record.</li>
    <li>The number of screws, anchors or other pieces matches the record.</li>
    <li>Nothing is listed twice.</li>
    <li>Large &ldquo;supplies&rdquo; lines are broken out item by item.</li>
</ul>

<h2 id="how-to-dispute">4. How to dispute a device charge</h2>

<ol>
    <li>Ask for the itemized bill, operative report and implant record.</li>
    <li>Compare the three.</li>
    <li>Write to the billing department and list each line you question. See our <a href="/guides/medical-bill-dispute-letter/">dispute letter guide</a>.</li>
    <li>Ask your insurer to review the claim. You can also contact your state attorney general or insurance department.</li>
</ol>

<h2 id="reduce-costs">5. Before surgery</h2>

<ul>
    <li>Ask your surgeon which implant is planned and why.</li>
    <li>Ask whether a surgery center is safe for you. In Original Medicare you generally pay <a href="https://www.medicare.gov/coverage/ambulatory-surgical-centers" target="_blank" rel="noopener">20% of the approved amount</a> there after the Part B deductible. Compare the dollar amounts, not just the percentage.</li>
    <li>Ask for one bundled price and compare it with an itemized estimate.</li>
    <li>If you are not using insurance, you can ask for a good faith estimate. You may be able to <a href="https://www.cms.gov/newsroom/fact-sheets/no-surprises-understand-your-rights-against-surprise-medical-bills" target="_blank" rel="noopener">dispute a bill that is at least $400 over it</a>, within 120 days of the bill date.</li>
</ul>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Why can a medical device cost so much on a bill?</h3>
        <p>The amount on your bill is the hospital’s charge, not what the hospital paid the maker. Charges are set by each hospital. Your insurer may have negotiated a lower amount, so check your explanation of benefits.</p>
    </div>
    <div class="faq-item">
        <h3>Can I find out which implant I received?</h3>
        <p>Ask for your operative report and implant record. They should identify the device. Ask for the maker, model and catalog or serial number, and compare them with the itemized bill.</p>
    </div>
    <div class="faq-item">
        <h3>Does Medicare bill implants separately for a hospital stay?</h3>
        <p>Medicare generally pays a hospital one amount for an inpatient stay based on its diagnosis group, rather than paying for each item. In Original Medicare you pay the Part A deductible, which is $1,736 in 2026 and $1,776 in 2027, for days 1 to 60 of a benefit period.</p>
    </div>
    <div class="faq-item">
        <h3>How do I dispute a device charge?</h3>
        <p>Ask the hospital to show the device in your medical record. Dispute charges for devices you did not receive, duplicates and wrong quantities in writing. Ask your insurer to review the claim too.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps" target="_blank" rel="noopener">CMS: Inpatient hospital payment system</a></li>
    <li><a href="https://www.medicare.gov/coverage/inpatient-hospital-care" target="_blank" rel="noopener">Medicare.gov: Inpatient hospital care costs</a></li>
    <li><a href="https://www.medicare.gov/coverage/ambulatory-surgical-centers" target="_blank" rel="noopener">Medicare.gov: Ambulatory surgical center costs</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/no-surprises-understand-your-rights-against-surprise-medical-bills" target="_blank" rel="noopener">CMS: No Surprises Act and good faith estimates</a></li>
    <li><a href="https://www.rand.org/pubs/research_reports/RRA1144-2.html" target="_blank" rel="noopener">RAND: Prices paid to hospitals by private health plans</a></li>
</ul>
""",
})
