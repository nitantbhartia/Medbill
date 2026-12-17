"""Guide: Saw a nurse practitioner, billed as a doctor."""

from guides import register

register("saw-nurse-practitioner-billed-as-doctor", {
    "title": "Saw a Nurse Practitioner but Billed for a Doctor?",
    "meta_description": "Why a doctor's name can appear on your claim when you saw an NP or PA, when Medicare allows it, how to check the NPI, and what to ask.",
    "published": "2026-12-16",
    "reviewed_on": "2026-12-16",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Does the doctor have to come into the room?",
            "a": "Not at every visit under Medicare's incident-to rule. The doctor must have started the treatment, stay involved in it, and supervise the visit. For a brand-new problem, the doctor generally has to see you.",
        },
        {
            "q": "Do these rules cover physician assistants too?",
            "a": "Yes. Medicare pays physician assistants and nurse practitioners at the same 85 percent level when they bill under their own names, and both can work under the incident-to rule.",
        },
        {
            "q": "Can I ask to see a doctor instead?",
            "a": "You can ask when you book, and again at check-in. The office may have a longer wait for a doctor. Asking ahead works better than disputing the bill later, because seeing an NP is not a billing error by itself.",
        },
        {
            "q": "My copay was the same. Is it still worth asking?",
            "a": "It can be. A flat copay usually won't change, but the record of who treated you should be right. If you have a deductible or coinsurance, a lower allowed price could lower your share.",
        },
    ],
    "body": """
<p class="lead">A doctor's name on the claim for a visit with a nurse practitioner (NP) is often allowed. Medicare and some private plans let an office bill certain follow-up visits under the supervising doctor. It deserves a question when the visit was for a new problem, when you were a new patient, or when you have no link to the doctor named.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#three-ways">Three ways an NP visit can be billed</a></li>
        <li><a href="#when-to-ask">When it fits, and when to ask</a></li>
        <li><a href="#money">How much money is at stake?</a></li>
        <li><a href="#private-plans">Private plans set their own rules</a></li>
        <li><a href="#check">How to check your own claim</a></li>
        <li><a href="#script">What to say</a></li>
        <li><a href="#report">If the answer doesn't add up</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="three-ways">Three ways an NP visit can be billed</h2>

<p>The same rules cover physician assistants (PAs). Under Medicare, the visit usually follows one of these paths.</p>

<table>
    <thead>
        <tr><th>Path</th><th>Name on the claim</th><th>Medicare's rate</th><th>Where it's used</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Direct</strong></td><td>The NP or PA</td><td>85% of the doctor rate</td><td>Offices and hospitals</td></tr>
        <tr><td><strong>Incident-to</strong></td><td>The supervising doctor</td><td>100%</td><td>Offices, not hospitals</td></tr>
        <tr><td><strong>Split or shared</strong></td><td>Whoever did the larger part</td><td>100% if the doctor, 85% if the NP or PA</td><td>Hospitals, including the ER</td></tr>
    </tbody>
</table>

<p>"Incident-to" is billing shorthand. It means the visit was part of a treatment the doctor already started. <a href="https://www.cms.gov/medicare/payment/fee-schedules/physician-fee-schedule/advanced-practice-non-physician-practitioners/incident-services-supplies" target="_blank" rel="noopener">Medicare's rule</a> says the doctor must have done the first service and must stay actively involved. The doctor also has to supervise the visit, and for many services Medicare now accepts supervision by live video.</p>

<p>So you might not see the doctor at all that day, and the claim can still be right.</p>

<h2 id="when-to-ask">When it fits, and when to ask</h2>

<table>
    <thead>
        <tr><th>Your visit</th><th>Doctor's name on the claim</th></tr>
    </thead>
    <tbody>
        <tr><td>Blood pressure check with the NP; your doctor set the plan and still manages it</td><td>Can fit incident-to</td></tr>
        <tr><td>First visit to the practice, NP only</td><td>Ask. Incident-to isn't meant for new patients</td></tr>
        <tr><td>Regular patient, new problem, NP only</td><td>Ask. The doctor should have seen you and started the treatment</td></tr>
        <tr><td>ER or hospital visit with both a PA and a doctor</td><td>Can fit the split or shared rule</td></tr>
        <tr><td>ER or hospital visit, PA only as far as you know</td><td>Ask who did the larger part. The record must name both people</td></tr>
        <tr><td>A doctor you've never heard of</td><td>Ask. It may be the supervising doctor, or a simple mix-up</td></tr>
    </tbody>
</table>

<p>These rows follow <a href="https://www.aafp.org/practice-operations/billing-and-coding/billing-for-non-physician-clinician-services" target="_blank" rel="noopener">family doctors' billing guidance</a> and the federal rule on <a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol3/pdf/CFR-2025-title42-vol3-sec415-140.pdf" target="_blank" rel="noopener">split or shared visits</a>. They describe Medicare, so a private plan may differ. "Ask" doesn't mean someone did something wrong. A doctor may have stepped in without you knowing.</p>

<div class="key-takeaway">
    <h3>The visit level matters more</h3>
    <p>A visit billed at too high a level can cost you more than the name on the claim. <a href="/scan">Check your bill for free</a> to see how each charge compares with the Medicare rate.</p>
</div>

<h2 id="money">How much money is at stake?</h2>

<p>For one office visit, often not much. Here is the math using Medicare's 2026 national rate for a common follow-up visit, code 99213.</p>

<div class="bill-example">
    <p><strong>Example: one follow-up visit, Part B deductible already met</strong></p>
    <table>
        <thead><tr><th></th><th>Billed under the doctor</th><th>Billed under the NP</th></tr></thead>
        <tbody>
            <tr><td>Medicare rate</td><td>$95.19</td><td>$80.91 (85%)</td></tr>
            <tr><td>Patient's 20% share</td><td>$19.04</td><td>$16.18</td></tr>
        </tbody>
    </table>
    <p>The difference to the patient is $2.86. If the deductible isn't met, it is the full $14.28.</p>
</div>

<p>It adds up over many visits or with a high-deductible plan, where you pay the whole allowed price yourself. With a flat copay, your cost probably won't change.</p>

<h2 id="private-plans">Private plans set their own rules</h2>

<p>Don't assume Medicare's rules apply to a job-based or Marketplace plan. Two recent changes show how far they vary:</p>

<ul>
    <li><strong>Independence Blue Cross</strong> said that from February 1, 2026, visits billed under the doctor's number with an incident-to marker would be <a href="https://provcomm.ibx.com/pnc-ibc/news/Pages/New-reimbursement-policy-for-Advanced-Practice-Provider-services-will-be-effective-February-1-2026.aspx" target="_blank" rel="noopener">paid at 85 percent</a> of its standard doctor rate.</li>
    <li><strong>Blue Cross Blue Shield of Michigan</strong> began requiring a claim marker, modifier SA, on September 1, 2026. From <a href="https://www.msms.org/sites/default/files/2026-08/incident-to-reimbursement-policy-faq-highlights.pdf" target="_blank" rel="noopener">March 1, 2027</a>, providers who can enroll with the plan must bill its commercial members under their own number. Some services, including urgent care, are excluded.</li>
</ul>

<p>If your plan made a change like this, the name on your claims may switch from the doctor to the NP in 2027 even though nothing about your visits did.</p>

<h2 id="check">How to check your own claim</h2>

<ol>
    <li><strong>Write down who you saw.</strong> The visit summary or patient portal usually lists the name and letters after it, such as NP, PA, MD or DO.</li>
    <li><strong>Find the provider name on your insurer's statement.</strong> This is the explanation of benefits, or the Medicare Summary Notice. It may show the practice instead of a person. Our guide shows <a href="/guides/explanation-of-benefits-eob/">how to read an EOB</a>.</li>
    <li><strong>Ask for the rendering provider's NPI.</strong> That is the 10-digit ID of the person the claim says treated you. Your insurer or the billing office can give it to you.</li>
    <li><strong>Look it up.</strong> The government's <a href="https://www.cms.gov/medicare/regulations-guidance/administrative-simplification/data-dissemination" target="_blank" rel="noopener">NPI Registry</a> is free to search by number or name.</li>
    <li><strong>Ask about markers.</strong> Modifier SA or FS on the line can explain the name. FS is Medicare's marker for a split or shared visit.</li>
</ol>

<div class="key-takeaway">
    <h3>No codes on your bill?</h3>
    <p>Request the detailed version first. Our guide covers <a href="/guides/how-to-get-itemized-hospital-bill/">how to get an itemized bill</a> and what it should list.</p>
</div>

<h2 id="script">What to say</h2>

<blockquote>
    <p>"I saw [name], a nurse practitioner, on [date]. The claim lists Dr. [name]. Was this billed as incident-to or as a split or shared visit? If so, can you tell me what in the record supports that? If not, please send a corrected claim under the person who treated me."</p>
</blockquote>

<p>Keep it friendly. The front desk may not know the answer, so ask for the billing manager or compliance contact, and ask for a reply in writing.</p>

<div class="key-takeaway">
    <h3>Check the rest of the visit too</h3>
    <p>If you're already calling, have the other lines ready. A <a href="/scan">free bill scan</a> flags possible duplicates and services that are usually bundled together.</p>
</div>

<h2 id="report">If the answer doesn't add up</h2>

<p>Start with the office. Medicare itself <a href="https://www.medicare.gov/basics/reporting-medicare-fraud-and-abuse" target="_blank" rel="noopener">tells people to call the provider</a> if a charge looks incorrect. If that doesn't settle it:</p>

<ul>
    <li><strong>Medicare:</strong> call 1-800-MEDICARE (1-800-633-4227), or your local <a href="https://smpresource.org/" target="_blank" rel="noopener">Senior Medicare Patrol</a> at 877-808-2468. These programs help people with Medicare spot and report errors and abuse.</li>
    <li><strong>Private insurance:</strong> call the number on your card and ask for a claim review. Give the date, the claim number, who you saw and who was listed.</li>
</ul>

<p>Report what you know, such as the date, the names and what happened. You don't need to prove why it happened. If you aren't sure who should fix it, see <a href="/guides/hospital-or-insurer-who-to-call/">whether to call the provider or the insurer</a>.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does the doctor have to come into the room?</h3>
        <p>Not at every visit under Medicare's incident-to rule. The doctor must have started the treatment, stay involved in it, and supervise the visit. For a brand-new problem, the doctor generally has to see you.</p>
    </div>
    <div class="faq-item">
        <h3>Do these rules cover physician assistants too?</h3>
        <p>Yes. Medicare pays physician assistants and nurse practitioners at the same 85 percent level when they bill under their own names, and both can work under the incident-to rule.</p>
    </div>
    <div class="faq-item">
        <h3>Can I ask to see a doctor instead?</h3>
        <p>You can ask when you book, and again at check-in. The office may have a longer wait for a doctor. Asking ahead works better than disputing the bill later, because seeing an NP is not a billing error by itself.</p>
    </div>
    <div class="faq-item">
        <h3>My copay was the same. Is it still worth asking?</h3>
        <p>It can be. A flat copay usually won't change, but the record of who treated you should be right. If you have a deductible or coinsurance, a lower allowed price could lower your share.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/medicare/payment/fee-schedules/physician-fee-schedule/advanced-practice-non-physician-practitioners/incident-services-supplies" target="_blank" rel="noopener">CMS &mdash; Incident-to services and supplies</a></li>
    <li><a href="https://www.cms.gov/medicare/payment/fee-schedules/physician-fee-schedule/advanced-practice-non-physician-practitioners/advanced-practice-registered-nurses-aprns" target="_blank" rel="noopener">CMS &mdash; Advanced practice registered nurses</a></li>
    <li><a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol2/pdf/CFR-2025-title42-vol2-sec410-26.pdf" target="_blank" rel="noopener">42 CFR 410.26 &mdash; Incident-to rule</a></li>
    <li><a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol3/pdf/CFR-2025-title42-vol3-sec415-140.pdf" target="_blank" rel="noopener">42 CFR 415.140 &mdash; Split or shared visits</a></li>
    <li><a href="https://www.aafp.org/practice-operations/billing-and-coding/billing-for-non-physician-clinician-services" target="_blank" rel="noopener">American Academy of Family Physicians &mdash; Billing for non-physician clinicians</a></li>
</ul>
""",
})
