"""Guide: ER stitches cost."""

from guides import register

register("er-stitches-cost", {
    "title": "How Much Do Stitches Cost in the ER?",
    "meta_description": "ER stitches usually bring three charges, not one. See 2026 Medicare rates by cut size and location, and how to check each line on your bill.",
    "published": "2026-12-16",
    "reviewed_on": "2026-12-16",
    "author": "BillKarma Team",
    "category": "Emergency Room",
    "faqs": [
        {
            "q": "Does the number of stitches change the price?",
            "a": "Not directly. The repair code is picked by the length of the cut, how complex the repair was, and where it is on the body. Ten small stitches and five wide ones on the same cut use the same code.",
        },
        {
            "q": "Is skin glue cheaper than stitches?",
            "a": "Often not for people with private insurance, because glue repairs are generally billed with the same codes as stitches. Medicare has its own code, G0168, when a doctor uses only glue.",
        },
        {
            "q": "Should I be charged for getting stitches removed?",
            "a": "It depends on your insurer. Medicare does not bundle removal into a simple repair, so a later visit can be billed. Plans that follow standard CPT rules treat routine removal as part of the original repair. Ask before you go back.",
        },
        {
            "q": "What if I had two cuts?",
            "a": "Cuts of the same type in the same body group are added together and billed as one repair. Two separate full-price codes for two small simple cuts on the same arm are worth a question.",
        },
    ],
    "body": """
<p class="lead">There is no set price for ER stitches, and the total is rarely just the stitches: expect a hospital charge, a doctor's charge and often a separate visit charge. As a yardstick, Medicare's 2026 doctor rate for closing a small, simple cut in a hospital is about $44, while one ER visit reported in 2021 was billed at $6,589.77 in all.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#rates">What Medicare pays, by type of cut</a></li>
        <li><a href="#three-facts">Three facts pick the code</a></li>
        <li><a href="#lines">Reading the bill, line by line</a></li>
        <li><a href="#case">One real bill</a></li>
        <li><a href="#urgent-care">Is urgent care cheaper for a cut?</a></li>
        <li><a href="#call">Before you pay</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="rates">What Medicare pays, by type of cut</h2>

<p>These are 2026 national rates. They are <strong>not typical prices</strong>. Hospitals list higher charges, and private plans negotiate their own. But they show which repairs should cost more than others.</p>

<table>
    <thead>
        <tr><th>Code</th><th>Repair</th><th>Doctor, in a hospital</th><th>Doctor, in an office</th><th>Hospital's own rate</th></tr>
    </thead>
    <tbody>
        <tr><td>12001</td><td>Simple; scalp, body, arms, legs, hands or feet; up to 2.5 cm</td><td>About $44</td><td>About $114</td><td>$204.98</td></tr>
        <tr><td>12002</td><td>Same areas, 2.6 to 7.5 cm</td><td>About $57</td><td>About $139</td><td>$204.98</td></tr>
        <tr><td>12011</td><td>Simple; face, ears, nose or lips; up to 2.5 cm</td><td>About $54</td><td>About $140</td><td>$204.98</td></tr>
        <tr><td>12031</td><td>Intermediate; scalp, body, arms or legs; up to 2.5 cm</td><td>About $133</td><td>About $260</td><td>$415.32</td></tr>
        <tr><td>12051</td><td>Intermediate; face; up to 2.5 cm</td><td>About $149</td><td>About $283</td><td>$415.32</td></tr>
    </tbody>
</table>

<p>Don't add the columns up to guess a Medicare total. Medicare <a href="https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/Downloads/clm104c04.pdf" target="_blank" rel="noopener">often folds the hospital's payment</a> for a simple repair into another service on the same claim. Doctor rates come from the <a href="https://www.cms.gov/medicare/physician-fee-schedule/search/overview" target="_blank" rel="noopener">physician fee schedule</a> and hospital rates from the <a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/hospital-outpatient-pps/quarterly-addenda-updates/january-2026-addendum-b" target="_blank" rel="noopener">January 2026 outpatient file</a>. Both lists change in January 2027.</p>

<h2 id="three-facts">Three facts pick the code</h2>

<p>Emergency doctors' billing guidance says a repair code depends on <a href="https://www.acep.org/administration/reimbursement/reimbursement-faqs/wound-repair" target="_blank" rel="noopener">length, complexity and place on the body</a>. Your chart should record all three.</p>

<ul>
    <li><strong>Length.</strong> It is measured in centimeters. The first cutoff, 2.5 cm, is about one inch.</li>
    <li><strong>Complexity.</strong> <em>Simple</em> is one layer. <em>Intermediate</em> means stitches in deeper layers too, or one layer after heavy cleaning of a very dirty wound. <em>Complex</em> is more involved than that.</li>
    <li><strong>Place.</strong> The face is in a different group from an arm or leg.</li>
</ul>

<p>Notice the jump in the table between simple and intermediate. A one-layer repair billed as intermediate is one of the more useful things to check.</p>

<div class="key-takeaway">
    <h3>Match the code to the chart</h3>
    <p>Find the centimeters and the word "layer" in your record, then look at the code. Our <a href="/scan">free bill check</a> compares each charge with the Medicare rate.</p>
</div>

<h2 id="lines">Reading the bill, line by line</h2>

<div class="bill-example">
    <p><strong>Example with made-up prices:</strong> a one-inch cut on the forearm, closed with five stitches.</p>
    <table>
        <thead><tr><th>Line</th><th>From</th><th>Charge</th></tr></thead>
        <tbody>
            <tr><td>ER visit, level 3 (99283)</td><td>Hospital</td><td>$900</td></tr>
            <tr><td>Simple repair (12001)</td><td>Hospital</td><td>$650</td></tr>
            <tr><td>Tetanus vaccine</td><td>Hospital</td><td>$120</td></tr>
            <tr><td>Giving the shot</td><td>Hospital</td><td>$80</td></tr>
            <tr><td>ER visit, level 3 (99283-25)</td><td>Doctor group</td><td>$400</td></tr>
            <tr><td>Simple repair (12001)</td><td>Doctor group</td><td>$350</td></tr>
            <tr><td><strong>Total charged</strong></td><td></td><td><strong>$2,500</strong></td></tr>
        </tbody>
    </table>
    <p>The same code appears twice, but from two billers: $1,750 from the hospital and $750 from the doctors. That alone isn't a duplicate. The same code twice from the <em>same</em> biller would be a question.</p>
</div>

<h3>The visit charge</h3>

<p>Under Medicare's coding rules, deciding to do a minor procedure is <a href="https://www.cms.gov/files/document/04-chapter4-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">part of the procedure</a>. A doctor can add a visit charge only for significant, separate work, and marks it with <strong>modifier 25</strong>. Checking for a head injury after a fall could be that kind of work. If the doctor only looked at the cut and closed it, ask what the visit charge covers. The <a href="/guides/er-level-5-charge-99285/">visit level</a> is worth checking too.</p>

<h3>Numbing, gauze and cleaning</h3>

<p>Medicare's rules say the payment for a procedure generally <a href="https://www.cms.gov/files/document/03-chapter3-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">includes dressings, supplies and local anesthesia</a>. Hospitals may still list supplies on an itemized bill, and private plans differ. Ask whether those lines were bundled when your insurer set the price.</p>

<h3>Strips and glue</h3>

<p>Adhesive strips alone don't count as a repair under Medicare's rules. They are part of the visit. If your cut was closed only with strips and you see a repair code, ask about it. Glue is different and can be billed as a repair.</p>

<h3>The tetanus shot</h3>

<p>Expect one line for the vaccine and perhaps another for giving it. Compare the vaccine line closely. In the 2021 case below, it was $497.40.</p>

<div class="key-takeaway">
    <h3>Two bills, two checks</h3>
    <p>The ER doctors may work for a separate company with its own bill. Here is <a href="/guides/er-doctor-bill-staffing-company/">how to check an ER doctor bill</a> from a name you don't know.</p>
</div>

<h2 id="case">One real bill</h2>

<p><a href="https://kffhealthnews.org/health-care-costs/bill-of-the-month-emergency-room-surprise-billing-6500-dollars-for-six-stitches/" target="_blank" rel="noopener">KFF Health News and NPR reported</a> on a Tennessee ER visit for a knee cut that took six stitches. The repair was coded as simple, 2.5 cm. The hospital charged $4,582.77, and the doctors billed $2,007 on their own. The patient had insurance, but with an $8,000 deductible. The hospital asked him for $3,391.25 after the plan's discount.</p>

<p>It is one case from 2021, not an average. It does show how the visit, the shot and a second biller can stack up around a small repair, and how a high deductible leaves the bill with you even when the ER takes your insurance.</p>

<h2 id="urgent-care">Is urgent care cheaper for a cut?</h2>

<p>It often is, mainly because an urgent care center that bills like a doctor's office has no separate hospital charge. Ask two things first: "Do you do stitches for this kind of cut?" and "Are you billed as a hospital department?" Our guide to <a href="/guides/emergency-room-vs-urgent-care-cost/">ER and urgent care costs</a> compares them.</p>

<p>Heavy bleeding that won't stop, a deep or gaping wound, numbness, or a cut near the eye needs emergency care. Don't let price slow you down.</p>

<div class="key-takeaway">
    <h3>Can't afford the ER bill?</h3>
    <p>Ask the hospital for financial assistance before you set up payments. Start with our guide to <a href="/guides/hospital-financial-assistance-charity-care/">hospital charity care</a>.</p>
</div>

<h2 id="call">Before you pay</h2>

<ol>
    <li>Wait for your insurer's explanation of benefits, and compare it with both bills.</li>
    <li>Get the itemized bill and the procedure note.</li>
    <li>Check the length, the layers and the body part against the code.</li>
    <li>Ask: "Which separate service does the visit charge with modifier 25 cover?"</li>
    <li>Ask whether stitch removal is included, and where to have it done.</li>
</ol>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does the number of stitches change the price?</h3>
        <p>Not directly. The repair code is picked by the length of the cut, how complex the repair was, and where it is on the body. Ten small stitches and five wide ones on the same cut use the same code.</p>
    </div>
    <div class="faq-item">
        <h3>Is skin glue cheaper than stitches?</h3>
        <p>Often not for people with private insurance, because glue repairs are generally billed with the same codes as stitches. Medicare has its own code, G0168, when a doctor uses only glue.</p>
    </div>
    <div class="faq-item">
        <h3>Should I be charged for getting stitches removed?</h3>
        <p>It depends on your insurer. Medicare does not bundle removal into a simple repair, so a later visit can be billed. Plans that follow standard CPT rules treat routine removal as part of the original repair. Ask before you go back.</p>
    </div>
    <div class="faq-item">
        <h3>What if I had two cuts?</h3>
        <p>Cuts of the same type in the same body group are added together and billed as one repair. Two separate full-price codes for two small simple cuts on the same arm are worth a question.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/medicare/physician-fee-schedule/search/overview" target="_blank" rel="noopener">CMS &mdash; Physician Fee Schedule Look-up Tool (2026 rates, read December 16, 2026)</a></li>
    <li><a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/hospital-outpatient-pps/quarterly-addenda-updates/january-2026-addendum-b" target="_blank" rel="noopener">CMS &mdash; Hospital outpatient rates, January 2026 Addendum B</a></li>
    <li><a href="https://www.cms.gov/files/document/03-chapter3-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">CMS &mdash; NCCI Policy Manual 2026, Chapter 3</a></li>
    <li><a href="https://www.acep.org/administration/reimbursement/reimbursement-faqs/wound-repair" target="_blank" rel="noopener">American College of Emergency Physicians &mdash; Wound Repair FAQ</a></li>
    <li><a href="https://kffhealthnews.org/health-care-costs/bill-of-the-month-emergency-room-surprise-billing-6500-dollars-for-six-stitches/" target="_blank" rel="noopener">KFF Health News &mdash; $6,500 for six stitches</a></li>
</ul>
""",
})
