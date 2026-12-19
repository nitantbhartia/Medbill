"""Guide: CGM Denied by Insurance? Dexcom and Libre Appeals."""

from guides import register

register("continuous-glucose-monitor-denied-appeal", {
    "title": "CGM Denied by Insurance? Dexcom and Libre Appeals",
    "meta_description": "Dexcom or FreeStyle Libre denied? What Medicare's CGM rules require, why plans deny CGMs, what to gather and the deadlines to appeal.",
    "published": "2026-12-18",
    "reviewed_on": "2026-12-18",
    "author": "BillKarma Team",
    "category": "Appeals & Disputes",
    "faqs": [
        {
            "q": "Does Medicare cover a CGM if I do not take insulin?",
            "a": "It can. Medicare's Glucose Monitors LCD covers a CGM for people with diabetes who are insulin-treated, or who have a documented history of problematic hypoglycemia, such as recurrent level 2 events or one level 3 event. The other criteria, including a recent visit with the treating practitioner, must also be met.",
        },
        {
            "q": "Why was my CGM sensor refill denied?",
            "a": "Under the Medicare LCD, continued coverage requires an in-person or Medicare-approved telehealth visit every six months to document that you use the CGM and follow your diabetes plan. Supplies billed above three monthly units per 90 days are also denied. Ask your supplier which rule was applied.",
        },
        {
            "q": "My plan says CGMs go through the pharmacy, not a supplier. What do I do?",
            "a": "Your plan documents say whether a CGM falls under the pharmacy benefit or the medical equipment benefit. Ask the plan which benefit covers it, which suppliers or pharmacies are in network, and where to send an appeal. Then have the order sent the right way.",
        },
        {
            "q": "Who files the appeal for a denied CGM, me or the supplier?",
            "a": "Either can usually start it. You can file it yourself with your doctor's letter attached. Ask the supplier or pharmacy for a copy of the denial and the documents they sent, because the gap is often in the paperwork.",
        },
    ],
    "body": """
<p class="lead">If your insurer denied a continuous glucose monitor (CGM), such as a Dexcom or FreeStyle Libre, the reason is usually one of these: the records did not show you meet the plan&rsquo;s criteria, a required doctor visit was missing or too old, the order went through the <strong>wrong benefit</strong> (pharmacy vs medical equipment), or the supplier was <strong>out of network</strong>. Most of these can be fixed. Here is how to find which one you have and what to send.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#why-denied">Why CGMs get denied</a></li>
        <li><a href="#medicare">Medicare&rsquo;s CGM criteria</a></li>
        <li><a href="#private">Private plans: criteria and benefit routing</a></li>
        <li><a href="#steps">What to do, step by step</a></li>
        <li><a href="#gather">What to gather and what the doctor&rsquo;s letter should say</a></li>
        <li><a href="#deadlines">Deadlines and the rules behind them</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<p>For prices and how coverage usually works, see our guide to <a href="/guides/continuous-glucose-monitor-cost/">CGM cost and insurance coverage</a>. This guide covers what to do after a denial.</p>

<h2 id="why-denied">1. Why CGMs get denied</h2>

<ul>
    <li><strong>Criteria not documented.</strong> &ldquo;Not medically necessary&rdquo; often means the chart did not show insulin use, hypoglycemia history, or a recent visit. On an EOB this may appear as <a href="/denial-codes/co-50/">CO-50</a>.</li>
    <li><strong>Missing information.</strong> The order or notes were incomplete, which may show as <a href="/denial-codes/co-16/">CO-16</a>.</li>
    <li><strong>No prior authorization.</strong> Shown as <a href="/denial-codes/co-197/">CO-197</a>. See <a href="/guides/claim-denied-no-prior-authorization/">claims denied for no prior authorization</a>.</li>
    <li><strong>Wrong benefit or out of network.</strong> The plan covers CGMs through its pharmacy benefit but the claim came from a medical equipment supplier, or the reverse, or the supplier is not in network.</li>
    <li><strong>Refill or quantity limits.</strong> Sensors billed too often, or a follow-up visit requirement not met.</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Most CGM denials are about records and routing, not whether you need the device. Find out exactly which criterion or rule the plan says was not met.</p>
</div>

<h2 id="medicare">2. Medicare&rsquo;s CGM criteria</h2>

<p>Original Medicare covers CGMs under Part B as durable medical equipment. Medicare contractors publish local coverage determinations, and criteria can differ by region; for CGMs, the four DME contractors use the Glucose Monitors LCD (L33822). The version effective for services on or after October 1, 2024 requires <strong>all</strong> of these for initial coverage:</p>

<ol>
    <li>You have diabetes.</li>
    <li>Your treating practitioner has concluded that you or your caregiver have enough training to use the prescribed CGM, shown by the prescription.</li>
    <li>The CGM is prescribed according to its FDA indications.</li>
    <li>You are insulin-treated, <strong>or</strong> you have a history of problematic hypoglycemia documented by either recurrent level 2 events (glucose below 54 mg/dL) that persist despite more than one attempt to adjust treatment, or one level 3 event that required help from another person.</li>
    <li>Within six months before the order, the practitioner had an in-person or Medicare-approved telehealth visit with you to evaluate your diabetes control and determined that criteria 1 to 4 are met.</li>
</ol>

<p><strong>Continued coverage</strong> requires an in-person or Medicare-approved telehealth visit every six months after the first prescription, documenting that you use the CGM and follow your treatment plan. The monthly supply allowance can be billed up to three units per 90 days; more than that is denied. If any criterion is missing, the LCD says the CGM and supplies will be denied as not reasonable and necessary.</p>

<p>The CMS database also lists a proposed revision of this LCD, so check the current version on the LCD page. If you have a Medicare Advantage plan, its own rules and network apply; see <a href="/guides/medicare-advantage-denial-appeal/">Medicare Advantage denials</a>.</p>

<h2 id="private">3. Private plans: criteria and benefit routing</h2>

<p>Private plans set their own CGM policies. Many plans ask for some mix of a diabetes diagnosis, insulin use or a history of low blood sugar, a recent visit, and an order that matches the device&rsquo;s FDA indications. Get your plan&rsquo;s actual medical or pharmacy policy for CGMs. For job-based plans, the denial must include any internal rule or guideline relied on, or say that a copy is free on request (29 CFR 2560.503-1(g)(1)(v)).</p>

<p>Ask the plan two routing questions in writing:</p>

<ul>
    <li>Is the CGM covered under the <strong>pharmacy benefit</strong>, the <strong>medical equipment (DME) benefit</strong>, or both?</li>
    <li>Which pharmacies or suppliers are in network for it, and where should an appeal go?</li>
</ul>

<p>If the denial says the item must go through the other benefit, the fastest fix is often a new order sent the right way, not an appeal. If an out-of-network supplier was used, see <a href="/guides/out-of-network-claim-denied-appeal/">out-of-network denials</a>.</p>

<h2 id="steps">4. What to do, step by step</h2>

<ol>
    <li><strong>Get the denial in writing</strong> with the specific reason and the policy used.</li>
    <li><strong>Ask the supplier or pharmacy</strong> what they submitted and what the plan said was missing.</li>
    <li><strong>Call your doctor&rsquo;s office.</strong> If a visit is missing or more than six months old, schedule one and ask for notes that address each criterion.</li>
    <li><strong>Fix the routing</strong> if the plan says the CGM belongs under the other benefit or an in-network supplier.</li>
    <li><strong>File an internal appeal</strong> (or a Medicare redetermination) with a cover letter, the doctor&rsquo;s letter and records. See our <a href="/guides/sample-appeal-letter-medical-necessity/">sample medical necessity appeal letter</a>.</li>
    <li><strong>Ask for an expedited review</strong> if waiting could seriously harm your health, for example after severe lows.</li>
    <li><strong>Request external review</strong> if the final internal appeal is denied. For Medicare, see <a href="/guides/medicare-appeal-redetermination-levels/">Medicare appeal levels</a>.</li>
</ol>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your CGM denial letter or EOB and BillKarma&rsquo;s free check reads the reason and the codes, and shows what the denial means, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="gather">5. What to gather and what the doctor&rsquo;s letter should say</h2>

<p><strong>Documents:</strong></p>

<ul>
    <li>The denial letter, EOB or Medicare Summary Notice</li>
    <li>The plan&rsquo;s CGM policy, or LCD L33822 for Medicare</li>
    <li>The CGM order or prescription</li>
    <li>Notes from the most recent visit about your diabetes</li>
    <li>Your insulin regimen, or records of low blood sugar events with dates and readings</li>
    <li>Any emergency or urgent care records for severe lows</li>
    <li>Supplier or pharmacy name and whether it is in network</li>
</ul>

<p><strong>The doctor&rsquo;s letter should:</strong></p>

<ul>
    <li>State your diabetes diagnosis and current treatment</li>
    <li>Say whether you use insulin, or describe documented hypoglycemia with dates and readings</li>
    <li>Give the date of your most recent visit about diabetes control</li>
    <li>Confirm you were trained on the device and that it is prescribed per its FDA indications</li>
    <li>Address the plan&rsquo;s stated reason point by point</li>
</ul>

<h2 id="deadlines">6. Deadlines and the rules behind them</h2>

<ul>
    <li><strong>Job-based and most individual plans:</strong> at least <strong>180 days</strong> after you get the denial to file an internal appeal (29 CFR 2560.503-1(h)(3)(i)). With one appeal level, the plan decides within <strong>30 days</strong> for an item not yet received, <strong>60 days</strong> after the fact, or <strong>72 hours</strong> if urgent (29 CFR 2560.503-1(i)).</li>
    <li><strong>External review:</strong> for non-grandfathered individual and group plans, generally within <strong>4 months</strong> of the final internal denial; decisions within 45 days standard or 72 hours expedited (45 CFR 147.136; HealthCare.gov).</li>
    <li><strong>Original Medicare:</strong> file a redetermination by the date in your Medicare Summary Notice (Medicare.gov).</li>
    <li><strong>Medicare Advantage:</strong> within <strong>65 days</strong> from the date on the plan&rsquo;s denial notice (Medicare.gov).</li>
    <li><strong>Medicaid managed care:</strong> generally <strong>60 days</strong> from the date on the notice (42 CFR 438.402(c)(2)(ii)). Steps vary by state.</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Write your deadline down today. The date on your notice controls, and some plans allow more than the federal minimum.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does Medicare cover a CGM if I do not take insulin?</h3>
        <p>It can. Medicare&rsquo;s Glucose Monitors LCD covers a CGM for people with diabetes who are insulin-treated, or who have a documented history of problematic hypoglycemia, such as recurrent level 2 events or one level 3 event. The other criteria, including a recent visit with the treating practitioner, must also be met.</p>
    </div>
    <div class="faq-item">
        <h3>Why was my CGM sensor refill denied?</h3>
        <p>Under the Medicare LCD, continued coverage requires an in-person or Medicare-approved telehealth visit every six months to document that you use the CGM and follow your diabetes plan. Supplies billed above three monthly units per 90 days are also denied. Ask your supplier which rule was applied.</p>
    </div>
    <div class="faq-item">
        <h3>My plan says CGMs go through the pharmacy, not a supplier. What do I do?</h3>
        <p>Your plan documents say whether a CGM falls under the pharmacy benefit or the medical equipment benefit. Ask the plan which benefit covers it, which suppliers or pharmacies are in network, and where to send an appeal. Then have the order sent the right way.</p>
    </div>
    <div class="faq-item">
        <h3>Who files the appeal for a denied CGM, me or the supplier?</h3>
        <p>Either can usually start it. You can file it yourself with your doctor&rsquo;s letter attached. Ask the supplier or pharmacy for a copy of the denial and the documents they sent, because the gap is often in the paperwork.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=33822" target="_blank" rel="noopener">CMS Medicare Coverage Database &mdash; LCD L33822, Glucose Monitors</a></li>
    <li><a href="https://www.cms.gov/medicare-coverage-database/view/article.aspx?articleId=52464" target="_blank" rel="noopener">CMS Medicare Coverage Database &mdash; Glucose Monitor Policy Article (A52464)</a></li>
    <li><a href="https://www.medicare.gov/coverage/continuous-glucose-monitors" target="_blank" rel="noopener">Medicare.gov &mdash; Continuous glucose monitors</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Original Medicare</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Medicare health plans</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener">Cornell LII &mdash; 29 CFR 2560.503-1, Claims procedure</a></li>
    <li><a href="https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-147/section-147.136" target="_blank" rel="noopener">eCFR &mdash; 45 CFR 147.136, Internal claims and appeals and external review</a></li>
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/external-review/" target="_blank" rel="noopener">HealthCare.gov &mdash; External review</a></li>
    <li><a href="https://ecfr.io/Title-42/Section-438.402" target="_blank" rel="noopener">42 CFR 438.402 &mdash; Medicaid managed care grievance and appeal system</a></li>
</ul>
""",
})
