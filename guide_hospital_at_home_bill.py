"""Guide: Hospital at Home Bill."""

from guides import register

register("hospital-at-home-bill", {
    "title": "Hospital at Home Bill: What You Owe and What to Check",
    "meta_description": "Hospital at home is billed as an inpatient stay, so your inpatient deductible applies. See the codes, 2026 and 2027 Medicare costs, and extras to question.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-26",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Is hospital at home cheaper for the patient?",
            "a": "Usually not through the bill itself. Original Medicare charges the same Part A deductible wherever the inpatient care happens. MedPAC found that the allowed charges hospitals recorded ran lower for home cases, but Medicare pays the hospital the same amount either way.",
        },
        {
            "q": "Can I say no to hospital at home?",
            "a": "Yes. MedPAC describes the Medicare program as voluntary, and UMass Memorial Health tells patients they can decline and stay in the hospital. Ask the care team what would change about your bill and your insurance approval either way.",
        },
        {
            "q": "Is hospital at home the same as home health care?",
            "a": "No. Home health is a set of shorter visits, usually after you leave the hospital, with its own billing rules. Hospital at home is an inpatient admission that takes place in your house, with round-the-clock access to the hospital's team.",
        },
        {
            "q": "Does it count as a hospital stay for nursing home coverage?",
            "a": "Ask before you leave the program. Medicare's skilled nursing coverage depends on having a qualifying inpatient stay, and hospital at home is billed as inpatient care. Have the case manager confirm your inpatient admission date and number of inpatient days in writing.",
        },
    ],
    "body": """
<p class="lead">A hospital at home stay is billed as a hospital admission, not as home health. With Original Medicare you owe the same Part A deductible you would owe in a hospital bed: $1,736 in 2026 or $1,776 in 2027. Private plans that cover it may apply your inpatient cost share. The main things to check are the dates, the status, and separate charges for items that belong inside the stay.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#is-it-still-available">The program now runs to September 30, 2030</a></li>
        <li><a href="#codes">How to spot it on the bill</a></li>
        <li><a href="#what-you-owe">What you owe, by type of coverage</a></li>
        <li><a href="#inside-the-stay">Items that should already be part of the stay</a></li>
        <li><a href="#status">Make sure the record says &ldquo;inpatient&rdquo;</a></li>
        <li><a href="#before-you-agree">If the offer is on the table now</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="is-it-still-available">The program now runs to September 30, 2030</h2>

<p>Medicare calls it <strong>Acute Hospital Care at Home</strong>. Approved hospitals can admit you as an inpatient but treat you in your own home. It started in the pandemic, and Congress kept renewing it for short periods. The last short deadline was January 30, 2026. A law passed in 2026 moved the end date to <a href="https://www.law.cornell.edu/uscode/text/42/1395cc-7" target="_blank" rel="noopener">September 30, 2030</a>.</p>

<p>Under that law, you can enter only if you are already a hospital inpatient, or you are in the hospital&rsquo;s emergency department and it decides you need inpatient-level care. The hospital must give you the same standard of care it would give you inside the building.</p>

<h2 id="codes">How to spot it on the bill</h2>

<p>Since July 2022, hospitals have had <a href="https://www.cms.gov/regulations-and-guidance/guidance/transmittals/transmittals/r11191otn" target="_blank" rel="noopener">two codes for tracking these stays</a> on inpatient claims:</p>

<ul>
    <li><strong>Revenue code 0161</strong>, &ldquo;Hospital at Home.&rdquo; This is the room-and-board line for the days you were at home. A revenue code is the number that names the department or type of charge.</li>
    <li><strong>Occurrence span code 82</strong>, the from and through dates of your care at home.</li>
</ul>

<p>Seeing &ldquo;room and board&rdquo; for days you slept in your own bed looks wrong. On these claims it isn&rsquo;t. Code 0161 is how the hospital reports those days. What would be wrong is a regular hospital room charge <em>and</em> a 0161 charge for the same night.</p>

<p>If you spent the first night or two in the building, expect both kinds of room line, with dates that meet but don&rsquo;t overlap.</p>

<h2 id="what-you-owe">What you owe, by type of coverage</h2>

<table>
    <thead><tr><th>Coverage</th><th>What usually applies</th></tr></thead>
    <tbody>
        <tr><td>Original Medicare</td><td>The <a href="https://www.medicare.gov/coverage/inpatient-hospital-care" target="_blank" rel="noopener">Part A inpatient deductible</a>: $1,736 per benefit period in 2026, $1,776 in 2027. Then $0 a day through day 60. Doctor services fall under Part B, which generally pays 80% of the approved amount.</td></tr>
        <tr><td>Medicare Advantage</td><td>Your plan&rsquo;s inpatient copays, which can start on day 1. Ask whether the plan approved the home part of the stay.</td></tr>
        <tr><td>Employer or Marketplace plan</td><td>It depends on the plan. One insurer, <a href="https://resources.massgeneralbrighamhealthplan.org/providers/Hospital-at-Home-FAQ.pdf" target="_blank" rel="noopener">Mass General Brigham Health Plan</a>, says inpatient cost sharing applies for its commercial members.</td></tr>
        <tr><td>Medicaid</td><td>Varies by state. Ask the hospital whether your state&rsquo;s program covers the home days before you agree.</td></tr>
        <tr><td>No insurance</td><td>Hospital charges, minus any self-pay discount. Ask for the hospital&rsquo;s financial assistance form, as with any admission.</td></tr>
    </tbody>
</table>

<p>Private insurers can set conditions. <a href="https://uhcprovider.com/en/resource-library/acute-hospital-care-at-home.html" target="_blank" rel="noopener">UnitedHealthcare&rsquo;s provider page</a>, for example, says it covers this care only in its Medicare Advantage plans, and in Medicaid plans where state rules require it. It doesn&rsquo;t cover it from hospitals outside its network or for observation stays. It also says that if it denies a claim, network providers may not bill the member for hospital-at-home charges. If you have one of those plans and get such a bill from a network hospital, point the hospital to that page.</p>

<div class="key-takeaway">
    <h3>Have the hospital-at-home bill already?</h3>
    <p><a href="/scan">Upload the itemized version free</a>. The check compares charges with Medicare rates and flags repeats, such as two room charges for one night.</p>
</div>

<h2 id="inside-the-stay">Items that should already be part of the stay</h2>

<p>Medicare&rsquo;s advisers at MedPAC explain that hospitals in the program must <a href="https://medpac.gov/wp-content/uploads/2024/06/Jun24_Ch6_MedPAC_Report_To_Congress_SEC.pdf" target="_blank" rel="noopener">deliver the clinical and support services you need at home</a>, and that Medicare pays the hospital the same amount it would pay for a stay in the building. That single payment is meant to cover the hospital&rsquo;s services. So question these if they arrive as separate bills for dates inside your stay:</p>

<ul>
    <li>Oxygen, an IV pole, a hospital bed or other equipment billed by a supply company</li>
    <li>Lab draws or portable X-rays done at your house</li>
    <li>IV drugs and other medicines the hospital&rsquo;s team gave you</li>
    <li>Nurse or paramedic visits, which the program requires twice a day in person</li>
    <li>Home health agency visits on the same dates</li>
    <li>The tablet, monitor or wearable used to watch your vital signs</li>
</ul>

<p>Two things are different. <strong>Doctors</strong> can bill separately, just as they do in a hospital. And equipment or medicine you keep using <strong>after discharge</strong> is billed under its own rules, so check the date on each item.</p>

<div class="bill-example">
<h3>Example: a six-day stay, two nights in and four nights home</h3>
<p>Made-up charges for a patient with Original Medicare, admitted December 1, 2026, moved home December 3 and discharged December 7.</p>
<table>
    <thead><tr><th>Line</th><th>Dates</th><th>Amount</th><th>Question it?</th></tr></thead>
    <tbody>
        <tr><td>0120 Semi-private room</td><td>Dec 1&ndash;2 (2 nights)</td><td>$5,200</td><td>No</td></tr>
        <tr><td>0161 Hospital at home</td><td>Dec 3&ndash;6 (4 nights)</td><td>$8,400</td><td>No</td></tr>
        <tr><td>0120 Semi-private room</td><td>Dec 3 (1 night)</td><td>$2,600</td><td><strong>Yes.</strong> Already home that night</td></tr>
        <tr><td>Oxygen concentrator, separate supplier bill</td><td>Dec 3&ndash;7</td><td>$190</td><td><strong>Yes.</strong> Dates fall inside the stay</td></tr>
    </tbody>
</table>
<p>The patient&rsquo;s own Part A cost is still the Part A deductible ($1,736 in 2026, $1,776 in 2027), if it wasn&rsquo;t already met in this benefit period. The extra room night may not change what a Medicare patient owes, but it can raise the bill for someone uninsured or paying a percentage. The $190 supplier bill should go back to the hospital&rsquo;s billing office.</p>
</div>

<div class="key-takeaway">
    <h3>Check the nights you were in the building too</h3>
    <p>Our guide to <a href="/guides/hospital-room-and-board-charges/">room and board charges</a> shows how to count nights and read the 012X room codes.</p>
</div>

<h2 id="status">Make sure the record says &ldquo;inpatient&rdquo;</h2>

<p>The program is for inpatient-level care. If your paperwork says &ldquo;observation,&rdquo; &ldquo;outpatient&rdquo; or &ldquo;home health,&rdquo; your costs follow a different set of rules. Ask the hospital:</p>

<blockquote>
    <p>&ldquo;What date was my inpatient order written? What dates are listed under occurrence span code 82? Was my insurance told that part of the stay was at home, and can you send me the approval?&rdquo;</p>
</blockquote>

<p>If the status is wrong, read <a href="/guides/observation-status-billing/">observation status vs. inpatient</a>. If you were actually getting ordinary home visits, our <a href="/guides/home-health-billing/">home health billing guide</a> is the better match.</p>

<h2 id="before-you-agree">If the offer is on the table now</h2>

<p>Taking part is voluntary. Before you say yes, get answers to four questions:</p>

<ol>
    <li>Has my insurer approved the home portion, and is there an approval number?</li>
    <li>Will any outside company bill me for equipment, drugs, meals or transport?</li>
    <li>If I have to go back to the hospital, is it the same admission or a new one?</li>
    <li>Who do I call about the bill: the program or the hospital&rsquo;s billing office?</li>
</ol>

<p>Some programs answer part of this in public. UMass Memorial Health&rsquo;s <a href="https://www.ummhealth.org/services-treatments/care-at-home-programs/hospital-at-home/faqs" target="_blank" rel="noopener">patient FAQ</a> says the ride home is at no cost and that insurance should cover the care the same way it would a hospital stay.</p>

<div class="key-takeaway">
    <h3>Can&rsquo;t cover the deductible?</h3>
    <p>The hospital&rsquo;s aid policy isn&rsquo;t limited to people who slept in its beds. See <a href="/guides/hospital-financial-assistance-charity-care/">who qualifies for hospital charity care</a> and ask for the form before the first due date.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Is hospital at home cheaper for the patient?</h3>
        <p>Usually not through the bill itself. Original Medicare charges the same Part A deductible wherever the inpatient care happens. MedPAC found that the allowed charges hospitals recorded ran lower for home cases, but Medicare pays the hospital the same amount either way.</p>
    </div>
    <div class="faq-item">
        <h3>Can I say no to hospital at home?</h3>
        <p>Yes. MedPAC describes the Medicare program as voluntary, and UMass Memorial Health tells patients they can decline and stay in the hospital. Ask the care team what would change about your bill and your insurance approval either way.</p>
    </div>
    <div class="faq-item">
        <h3>Is hospital at home the same as home health care?</h3>
        <p>No. Home health is a set of shorter visits, usually after you leave the hospital, with its own billing rules. Hospital at home is an inpatient admission that takes place in your house, with round-the-clock access to the hospital's team.</p>
    </div>
    <div class="faq-item">
        <h3>Does it count as a hospital stay for nursing home coverage?</h3>
        <p>Ask before you leave the program. Medicare's skilled nursing coverage depends on having a qualifying inpatient stay, and hospital at home is billed as inpatient care. Have the case manager confirm your inpatient admission date and number of inpatient days in writing.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.law.cornell.edu/uscode/text/42/1395cc-7" target="_blank" rel="noopener">42 U.S.C. 1395cc-7 &mdash; Extension of Acute Hospital Care at Home initiative</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/acute-hospital-care-home-data-release-fact-sheet-0" target="_blank" rel="noopener">CMS &mdash; Acute Hospital Care at Home data release fact sheet (March 2026)</a></li>
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/transmittals/transmittals/r11191otn" target="_blank" rel="noopener">CMS &mdash; New Occurrence Span Code and Revenue Code for Acute Hospital Care at Home</a></li>
    <li><a href="https://www.medicare.gov/coverage/inpatient-hospital-care" target="_blank" rel="noopener">Medicare.gov &mdash; Inpatient hospital care</a></li>
    <li><a href="https://medpac.gov/wp-content/uploads/2024/06/Jun24_Ch6_MedPAC_Report_To_Congress_SEC.pdf" target="_blank" rel="noopener">MedPAC &mdash; Medicare&rsquo;s Acute Hospital Care at Home program (June 2024)</a></li>
    <li><a href="https://uhcprovider.com/en/resource-library/acute-hospital-care-at-home.html" target="_blank" rel="noopener">UnitedHealthcare &mdash; Acute Hospital Care at Home</a></li>
    <li><a href="https://www.ummhealth.org/services-treatments/care-at-home-programs/hospital-at-home/faqs" target="_blank" rel="noopener">UMass Memorial Health &mdash; Hospital at Home FAQ</a></li>
</ul>
""",
})
