"""Guide: Fracture care billed as surgery."""

from guides import register

register("fracture-care-billed-as-surgery", {
    "title": "Broken Bone Billed as Surgery? Why, and What to Check",
    "meta_description": "Why a splinted broken bone can show up as surgery on your bill, when the code fits, what the 90-day package covers, and what to ask billing.",
    "published": "2026-12-16",
    "reviewed_on": "2026-12-16",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Can I be billed for surgery if nobody cut the skin?",
            "a": "Yes. Closed treatment of a fracture means the break is treated without opening the skin, and its codes are still in the surgery section of the code book. The label alone does not mean the bill is wrong.",
        },
        {
            "q": "Do I pay for every follow-up visit after fracture care?",
            "a": "Under Medicare's 90-day rule, routine recovery visits with the same practice are already in the price. X-rays are billed separately. Private plans can set their own rules, so ask yours before you pay for a routine check.",
        },
        {
            "q": "What does modifier 54 mean on a fracture bill?",
            "a": "It tells the insurer that this doctor gave the initial treatment but not the follow-up care. It matters when an emergency doctor treats the break and a different practice sees you afterward.",
        },
        {
            "q": "Who can change the code on my bill?",
            "a": "Only the hospital or practice that sent the claim can correct its own code. Your insurer can review the claim, but it usually works from the code it was sent. Ask the provider for a coding review and, if the code changes, a corrected claim.",
        },
    ],
    "body": """
<p class="lead">Your bill probably says surgery because the codes for treating a broken bone sit in the surgery section of the billing code book, even when nobody cuts the skin. That can be correct. But if the ER only put on a temporary splint and sent you to a specialist, a lower-priced splint code may be the one that fits.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surgery-label">What "surgery" means on this bill</a></li>
        <li><a href="#two-codes">Fracture treatment or just a splint?</a></li>
        <li><a href="#ninety-days">What the 90 days includes</a></li>
        <li><a href="#two-bills">Why the ER doctor and the orthopedist may both bill</a></li>
        <li><a href="#benefits">How the label changes your share</a></li>
        <li><a href="#real-case">A case where the code was wrong</a></li>
        <li><a href="#ask">What to say to the billing office</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surgery-label">What "surgery" means on this bill</h2>

<p>Doctors and hospitals bill with CPT codes, five-digit numbers for each service. Codes 20000 to 29999 cover bones, joints and muscles, and Medicare's coding manual files them under <a href="https://www.cms.gov/files/document/04-chapter4-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">"Surgery: Musculoskeletal System."</a> Setting a bone is in there. So is putting on a splint.</p>

<p>One large orthopedic practice tells its patients that the label <a href="https://tcomn.com/wp-content/uploads/2015/10/Fracture-Care-Brochure_cropped_1015.pdf" target="_blank" rel="noopener">"does not mean you had an operation."</a></p>

<h2 id="two-codes">Fracture treatment or just a splint?</h2>

<p>There are two common ways to bill the same ER visit.</p>

<ul>
    <li><strong>Fracture treatment code.</strong> The doctor treated the break itself. This can be done <em>without</em> moving the bone, so a cast or splint can count as treatment.</li>
    <li><strong>Visit plus splint code.</strong> The doctor examined you and protected the arm or leg until someone else could treat it.</li>
</ul>

<p>The American College of Emergency Physicians, quoting the code book, says a splint "used solely to temporarily stabilize the fracture for patient comfort" <a href="https://www.acep.org/administration/reimbursement/reimbursement-faqs/orthopedic-fracture--dislocation-management-faq" target="_blank" rel="noopener">is not closed treatment</a>. It also says a doctor may use the splint code or the fracture code for that care, but not both.</p>

<p>Here is how far apart the two sit. These are 2026 national rates from <a href="https://www.cms.gov/medicare/physician-fee-schedule/search/overview" target="_blank" rel="noopener">Medicare's fee schedule</a> for the <em>doctor's</em> part of care given in a hospital. They are a yardstick, not what a private plan pays, and the hospital bills its own charge on top.</p>

<table>
    <thead>
        <tr><th>Code</th><th>Plain meaning</th><th>Medicare doctor rate</th><th>Follow-up included?</th></tr>
    </thead>
    <tbody>
        <tr><td>29125</td><td>Short arm splint put on</td><td>About $41</td><td>No</td></tr>
        <tr><td>29515</td><td>Short leg splint put on</td><td>About $50</td><td>No</td></tr>
        <tr><td>28510</td><td>Broken toe, bone not moved</td><td>About $125</td><td>90 days</td></tr>
        <tr><td>25600</td><td>Broken wrist, bone not moved</td><td>About $342</td><td>90 days</td></tr>
        <tr><td>25605</td><td>Broken wrist, bone moved back into place</td><td>About $549</td><td>90 days</td></tr>
        <tr><td>24505</td><td>Broken upper arm, bone moved back into place</td><td>About $474</td><td>90 days</td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <h3>Look for "with manipulation"</h3>
    <p>Those words mean someone moved the bone back into line. If nobody did, ask about the code. You can <a href="/scan">upload the itemized bill for a free check</a> that compares each charge with the Medicare rate.</p>
</div>

<h2 id="ninety-days">What the 90 days includes</h2>

<p>The fracture code costs more partly because it is a package. Medicare calls it a <a href="https://www.cms.gov/files/document/mln907166-global-surgery-booklet.pdf" target="_blank" rel="noopener">global period</a>: one payment for the treatment and the routine recovery visits for 90 days after it.</p>

<p><strong>Usually inside the package:</strong> the first cast or splint being put on, routine checks, and taking the cast off.</p>

<p><strong>Usually billed on top:</strong> X-rays, and the first exam where the doctor decided how to treat the break. Orthopedic offices also tell patients to expect separate charges for cast materials and replacement casts. For Medicare hospital outpatient claims, though, cast and splint supplies are part of the procedure payment.</p>

<h2 id="two-bills">Why the ER doctor and the orthopedist may both bill</h2>

<p>Each can be paid for the part they did. If the emergency doctor treated the break but won't see you again, the code should carry <strong>modifier 54</strong>, which means initial care only. The office that takes over the recovery visits can then bill its share.</p>

<p>Under Medicare, the pieces together generally can't cost more than one doctor doing it all. So two full-price fracture codes for the same break, from two practices, are a fair reason to call. Our guide to <a href="/guides/one-surgery-billed-as-two/">one surgery billed as two</a> explains how to compare codes line by line. A separate bill from the hospital itself is normal. See <a href="/guides/anatomy-of-an-er-bill/">what's on an ER bill</a>.</p>

<h2 id="benefits">How the label changes your share</h2>

<p>Health plans often have one line for emergency room care and another for <a href="https://www.cms.gov/cciio/resources/forms-reports-and-other-resources/downloads/sample-completed-sbc-accessible-format-01-2020.pdf" target="_blank" rel="noopener">physician and surgeon fees</a>. If your plan has a flat ER copay but applies the deductible to surgery, the code can decide which one you pay. One hospital's patient handout warns that insurers <a href="https://www.monhealth.com/Uploads/Public/Documents/PMH/Fracture%20Care%20Billing%20-%20Aug%202022.pdf" target="_blank" rel="noopener">may apply a deductible or coinsurance</a> for this reason.</p>

<div class="bill-example">
    <p><strong>Example with made-up numbers.</strong> Your plan has a $250 ER copay that covers the visit and splint. Surgery goes to your $2,000 deductible, and you have paid none of it yet.</p>
    <table>
        <thead><tr><th>How the doctor's care is coded</th><th>Plan's allowed price</th><th>You pay</th></tr></thead>
        <tbody>
            <tr><td>ER visit + splint</td><td>$300 + $70 = $370</td><td>$250 copay</td></tr>
            <tr><td>ER visit + fracture treatment</td><td>$300 + $620 = $920</td><td>$250 copay + $620 deductible = $870</td></tr>
        </tbody>
    </table>
    <p>The second version is right if the doctor treated the fracture. It needs a second look if the splint was only a stopgap.</p>
</div>

<div class="key-takeaway">
    <h3>Get the codes before you call</h3>
    <p>A summary bill often leaves them out. <a href="/guides/how-to-get-itemized-hospital-bill/">Ask for an itemized bill</a> and the ER doctor's note, then read them side by side.</p>
</div>

<h2 id="real-case">A case where the code was wrong</h2>

<p><a href="https://kffhealthnews.org/health-care-costs/hospital-emergency-room-billing-error-splint-broken-arm/" target="_blank" rel="noopener">KFF Health News reported in 2022</a> on a Wisconsin ER bill for a broken arm. The hospital had charged $6,961.75 under code 24505, a fracture treatment code. The patient remembered only a splint. His wife, who oversees billing at his medical practice, questioned it.</p>

<p>The insurer had said the claim was processed correctly. The hospital then reviewed the records and wrote that it should have used the code for a splint. The new balance was $1,214.91, which was $2,100 less than before.</p>

<div class="key-takeaway">
    <h3>Check the hospital's side too</h3>
    <p>The doctor and the hospital each choose a code. A <a href="/scan">free bill check</a> can also point out duplicate lines and charges that are normally bundled.</p>
</div>

<h2 id="ask">What to say to the billing office</h2>

<blockquote>
    <p>"I'm calling about the fracture treatment code on my bill. My records describe a splint and a referral. Can a coder check whether this should be a visit and a splint code? If the fracture code is right, please tell me whether modifier 54 belongs on it and which follow-up visits are already included."</p>
</blockquote>

<p>Then ask for three things:</p>

<ol>
    <li>The review result in writing.</li>
    <li>A hold on the account while the review is open.</li>
    <li>If the code changes, a corrected claim sent to your insurer, so your share is worked out again.</li>
</ol>

<p>If the office says the code stands, ask which words in the chart support it. "Reduced," "reduction" or "manipulated" mean the bone was moved.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Can I be billed for surgery if nobody cut the skin?</h3>
        <p>Yes. Closed treatment of a fracture means the break is treated without opening the skin, and its codes are still in the surgery section of the code book. The label alone does not mean the bill is wrong.</p>
    </div>
    <div class="faq-item">
        <h3>Do I pay for every follow-up visit after fracture care?</h3>
        <p>Under Medicare's 90-day rule, routine recovery visits with the same practice are already in the price. X-rays are billed separately. Private plans can set their own rules, so ask yours before you pay for a routine check.</p>
    </div>
    <div class="faq-item">
        <h3>What does modifier 54 mean on a fracture bill?</h3>
        <p>It tells the insurer that this doctor gave the initial treatment but not the follow-up care. It matters when an emergency doctor treats the break and a different practice sees you afterward.</p>
    </div>
    <div class="faq-item">
        <h3>Who can change the code on my bill?</h3>
        <p>Only the hospital or practice that sent the claim can correct its own code. Your insurer can review the claim, but it usually works from the code it was sent. Ask the provider for a coding review and, if the code changes, a corrected claim.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/files/document/04-chapter4-ncci-medicare-policy-manual-2026-final.pdf" target="_blank" rel="noopener">CMS &mdash; NCCI Policy Manual 2026, Chapter 4</a></li>
    <li><a href="https://www.cms.gov/files/document/mln907166-global-surgery-booklet.pdf" target="_blank" rel="noopener">CMS &mdash; Global Surgery booklet</a></li>
    <li><a href="https://www.cms.gov/medicare/physician-fee-schedule/search/overview" target="_blank" rel="noopener">CMS &mdash; Physician Fee Schedule Look-up Tool (2026 rates, read December 16, 2026)</a></li>
    <li><a href="https://www.acep.org/administration/reimbursement/reimbursement-faqs/orthopedic-fracture--dislocation-management-faq" target="_blank" rel="noopener">American College of Emergency Physicians &mdash; Fracture and Dislocation FAQ</a></li>
    <li><a href="https://kffhealthnews.org/health-care-costs/hospital-emergency-room-billing-error-splint-broken-arm/" target="_blank" rel="noopener">KFF Health News &mdash; ER bill for a splinted broken arm</a></li>
</ul>
""",
})
