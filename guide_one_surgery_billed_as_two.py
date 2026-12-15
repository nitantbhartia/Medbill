"""Guide: One Surgery Billed as Two? How to Check the Codes."""

from guides import register

register("one-surgery-billed-as-two", {
    "title": "One Surgery Billed as Two? How to Check the Codes",
    "meta_description": "Two procedures in one operation can both be billed, but the second is often discounted or bundled. Check modifiers 50, 51 and 59 against your op report.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Why do I have a surgeon bill and a hospital bill for the same operation?",
            "a": "That is normal. The surgeon bills for doing the operation, and the hospital or surgery center bills for the room, staff and supplies. Anesthesia and pathology often bill separately too. It becomes a question when the same biller charges twice for one procedure.",
        },
        {
            "q": "Does my private insurer have to follow the 50% rule for a second procedure?",
            "a": "Not automatically. The 50% reduction described here is a Medicare payment rule. Many private plans have similar policies, but the contract between the plan and the provider decides. Ask your insurer for its multiple procedure policy.",
        },
        {
            "q": "What if two surgeons operated on me the same day?",
            "a": "Two surgeons can each bill for their own work, such as in a trauma case. Ask for both operative reports and check that each one describes the procedure that surgeon billed.",
        },
        {
            "q": "Is the operative report the same as the itemized bill?",
            "a": "No. The itemized bill lists charges and codes. The operative report is the surgeon's description of what was done. You need both, because the question is whether the codes match the description.",
        },
    ],
    "body": """
<p class="lead">Two charges from one trip to the operating room aren&rsquo;t always a mistake. A surgeon who does two separate procedures can bill for both, but the second is often paid at a reduced rate, and some pairs of codes shouldn&rsquo;t be billed together at all. The operative report will tell you which case you have.</p>

<p>KFF Health News has followed this problem for years. In 2024 it reported on a Washington state woman whose surgery center charged <a href="https://kffhealthnews.org/health-care-costs/bill-of-the-month-one-surgery-charged-for-two-collections-lawsuit/" target="_blank" rel="noopener">$4,810 for each of two operations</a>, one to have her tubes tied and one to treat endometriosis the surgeon found while doing it. She had been on the table once. In March 2026 it described a Pennsylvania patient facing $5,250 in coinsurance after surgery that she said involved one incision but was billed as two. Federal guidelines note that the two codes used generally can&rsquo;t be <a href="https://kffhealthnews.org/health-care-costs/insurers-pay-high-prices-premiums-coinsurance-cost-control-inflation-patients/" target="_blank" rel="noopener">billed together for the same encounter</a>.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#legit">When two charges are fair, and when they aren&rsquo;t</a></li>
        <li><a href="#modifiers">Three modifiers that explain a second line</a></li>
        <li><a href="#op-report">Read the operative report in ten minutes</a></li>
        <li><a href="#math">What the discount is worth</a></li>
        <li><a href="#ask">Who to call, in order</a></li>
        <li><a href="#fine">If both charges turn out to be right</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="legit">When two charges are fair, and when they aren&rsquo;t</h2>

<table>
    <thead>
        <tr><th>What happened in the operating room</th><th>How it should usually look</th></tr>
    </thead>
    <tbody>
        <tr><td>Two separate procedures, same surgeon, same session</td><td>Both codes are listed. Medicare pays <a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c12.pdf" target="_blank" rel="noopener">100% for the highest-valued one and 50%</a> for each of the next ones, up to five.</td></tr>
        <tr><td>The same procedure on both sides, such as both knees</td><td>One code with modifier 50. Medicare treats it as <a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c12.pdf" target="_blank" rel="noopener">150% of one procedure</a>, not 200%.</td></tr>
        <tr><td>A smaller step needed to do the main surgery, such as opening the abdomen or looking around first</td><td>One charge. Surgical access is <a href="https://www.cms.gov/files/document/01-chapter1-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">part of the main procedure</a>.</td></tr>
        <tr><td>A biopsy of the same spot that was then removed</td><td>Often one charge. A biopsy counts separately only in certain cases, such as when the result led straight to the bigger procedure.</td></tr>
        <tr><td>A return to the operating room later that day for a complication</td><td>Can be a second charge. Ask for the second operative report.</td></tr>
    </tbody>
</table>

<p>The facility follows a similar pattern. When Medicare patients have several procedures in one session, a hospital outpatient department gets the <a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c04.pdf" target="_blank" rel="noopener">full amount for the highest-weighted one and 50%</a> for the others. Surgery centers have <a href="https://www.law.cornell.edu/cfr/text/42/416.172" target="_blank" rel="noopener">the same kind of discount</a>. The reason is simple: there was only one setup, one anesthesia start and one recovery.</p>

<h2 id="modifiers">Three modifiers that explain a second line</h2>

<p>A modifier is a two-character tag after a billing code. These are the ones to look for:</p>

<ul>
    <li><strong>Modifier 51, multiple procedures.</strong> Marks additional procedures by the same surgeon on the same day. It signals that the discount should apply.</li>
    <li><strong>Modifier 50, both sides.</strong> One line for a procedure done on the left and right. If you see the code twice <em>and</em> a 50, ask why.</li>
    <li><strong>Modifier 59, distinct service.</strong> Says two procedures that are usually bundled were truly separate, mainly because they were done at <a href="https://www.cms.gov/files/document/01-chapter1-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">different places on the body or in different encounters</a>. Medicare&rsquo;s own manual says it is &ldquo;often used incorrectly.&rdquo;</li>
</ul>

<p>Behind modifier 59 is a Medicare list called the <a href="https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits" target="_blank" rel="noopener">National Correct Coding Initiative (NCCI)</a>. It names pairs of codes that shouldn&rsquo;t normally be paid together. Private plans set their own bundling rules, so ask yours which ones it applied.</p>

<div class="key-takeaway">
    <h3>Two surgical lines on one date?</h3>
    <p>You don&rsquo;t have to know the code pairs. <a href="/scan">Upload the itemized bill free</a>, and BillKarma flags possible duplicates and unbundling and shows the Medicare rate for each code. The <a href="/guides/upcoding-unbundling-hospital-bills/">unbundling guide</a> explains the rule in more depth.</p>
</div>

<h2 id="op-report">Read the operative report in ten minutes</h2>

<p>The operative report is the surgeon&rsquo;s written account. You have a <a href="https://www.law.cornell.edu/cfr/text/45/164.524" target="_blank" rel="noopener">right to a copy</a>, and it&rsquo;s often in your patient portal. Skip the medical detail and look for five things:</p>

<ol>
    <li><strong>&ldquo;Procedures performed.&rdquo;</strong> Count them. This list should match the billed codes.</li>
    <li><strong>Incisions or sites.</strong> One site or two? Left, right or both?</li>
    <li><strong>Start and stop times.</strong> One session or two?</li>
    <li><strong>The reason for the second procedure.</strong> Was it its own problem, or a step toward the first?</li>
    <li><strong>The surgeon&rsquo;s name.</strong> Does it match the bill?</li>
</ol>

<p>Then line up the report, the bill and your Explanation of Benefits. If your insurer already refused or reduced one line and the provider is billing you for that part, the problem may be the bill to you rather than the coding.</p>

<h2 id="math">What the discount is worth</h2>

<div class="bill-example">
    <p><strong>Example (made-up numbers)</strong></p>
    <p>Two separate procedures in one session. Your plan allows $4,000 for the first and $3,000 for the second, uses the 50% rule, and you owe 20%.</p>
    <table>
        <thead>
            <tr><th></th><th>No discount applied</th><th>Discount applied</th></tr>
        </thead>
        <tbody>
            <tr><td>First procedure</td><td>$4,000</td><td>$4,000</td></tr>
            <tr><td>Second procedure</td><td>$3,000</td><td>$1,500</td></tr>
            <tr><td>Total allowed</td><td>$7,000</td><td>$5,500</td></tr>
            <tr><td><strong>Your 20%</strong></td><td><strong>$1,400</strong></td><td><strong>$1,100</strong></td></tr>
        </tbody>
    </table>
    <p>The missing discount costs you $300. If the second code should have been bundled, the allowed total is $4,000 and your share is $800.</p>
</div>

<div class="key-takeaway">
    <h3>Compare each code with Medicare</h3>
    <p>Enter both surgical codes in the <a href="/calculator">rate calculator</a>. If the second one is much smaller than the first, that also hints at which charge is worth your time.</p>
</div>

<h2 id="ask">Who to call, in order</h2>

<p><strong>1. Your insurer.</strong> Ask: &ldquo;Did you apply your multiple procedure reduction to these two codes? Is this pair subject to a bundling edit? If a line was denied, can this in-network provider bill me for it?&rdquo;</p>

<p><strong>2. The biller,</strong> in writing:</p>

<blockquote>
    <p>&ldquo;I had one operation on [date]. My bill lists [code A] and [code B] as separate surgical charges. The operative report describes [one site / one session / one procedure]. Please have a certified coder review whether both codes are supported, whether a multiple procedure reduction applies, and whether modifier [51 / 59 / 50] was used correctly. Please hold the account and send me the result in writing.&rdquo;</p>
</blockquote>

<p><strong>3. Your insurer again, if you disagree.</strong> Ask for a claim review and send the operative report. Our <a href="/guides/medical-bill-dispute-letter/">dispute letter templates</a> can help you put it together.</p>

<p>In the 2024 case, the surgery center turned the debt over to a collection agency, which took the patient to court. She answered in writing and showed up at two hearings, and the judge <a href="https://kffhealthnews.org/health-care-costs/bill-of-the-month-one-surgery-charged-for-two-collections-lawsuit/" target="_blank" rel="noopener">refused to rule for the agency without a trial</a>. If that happens to you, don&rsquo;t ignore the papers. Contact legal aid or a consumer attorney, and bring the operative report.</p>

<div class="key-takeaway">
    <h3>More than one biller involved?</h3>
    <p>If the two charges come from different companies, start with our guide to <a href="/guides/multiple-bills-one-hospital-visit/">multiple bills for one hospital visit</a>. If they come from one, <a href="/scan">scan that bill</a> and send the flagged lines with your letter.</p>
</div>

<h2 id="fine">If both charges turn out to be right</h2>

<p>Then you know you paid for two pieces of work, with the second priced fairly. Ask whether the insurer&rsquo;s discount reached your share, and whether the hospital offers financial assistance on what&rsquo;s left. And next time a surgeon says &ldquo;while we&rsquo;re in there,&rdquo; ask how it will be billed.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Why do I have a surgeon bill and a hospital bill for the same operation?</h3>
        <p>That is normal. The surgeon bills for doing the operation, and the hospital or surgery center bills for the room, staff and supplies. Anesthesia and pathology often bill separately too. It becomes a question when the same biller charges twice for one procedure.</p>
    </div>
    <div class="faq-item">
        <h3>Does my private insurer have to follow the 50% rule for a second procedure?</h3>
        <p>Not automatically. The 50% reduction described here is a Medicare payment rule. Many private plans have similar policies, but the contract between the plan and the provider decides. Ask your insurer for its multiple procedure policy.</p>
    </div>
    <div class="faq-item">
        <h3>What if two surgeons operated on me the same day?</h3>
        <p>Two surgeons can each bill for their own work, such as in a trauma case. Ask for both operative reports and check that each one describes the procedure that surgeon billed.</p>
    </div>
    <div class="faq-item">
        <h3>Is the operative report the same as the itemized bill?</h3>
        <p>No. The itemized bill lists charges and codes. The operative report is the surgeon's description of what was done. You need both, because the question is whether the codes match the description.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://kffhealthnews.org/health-care-costs/bill-of-the-month-one-surgery-charged-for-two-collections-lawsuit/" target="_blank" rel="noopener">KFF Health News &mdash; Bill of the Month: one surgery, charged for two (August 2024)</a></li>
    <li><a href="https://kffhealthnews.org/health-care-costs/insurers-pay-high-prices-premiums-coinsurance-cost-control-inflation-patients/" target="_blank" rel="noopener">KFF Health News &mdash; Even patients are shocked by the prices their insurers will pay (March 2026)</a></li>
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c12.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, Chapter 12 (multiple and bilateral surgeries)</a></li>
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c04.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, Chapter 4 (outpatient hospital)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/42/416.172" target="_blank" rel="noopener">42 CFR 416.172 &mdash; Surgery center payment for multiple procedures</a></li>
    <li><a href="https://www.cms.gov/files/document/01-chapter1-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">CMS &mdash; NCCI Policy Manual 2026, Chapter 1</a></li>
    <li><a href="https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits" target="_blank" rel="noopener">CMS &mdash; National Correct Coding Initiative edits</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/164.524" target="_blank" rel="noopener">45 CFR 164.524 &mdash; Access to protected health information</a></li>
</ul>
""",
})
