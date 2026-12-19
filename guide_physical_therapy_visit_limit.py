"""Guide: Physical Therapy Visits Denied or Capped? What to Do."""

from guides import register

register("physical-therapy-visits-denied-limit", {
    "title": "Physical Therapy Visits Denied or Capped? What to Do",
    "meta_description": "PT denied for a visit limit or lack of progress? How plan caps, Medicare's KX threshold and the Jimmo settlement work, and how to appeal in time.",
    "published": "2026-12-18",
    "reviewed_on": "2026-12-18",
    "author": "BillKarma Team",
    "category": "Appeals & Disputes",
    "faqs": [
        {
            "q": "Does Medicare still have a cap on physical therapy?",
            "a": "No hard cap. The Bipartisan Budget Act of 2018 repealed the Medicare outpatient therapy caps. Instead, there is a yearly KX modifier threshold. For 2026 it is $2,480 for physical therapy and speech-language pathology combined. Above that amount, Medicare still pays if the therapist adds the KX modifier to confirm the care is medically necessary and documented.",
        },
        {
            "q": "Can Medicare deny therapy because I am not improving?",
            "a": "Not for that reason alone. Under the Jimmo v. Sebelius settlement, CMS confirmed that coverage does not depend on whether you can improve. Skilled therapy to maintain your condition or slow decline can be covered if you need a therapist's skills to do it safely and effectively.",
        },
        {
            "q": "What does PR-119 mean on my EOB?",
            "a": "PR-119 means the benefit maximum for the time period or occurrence has been reached, and the PR group code puts the amount on you. For therapy, it usually means the plan counted you as having used all covered visits for the year. Check the plan's visit count against your own records.",
        },
        {
            "q": "Can my plan count physical therapy and other therapy visits together?",
            "a": "It depends on the plan. Some plans set one visit limit shared by physical, occupational and speech therapy, so read the plan documents. For individual and small-group plans that cover essential health benefits, federal rules do not allow one combined limit for habilitative and rehabilitative services.",
        },
    ],
    "body": """
<p class="lead">Physical therapy denials usually come in two forms: you hit your plan&rsquo;s <strong>visit limit</strong>, or the plan says the therapy is <strong>no longer medically necessary</strong> because you have stopped improving or it counts as &ldquo;maintenance.&rdquo; Before you pay or stop treatment, check the visit count, read the exact reason, and ask your therapist to document why skilled care is still needed. Medicare has its own rules that are friendlier than many people expect.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#why">Why PT gets denied or capped</a></li>
        <li><a href="#medicare">Medicare: no hard cap, and no improvement requirement</a></li>
        <li><a href="#steps">What to do, step by step</a></li>
        <li><a href="#gather">What to gather</a></li>
        <li><a href="#deadlines">Deadlines and the rules behind them</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="why">1. Why PT gets denied or capped</h2>

<p><strong>Visit limits.</strong> Many private plans cover a set number of therapy visits per year. On an EOB this often shows as <a href="/denial-codes/pr-119/">PR-119</a> (benefit maximum for this time period or occurrence has been reached). Things to check:</p>

<ul>
    <li>Is the limit per calendar year or plan year?</li>
    <li>Is it shared with occupational therapy, speech therapy or chiropractic care?</li>
    <li>Did the plan count an evaluation, a duplicate claim or a canceled visit as a visit?</li>
    <li>Does the plan allow more visits with a medical necessity review? Some do. Your plan documents or member services can tell you.</li>
</ul>

<p><strong>&ldquo;Not medically necessary&rdquo; or &ldquo;maintenance care.&rdquo;</strong> This often shows as <a href="/denial-codes/co-50/">CO-50</a>. Private plans may say you have plateaued, that you could do the exercises at home, or that the plan excludes maintenance therapy. Plans write their own rules here, so the exact wording in your plan documents matters.</p>

<p><strong>Prior authorization.</strong> Some plans require approval after a certain number of visits. If the clinic did not get it, the claim may be denied with a CO code, which assigns the amount to the provider. See our guide to <a href="/guides/physical-therapy-billing/">physical therapy billing errors</a>.</p>

<p><strong>ACA plans.</strong> Individual and small-group plans must cover rehabilitative and habilitative services as essential health benefits. They can set visit limits, but limits on habilitative care (helping you keep, learn or improve skills) cannot be less favorable than limits on rehabilitative care, and the plan cannot use one combined limit for both (45 CFR 156.115(a)(6)). Ask which kind of therapy the plan counted your visits under.</p>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>A visit limit is a plan rule, so the question is whether the plan counted correctly and whether it allows extra visits on review. A medical necessity denial is a judgment call, so the question is whether the records show why you still need a skilled therapist.</p>
</div>

<h2 id="medicare">2. Medicare: no hard cap, and no improvement requirement</h2>

<p><strong>No hard cap.</strong> Section 50202 of the Bipartisan Budget Act of 2018 repealed the Medicare outpatient therapy caps. In their place is a yearly <strong>KX modifier threshold</strong>. For 2026, CMS set it at <strong>$2,480</strong> for physical therapy and speech-language pathology combined, and a separate <strong>$2,480</strong> for occupational therapy. Once your yearly therapy costs pass that amount, your therapist adds the KX modifier to claims to confirm the care is medically necessary and documented. Claims above the threshold without the KX modifier are denied. CMS updates the amount every year.</p>

<p>There is also a targeted medical review threshold of <strong>$3,000</strong> (through 2028, per CMS). Passing it does not mean coverage ends. It means some claims may get a closer look.</p>

<p><strong>No improvement requirement.</strong> In the <strong>Jimmo v. Sebelius</strong> settlement, approved in January 2013, CMS confirmed that Medicare coverage of skilled therapy &ldquo;does not turn on the presence or absence&rdquo; of your potential for improvement. Skilled therapy to maintain your condition, or to prevent or slow decline, can be covered when you need a therapist&rsquo;s skills to do it safely and effectively. The settlement applies to outpatient therapy, skilled nursing facility and home health settings. It does not cover care that a non-skilled person could safely provide.</p>

<p>If a Medicare denial says &ldquo;no progress&rdquo; or &ldquo;plateau,&rdquo; point to the Jimmo settlement in your appeal and ask your therapist to explain why skilled care is needed. If you have a Medicare Advantage plan, it may use prior authorization and has its own appeal process, described below.</p>

<h2 id="steps">3. What to do, step by step</h2>

<ol>
    <li><strong>Find the reason and code.</strong> Read the denial letter and EOB. Is it a visit limit (PR-119), medical necessity (CO-50), missing authorization, or something else?</li>
    <li><strong>Check the count.</strong> If it is a visit limit, ask the plan for a list of every visit it counted this year. Compare it with your appointment history. Report any visit counted twice or any visit you did not have.</li>
    <li><strong>Talk to your therapist.</strong> Ask them to update the plan of care with measurable goals, current function, and why a skilled therapist is still needed. For Medicare, ask whether your claims carry the KX modifier once you are past the threshold.</li>
    <li><strong>Ask for the criteria.</strong> For job-based plans, the denial must name the plan rule or guideline used, or say a free copy is available (29 CFR 2560.503-1(g)).</li>
    <li><strong>Ask about more visits.</strong> If the plan allows extra visits on review, have the therapist or doctor request them before you run out.</li>
    <li><strong>File an internal appeal</strong> with the therapist&rsquo;s notes and a letter from your doctor. Our <a href="/guides/letter-of-medical-necessity/">letter of medical necessity guide</a> shows what to include.</li>
    <li><strong>Request external review</strong> if the final internal appeal is denied and your plan is covered by the ACA appeal rules.</li>
</ol>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your therapy denial letter or EOB and BillKarma&rsquo;s free check reads the reason and the codes, and shows what the denial means, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="gather">4. What to gather</h2>

<ul>
    <li>The denial letter and every EOB for therapy this year</li>
    <li>Your plan&rsquo;s therapy benefit section (visit limits, what counts as a visit, exclusions)</li>
    <li>The plan&rsquo;s count of your visits, and your own appointment list</li>
    <li>The therapist&rsquo;s plan of care, progress notes and measured results (strength, range of motion, balance, walking tests)</li>
    <li>A letter from the therapist or doctor explaining why skilled care is still needed</li>
    <li>For Medicare: your Medicare Summary Notices, and a note to cite the Jimmo settlement if the denial says you are not improving</li>
    <li>Notes from every call: date, name and reference number</li>
</ul>

<h2 id="deadlines">5. Deadlines and the rules behind them</h2>

<ul>
    <li><strong>Job-based and most individual plans:</strong> at least <strong>180 days</strong> after you receive the denial to file an internal appeal (29 CFR 2560.503-1(h)(3)(i)). With one level of appeal, the plan has <strong>30 days</strong> for care not yet received, <strong>60 days</strong> for care already received, or <strong>72 hours</strong> if urgent (29 CFR 2560.503-1(i)(2)).</li>
    <li><strong>Ongoing therapy cut short:</strong> if a plan reduces or ends a course of treatment it already approved, it must tell you early enough for you to appeal before the cut (29 CFR 2560.503-1(f)(2)(ii)).</li>
    <li><strong>External review:</strong> generally within <strong>4 months</strong> of the final internal denial (45 CFR 147.136; HealthCare.gov). Standard decisions come within 45 days.</li>
    <li><strong>Original Medicare:</strong> file the first appeal by the date on your Medicare Summary Notice. Medicare generally decides within 60 days. You then have 180 days to ask for the next level (Medicare.gov).</li>
    <li><strong>Medicare Advantage:</strong> ask the plan to reconsider within <strong>65 days</strong> of the denial notice (42 CFR 422.582; Medicare.gov).</li>
    <li><strong>Medicaid:</strong> therapy coverage and appeal steps vary by state. Managed care enrollees generally have <strong>60 days</strong> from the notice to appeal to the plan (42 CFR 438.402(c)(2)(ii)).</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Act before your visits run out. A request for extra visits or an appeal filed while you are still in treatment is easier to manage than a stack of bills later. For costs if you end up paying yourself, see <a href="/guides/physical-therapy-cost-per-session/">physical therapy cost per session</a>.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Does Medicare still have a cap on physical therapy?</h3>
        <p>No hard cap. The Bipartisan Budget Act of 2018 repealed the Medicare outpatient therapy caps. Instead, there is a yearly KX modifier threshold. For 2026 it is $2,480 for physical therapy and speech-language pathology combined. Above that amount, Medicare still pays if the therapist adds the KX modifier to confirm the care is medically necessary and documented.</p>
    </div>
    <div class="faq-item">
        <h3>Can Medicare deny therapy because I am not improving?</h3>
        <p>Not for that reason alone. Under the Jimmo v. Sebelius settlement, CMS confirmed that coverage does not depend on whether you can improve. Skilled therapy to maintain your condition or slow decline can be covered if you need a therapist&rsquo;s skills to do it safely and effectively.</p>
    </div>
    <div class="faq-item">
        <h3>What does PR-119 mean on my EOB?</h3>
        <p>PR-119 means the benefit maximum for the time period or occurrence has been reached, and the PR group code puts the amount on you. For therapy, it usually means the plan counted you as having used all covered visits for the year. Check the plan&rsquo;s visit count against your own records.</p>
    </div>
    <div class="faq-item">
        <h3>Can my plan count physical therapy and other therapy visits together?</h3>
        <p>It depends on the plan. Some plans set one visit limit shared by physical, occupational and speech therapy, so read the plan documents. For individual and small-group plans that cover essential health benefits, federal rules do not allow one combined limit for habilitative and rehabilitative services.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/medicare/coding-billing/therapy-services" target="_blank" rel="noopener">CMS &mdash; Therapy Services (CY 2026 KX modifier threshold and BBA 2018 cap repeal)</a></li>
    <li><a href="https://www.cms.gov/medicare/settlements/jimmo" target="_blank" rel="noopener">CMS &mdash; Jimmo Settlement</a></li>
    <li><a href="https://x12.org/codes/claim-adjustment-reason-codes" target="_blank" rel="noopener">X12 &mdash; Claim Adjustment Reason Codes</a></li>
    <li><a href="https://ecfr.io/Title-45/Section-156.115" target="_blank" rel="noopener">45 CFR 156.115 &mdash; Provision of EHB (habilitative services)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener">29 CFR 2560.503-1 &mdash; Claims procedure (via Cornell LII)</a></li>
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/external-review/" target="_blank" rel="noopener">HealthCare.gov &mdash; External review</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Original Medicare</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Medicare health plans</a></li>
    <li><a href="https://ecfr.io/Title-42/Section-438.402" target="_blank" rel="noopener">42 CFR 438.402 &mdash; Medicaid managed care grievance and appeal system</a></li>
</ul>
""",
})
