"""Guide: Is AI Medical Coding Raising Your Hospital Bill?"""

from guides import register

register("ai-medical-coding-higher-hospital-bills", {
    "title": "Is AI Medical Coding Raising Your Hospital Bill?",
    "meta_description": "Blue Cross plans say AI-era coding added $942 million in hospital costs. Hospitals dispute it. How to check the diagnosis codes and DRG on your own stay.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Can I find out whether AI was used to code my bill?",
            "a": "You can ask, but we found no federal rule that makes a hospital mark a bill as coded with AI. A more useful question is whether your medical record supports each diagnosis and charge, because that is the standard no matter who or what chose the code.",
        },
        {
            "q": "Does AI coding affect emergency room or clinic bills too?",
            "a": "The Blue Cross report looked at inpatient stays, where the diagnosis list helps set the payment. Emergency and clinic visits are usually billed by visit level and by service, so check the visit level code and each line instead.",
        },
        {
            "q": "What if a diagnosis on my record is simply wrong?",
            "a": "Tell both the billing office and the medical records department. You can ask for your record to be amended under HIPAA. If the hospital turns down the request, it has to explain why in writing.",
        },
        {
            "q": "Does a higher DRG mean the hospital did something improper?",
            "a": "No. Many patients really do have complications or other conditions that need more care. A higher-paying group is only a reason to look at the diagnosis behind it.",
        },
    ],
    "body": """
<p class="lead">It might be, but nobody has proved it for any single bill. In September 2026 the Blue Cross Blue Shield Association said a rise in how sick patients look on paper added about $942 million to its plans&rsquo; hospital costs over two years, and it pointed to AI coding tools. Hospitals say the report never checked whether the diagnoses were right. You can check that part for your own stay.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#dispute">What each side says</a></li>
        <li><a href="#secondary">How one extra diagnosis changes the price of a stay</a></li>
        <li><a href="#do-you-pay">When a higher DRG reaches your wallet</a></li>
        <li><a href="#test">Test each diagnosis with the coders&rsquo; own rule</a></li>
        <li><a href="#get">Where to find your codes, and what to say</a></li>
        <li><a href="#worth">When it&rsquo;s worth your time</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="dispute">What each side says</h2>

<table>
    <thead>
        <tr><th></th><th>Blue Cross Blue Shield Association</th><th>American Hospital Association</th></tr>
    </thead>
    <tbody>
        <tr><td>What changed</td><td>The share of its members&rsquo; hospital cases billed as medically complex <a href="https://fiercehealthcare.com/finance/hospitals-use-ai-coding-tools-cost-bcbsa-plans-942m-more-similar-care-analysis" target="_blank" rel="noopener">rose from 37% to 40%</a> between early 2023 and the end of 2025.</td><td>Hospital patients <a href="https://www.aha.org/news/blog/2026-10-05-better-information-better-care-how-coding-supports-todays-complex-patients" target="_blank" rel="noopener">are getting sicker</a>, and simpler cases have moved to outpatient care.</td></tr>
        <tr><td>Why</td><td>&ldquo;Systemic&rdquo; adoption of AI billing tools, with no matching change in the care delivered.</td><td>Technology helps capture conditions that were real but under-reported.</td></tr>
        <tr><td>Cost</td><td>$942 million over two years. Of that, $653 million came from secondary diagnoses, or about $11,000 per extra complex case.</td><td>More spending doesn&rsquo;t show a diagnosis was unsupported.</td></tr>
        <tr><td>The gap</td><td>Compares claims patterns across hospitals.</td><td>The analysis did not review medical records or identify which claims involved AI.</td></tr>
    </tbody>
</table>

<p>Both sides have money at stake. Insurers pay less when stays are coded as simpler, and hospitals are paid more when stays are coded as complex. Neither argument tells you whether <em>your</em> stay was coded correctly.</p>

<h2 id="secondary">How one extra diagnosis changes the price of a stay</h2>

<p>Many hospital stays are paid as a package. The stay is sorted into a <strong>diagnosis-related group (DRG)</strong>, and <a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps" target="_blank" rel="noopener">each DRG carries a payment weight</a>. Medicare sorts stays using the main diagnosis, <a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/ms-drg-classifications-and-software" target="_blank" rel="noopener">up to 24 additional diagnoses</a> and the procedures performed. Many private plans pay for stays in a similar way.</p>

<p>Those additional ones are <strong>secondary diagnoses</strong>: other conditions you had or developed. Examples are diabetes, a low blood count after surgery, or a kidney problem. Some secondary diagnoses count as a complication or comorbidity, labelled <strong>CC</strong>, or a major one, labelled <strong>MCC</strong>. One of those can move the whole stay to a higher-paying group, even when the surgery was the same.</p>

<p>The Blue Cross report singled out anemia from blood loss. At the hospitals that recorded it most, 13.7% of cases had the diagnosis, compared with 9.9% elsewhere, while <a href="https://fiercehealthcare.com/finance/hospitals-use-ai-coding-tools-cost-bcbsa-plans-942m-more-similar-care-analysis" target="_blank" rel="noopener">patients given the diagnosis there were less likely to get a transfusion</a> than diagnosed patients at other hospitals (16.9% versus 19.3%). The hospital association answers that a condition can affect monitoring, medication and risk <a href="https://www.aha.org/news/blog/2026-10-05-better-information-better-care-how-coding-supports-todays-complex-patients" target="_blank" rel="noopener">without leading to a transfusion</a>.</p>

<div class="key-takeaway">
    <h3>Start with the bill you have</h3>
    <p>A DRG sets the package price, but the itemized charges still deserve a look. <a href="/scan">Upload your bill free</a> to compare its charges with Medicare rates and flag possible duplicates and unbundled services.</p>
</div>

<h2 id="do-you-pay">When a higher DRG reaches your wallet</h2>

<p>Often it doesn&rsquo;t. It depends on how your plan splits the cost.</p>

<ul>
    <li><strong>Percentage coinsurance, below your out-of-pocket maximum:</strong> yes. <a href="https://www.healthcare.gov/glossary/co-insurance/" target="_blank" rel="noopener">Coinsurance</a> is a percentage of the allowed amount, so a higher package price raises your share.</li>
    <li><strong>Flat copay per stay or per day:</strong> usually no.</li>
    <li><strong>Out-of-pocket maximum already met:</strong> usually no for covered in-network care.</li>
    <li><strong>Original Medicare:</strong> usually no. You pay the <a href="https://www.medicare.gov/coverage/inpatient-hospital-care" target="_blank" rel="noopener">Part A deductible</a>, $1,736 in 2026 and $1,776 in 2027, and then $0 a day for the first 60 days of a benefit period, whatever the DRG.</li>
    <li><strong>No insurance:</strong> it depends on whether the hospital billed you by the line or by a package rate. Ask which.</li>
</ul>

<div class="bill-example">
    <p><strong>Example (made-up numbers)</strong></p>
    <p>The same surgery, for someone who has met the deductible, owes 20% coinsurance and is below the out-of-pocket maximum:</p>
    <table>
        <thead>
            <tr><th></th><th>No complicating diagnosis</th><th>With a complicating diagnosis</th></tr>
        </thead>
        <tbody>
            <tr><td>Plan&rsquo;s allowed amount</td><td>$14,000</td><td>$25,000</td></tr>
            <tr><td>Your 20%</td><td>$2,800</td><td>$5,000</td></tr>
        </tbody>
    </table>
    <p>One added diagnosis costs this patient $2,200 more. If it was real and treated, the bill is right. If not, it&rsquo;s worth questioning.</p>
</div>

<h2 id="test">Test each diagnosis with the coders&rsquo; own rule</h2>

<p>You don&rsquo;t need to argue about AI. The <a href="https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/ICD10CM/2027/ICD-10-CM-October-1-2026-FY27-Guidelines.pdf" target="_blank" rel="noopener">official coding guidelines</a> that took effect October 1, 2026 say an additional diagnosis can be reported on an inpatient stay only if it affected your care in at least one of these five ways:</p>

<ol>
    <li>A clinician evaluated it.</li>
    <li>You were treated for it.</li>
    <li>You had a test or procedure to diagnose it.</li>
    <li>It made your stay longer.</li>
    <li>It meant more nursing care or monitoring.</li>
</ol>

<p>The guidelines also say an abnormal lab result isn&rsquo;t coded unless the provider notes that it mattered. And an old condition with no bearing on this stay should be left out.</p>

<p>So for each diagnosis, look for one line in your chart. A low blood count that was rechecked twice and treated with iron passes. A diagnosis that shows up only on the claim, with no note, test or treatment anywhere, is one to ask about.</p>

<div class="key-takeaway">
    <h3>New to diagnosis and DRG codes?</h3>
    <p>Our guide to <a href="/guides/icd10-drg-codes/">ICD-10 and DRG codes</a> explains the numbers. If you had an ER visit and weren&rsquo;t admitted, see <a href="/guides/er-level-5-charge-99285/">how ER visit levels are chosen</a> instead.</p>
</div>

<h2 id="get">Where to find your codes, and what to say</h2>

<p>Your regular bill rarely shows diagnoses. Ask the hospital for its claim form, the UB-04. The main diagnosis sits in <a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c25.pdf" target="_blank" rel="noopener">box 67</a>, with the other diagnoses next to it. Our <a href="/guides/ub-04-claim-form-hospital-bill/">UB-04 guide</a> has request wording. Then ask your insurer for the DRG it paid.</p>

<p>Call the hospital&rsquo;s billing office with your list:</p>

<blockquote>
    <p>"I&rsquo;m reviewing the claim for my stay from [dates]. Can you tell me the final DRG, and which secondary diagnosis placed it in that group?</p>
    <p>&ldquo;I don&rsquo;t see [diagnosis] in my discharge summary, and I don&rsquo;t remember being tested or treated for it. Please have a coding supervisor check that the record supports it, and send me the answer in writing. If it isn&rsquo;t supported, I&rsquo;m asking for a corrected claim to my insurer.&rdquo;</p>
</blockquote>

<p>Keep the tone neutral. You are asking for a check, not making an accusation. Also call your insurer and ask it to review the same diagnosis. It has its own reasons to want the claim right.</p>

<div class="key-takeaway">
    <h3>Put the question in writing</h3>
    <p>A phone call is easy to lose track of. Use our <a href="/guides/medical-bill-dispute-letter/">dispute letter templates</a>, and <a href="/scan">check the rest of the bill</a> first so you can raise everything in one letter.</p>
</div>

<h2 id="worth">When it&rsquo;s worth your time</h2>

<p>Check the diagnosis list if you were admitted, you owe a percentage of the cost, and the amount is large enough to matter. Skip it if you owe a flat copay or your out-of-pocket maximum is already met, unless you want your medical record corrected for its own sake. A wrong diagnosis can follow you to the next doctor, and that can be a better reason to fix it than the money.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Can I find out whether AI was used to code my bill?</h3>
        <p>You can ask, but we found no federal rule that makes a hospital mark a bill as coded with AI. A more useful question is whether your medical record supports each diagnosis and charge, because that is the standard no matter who or what chose the code.</p>
    </div>
    <div class="faq-item">
        <h3>Does AI coding affect emergency room or clinic bills too?</h3>
        <p>The Blue Cross report looked at inpatient stays, where the diagnosis list helps set the payment. Emergency and clinic visits are usually billed by visit level and by service, so check the visit level code and each line instead.</p>
    </div>
    <div class="faq-item">
        <h3>What if a diagnosis on my record is simply wrong?</h3>
        <p>Tell both the billing office and the medical records department. You can ask for your record to be amended under HIPAA. If the hospital turns down the request, it has to explain why in writing.</p>
    </div>
    <div class="faq-item">
        <h3>Does a higher DRG mean the hospital did something improper?</h3>
        <p>No. Many patients really do have complications or other conditions that need more care. A higher-paying group is only a reason to look at the diagnosis behind it.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://fiercehealthcare.com/finance/hospitals-use-ai-coding-tools-cost-bcbsa-plans-942m-more-similar-care-analysis" target="_blank" rel="noopener">Fierce Healthcare &mdash; Hospitals&rsquo; use of AI coding tools cost BCBSA plans $942M more (September 24, 2026)</a></li>
    <li><a href="https://www.aha.org/news/blog/2026-10-05-better-information-better-care-how-coding-supports-todays-complex-patients" target="_blank" rel="noopener">American Hospital Association &mdash; How coding supports today&rsquo;s complex patients (October 5, 2026)</a></li>
    <li><a href="https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/ICD10CM/2027/ICD-10-CM-October-1-2026-FY27-Guidelines.pdf" target="_blank" rel="noopener">CDC &mdash; ICD-10-CM Official Guidelines for Coding and Reporting, FY 2027</a></li>
    <li><a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/ms-drg-classifications-and-software" target="_blank" rel="noopener">CMS &mdash; MS-DRG classifications and software</a></li>
    <li><a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps" target="_blank" rel="noopener">CMS &mdash; Acute inpatient prospective payment system</a></li>
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c25.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, Chapter 25 (UB-04)</a></li>
    <li><a href="https://www.medicare.gov/coverage/inpatient-hospital-care" target="_blank" rel="noopener">Medicare.gov &mdash; Inpatient hospital care</a></li>
    <li><a href="https://www.healthcare.gov/glossary/co-insurance/" target="_blank" rel="noopener">HealthCare.gov &mdash; Coinsurance</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/164.526" target="_blank" rel="noopener">45 CFR 164.526 &mdash; Amendment of protected health information</a></li>
</ul>
""",
})
