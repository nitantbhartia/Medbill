"""Guide: Medicaid Income Limits 2026."""

from guides import register, _embed

register("medicaid-income-limits-2026", {
    "title": "2026 Medicaid Income Limits by State: Do You Qualify?",
    "meta_description": "Find out if you qualify for Medicaid in 2026. See income limits by household size, ACA expansion vs. non-expansion states, CHIP thresholds, and how to apply.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-26",
    "author": "BillKarma Team",
    "category": "Insurance & Coverage",
    "faqs": [
        {
            "q": "What is the Medicaid income limit for a single adult in 2026?",
            "a": "In states that expanded Medicaid under the ACA, the income limit for a single adult is 138% of the federal poverty level, which equals approximately $22,025/year in 2026. In non-expansion states, adults without dependent children often do not qualify for Medicaid regardless of income, unless they are pregnant, elderly, disabled, or care for young children.",
        },
        {
            "q": "Do I have to own very little property to qualify for Medicaid?",
            "a": "For most non-elderly adults in expansion states, Medicaid eligibility is based solely on income (using MAGI — Modified Adjusted Gross Income), not assets. However, for aged, blind, or disabled individuals, the traditional asset-based rules still apply, typically limiting countable assets to $2,000 for an individual (amounts vary by state).",
        },
        {
            "q": "Can I apply for Medicaid at any time of year?",
            "a": "Yes. Unlike marketplace plans, Medicaid has no open enrollment period. You can apply any time of year through HealthCare.gov, your state's Medicaid agency, or a local enrollment office. If you are approved, coverage may be retroactive up to 3 months before your application in many states. If you apply on or after January 1, 2027, the limit is 1 month for adults covered by the Medicaid expansion and 2 months for most others.",
        },
        {
            "q": "What is CHIP and how does it differ from Medicaid?",
            "a": "CHIP (Children's Health Insurance Program) covers children in families whose income is too high for Medicaid but too low to afford private insurance. In most states, CHIP covers children up to 200–300% FPL. CHIP may have small premiums or cost-sharing depending on income. In some states, CHIP also covers pregnant women.",
        },
        {
            "q": "What is Medicaid estate recovery?",
            "a": "Federal law requires states to recover long-term care costs from the estates of deceased Medicaid beneficiaries who were 55 or older when they received services. This means the state can file a claim against your estate (including your home) after your death to recoup what Medicaid paid for nursing home or home- and community-based care. Estate recovery does not apply while a surviving spouse, minor child, or disabled/blind child is living in the home.",
        },
    ],
    "body": f"""
<p class="lead">Medicaid is the largest source of health coverage in the United States, covering over 90 million people in 2025. Whether you qualify depends heavily on your state&mdash;because expansion status, income limits, and covered benefits vary dramatically. This guide covers every factor you need to know for 2026.</p>

<div class="answer-box" style="background:#e8f5e9;border-left:4px solid #2e7d32;padding:1.25rem 1.5rem;margin:1.5rem 0;border-radius:4px;">
    <strong>Direct answer:</strong> In the 40 states (plus D.C.) that expanded Medicaid under the ACA, adults qualify with income up to 138% FPL&mdash;about $22,025/year for a single person in 2026. In the 10 non-expansion states, income limits are far lower, and many adults without children don&rsquo;t qualify at all. Children qualify up to 200&ndash;300% FPL through Medicaid or CHIP in most states.
</div>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#fpl-2026">2026 Federal Poverty Level reference table</a></li>
        <li><a href="#expansion-states">ACA expansion states: 138% FPL rule</a></li>
        <li><a href="#non-expansion">Non-expansion states: lower limits and categorical rules</a></li>
        <li><a href="#magi-vs-asset">MAGI vs. asset-based Medicaid</a></li>
        <li><a href="#chip">Children and CHIP coverage</a></li>
        <li><a href="#how-to-apply">How to apply and retroactive coverage</a></li>
        <li><a href="#what-covered">What Medicaid covers</a></li>
        <li><a href="#billing-issues">Estate recovery and common billing issues</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="fpl-2026">1. 2026 Federal Poverty Level reference table</h2>

<p>Medicaid eligibility is expressed as a percentage of the Federal Poverty Level (FPL). The 2026 FPL figures below apply to all states except Alaska and Hawaii, which have higher thresholds:</p>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>138% FPL (ACA Expansion)</th><th>200% FPL (CHIP typical)</th></tr>
    </thead>
    <tbody>
        <tr><td>1</td><td>$15,960</td><td>$22,025</td><td>$31,920</td></tr>
        <tr><td>2</td><td>$21,640</td><td>$29,863</td><td>$43,280</td></tr>
        <tr><td>3</td><td>$27,320</td><td>$37,702</td><td>$54,640</td></tr>
        <tr><td>4</td><td>$33,000</td><td>$45,540</td><td>$66,000</td></tr>
        <tr><td>5</td><td>$38,680</td><td>$53,378</td><td>$77,360</td></tr>
        <tr><td>6</td><td>$44,360</td><td>$61,217</td><td>$88,720</td></tr>
        <tr><td>Each additional</td><td>+$5,680</td><td>+$7,838</td><td>+$11,360</td></tr>
    </tbody>
</table>

<p>Note: The 138% FPL figure includes a 5 percentage point income disregard that CMS builds into the ACA expansion calculation&mdash;so the formal rule is 133% FPL, but the effective limit is 138% FPL.</p>

<h2 id="expansion-states">2. ACA expansion states: the 138% FPL rule</h2>

<p>As of 2026, <strong>40 states plus the District of Columbia</strong> have adopted the ACA Medicaid expansion. In these states, any adult under 65 with income at or below 138% FPL qualifies for Medicaid&mdash;regardless of whether they have children, a disability, or another categorical requirement.</p>

<p><strong>Key features in expansion states:</strong></p>

<ul>
    <li>Eligibility is determined by MAGI income only&mdash;no asset test for most adults under 65</li>
    <li>Self-employed individuals count net self-employment income (after business expenses)</li>
    <li>Coverage is comprehensive: doctor visits, hospital care, mental health, substance use treatment, and preventive care</li>
    <li>The federal government pays 90% of the cost of newly eligible expansion enrollees (states pay 10%)</li>
    <li>Adults who earn slightly above 138% FPL (up to 400% FPL) qualify for ACA marketplace subsidies instead</li>
</ul>

<p><strong>Expansion states (as of 2026):</strong> Alaska, Arizona, Arkansas, California, Colorado, Connecticut, Delaware, D.C., Hawaii, Idaho, Illinois, Indiana, Iowa, Kentucky, Louisiana, Maine, Maryland, Massachusetts, Michigan, Minnesota, Missouri, Montana, Nebraska, Nevada, New Hampshire, New Jersey, New Mexico, New York, North Carolina, North Dakota, Ohio, Oklahoma, Oregon, Pennsylvania, Rhode Island, South Dakota, Utah, Vermont, Virginia, Washington, West Virginia.</p>

<h2 id="non-expansion">3. Non-expansion states: lower limits and categorical rules</h2>

<p>The 10 states that have not adopted expansion (<a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">Alabama, Florida, Georgia, Kansas, Mississippi, South Carolina, Tennessee, Texas, Wisconsin, and Wyoming</a>) impose much tighter limits&mdash;and require applicants to fall into a specific category:</p>

<ul>
    <li><strong>Pregnant women</strong> &mdash; typically covered up to 133&ndash;200% FPL</li>
    <li><strong>Children</strong> &mdash; covered through Medicaid or CHIP up to 200&ndash;300% FPL</li>
    <li><strong>Parents and caretaker relatives</strong> &mdash; income limits often 50&ndash;100% FPL</li>
    <li><strong>Aged, blind, or disabled individuals</strong> &mdash; income limits tied to SSI levels (~75% FPL)</li>
    <li><strong>Non-disabled, childless adults</strong> &mdash; generally ineligible regardless of income in non-expansion states</li>
</ul>

<p>The result is the <strong>&ldquo;coverage gap&rdquo;</strong>: adults in non-expansion states who earn too much for traditional Medicaid but too little to qualify for marketplace subsidies (which start at 100% FPL) fall into a gap with no affordable coverage options.</p>

<h2 id="magi-vs-asset">4. MAGI vs. asset-based Medicaid</h2>

<p>Two different methodologies determine Medicaid eligibility depending on who is applying:</p>

<p><strong>MAGI-based Medicaid</strong> (most adults under 65, children, pregnant women): Eligibility is based on Modified Adjusted Gross Income&mdash;essentially your federal taxable income with a few additions. No asset test applies. Income from Social Security, veterans&rsquo; benefits, and child support received are excluded.</p>

<p><strong>Asset-based (traditional) Medicaid</strong> (aged 65+, blind, or disabled): Eligibility considers both income and countable assets. Typical limits:</p>

<ul>
    <li>Countable assets: $2,000 for an individual (varies by state; some states have eliminated asset tests)</li>
    <li>Exempt assets: your primary home (if you plan to return), one vehicle, personal belongings, burial funds up to a set amount</li>
    <li>Income limit: typically at or near the SSI level ($994/month for an individual in 2026, $1,029 in 2027), but states can set their own limits</li>
    <li>Spousal protections: a community spouse (the one not in a nursing home) can retain a &ldquo;community spouse resource allowance&rdquo; of up to $162,660 in 2026 ($168,720 in 2027) in countable assets</li>
</ul>

<h2 id="chip">5. Children and CHIP coverage</h2>

<p>Children who don&rsquo;t qualify for Medicaid may qualify for CHIP (Children&rsquo;s Health Insurance Program), which covers uninsured children in families with income too high for Medicaid but unable to afford private insurance:</p>

<ul>
    <li>Most states cover children up to <strong>200&ndash;300% FPL</strong> through Medicaid or CHIP</li>
    <li>Limits vary. <a href="https://www.kff.org/affordable-care-act/state-indicator/medicaid-and-chip-income-eligibility-limits-for-children-as-a-percent-of-the-federal-poverty-level/" target="_blank" rel="noopener">California covers children up to 266% FPL</a> in most of the state. New York&rsquo;s Child Health Plus has subsidized premiums up to about 400% FPL, and families above that <a href="https://www.health.ny.gov/health_care/child_health_plus/eligibility_and_cost.htm" target="_blank" rel="noopener">can buy in at full price</a></li>
    <li>CHIP may have small monthly premiums (typically $50/family or less) and modest copays for higher-income families</li>
    <li>Coverage includes comprehensive pediatric benefits: checkups, immunizations, dental, vision, and mental health</li>
    <li>In some states, CHIP also covers pregnant women and provides presumptive eligibility (temporary coverage while the full application is processed)</li>
</ul>

<h2 id="how-to-apply">6. How to apply and retroactive coverage</h2>

<p>Unlike ACA marketplace plans, Medicaid has <strong>no open enrollment period</strong>. You can apply any time of year through these channels:</p>

<ol>
    <li><strong>HealthCare.gov</strong> &mdash; if you apply for marketplace coverage and your income qualifies for Medicaid, you&rsquo;ll be screened and transferred automatically</li>
    <li><strong>State Medicaid agency website</strong> &mdash; most states have online applications (search &ldquo;[your state] Medicaid apply&rdquo;)</li>
    <li><strong>Local Department of Social Services or Human Services office</strong> &mdash; in-person or by phone</li>
    <li><strong>Hospital financial counselors</strong> &mdash; if you&rsquo;re already receiving care, the hospital can often help you apply on the spot</li>
</ol>

<p><strong>Retroactive coverage:</strong> Many states allow Medicaid to cover bills from up to 3 months before your application date, as long as you would have been eligible during that period. If you apply on or after January 1, 2027, <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">federal law</a> cuts this to 1 month for adults covered by the Medicaid expansion and 2 months for most others. If you received medical care while uninsured and later enroll in Medicaid, ask your caseworker explicitly about retroactive coverage&mdash;it can eliminate thousands of dollars in bills.</p>

<div class="key-takeaway">
    <strong>Already have a bill?</strong> If you received care before applying for Medicaid and coverage is approved retroactively, the provider must accept Medicaid payment as payment in full. Any bills you already paid during that period may need to be refunded. <a href="/scan">Upload your bill to BillKarma</a> to check what you should actually owe.
</div>

<h2 id="what-covered">7. What Medicaid covers</h2>

<p>Medicaid must cover a set of mandatory benefits in every state, and states can add optional benefits:</p>

<ul>
    <li><strong>Mandatory:</strong> Inpatient and outpatient hospital services, physician services, laboratory and X-ray, FQHC and rural health clinic services, nursing facility care, home health services, EPSDT (Early Periodic Screening for children), family planning, and emergency transportation</li>
    <li><strong>Common optional benefits most states cover:</strong> Prescription drugs, dental, vision, physical therapy, occupational therapy, hospice, personal care services, and mental health/substance use treatment</li>
    <li><strong>Long-term services and supports (LTSS):</strong> Medicaid is the primary payer for nursing home care and home- and community-based services for elderly and disabled individuals&mdash;a benefit Medicare does not provide</li>
</ul>

<h2 id="billing-issues">8. Estate recovery and common billing issues</h2>

<p><strong>Medicaid estate recovery</strong> is one of the least-understood aspects of the program. Federal law requires states to seek repayment from the estates of deceased beneficiaries who were 55 or older when they received long-term care services. Key facts:</p>

<ul>
    <li>Recovery is limited to long-term care costs (nursing home, home- and community-based waivers) in most states; some states also pursue recovery for other services</li>
    <li>Recovery cannot occur while a surviving spouse is living, or while a blind or disabled child of any age lives in the home, or while a minor child lives in the home</li>
    <li>Some states allow hardship waivers if recovery would cause an undue hardship for heirs</li>
    <li>Planning strategies exist (e.g., Medicaid-compliant annuities, life estates), but require an elder law attorney</li>
</ul>

<p><strong>Common Medicaid billing problems to watch for:</strong></p>

<ul>
    <li>Providers billing you directly for covered Medicaid services (generally illegal&mdash;providers who accept Medicaid cannot bill you beyond the required copay)</li>
    <li>Being told a provider &ldquo;doesn&rsquo;t accept Medicaid&rdquo; for an emergency service&mdash;emergency care must be provided regardless</li>
    <li>Retroactive eligibility not applied to bills you already received</li>
</ul>

<div class="cta-box" style="background:#f3f4f6;border:2px solid #4f46e5;padding:1.5rem;margin:2rem 0;border-radius:6px;text-align:center;">
    <strong style="font-size:1.1rem;">Received a bill you think Medicaid should cover?</strong>
    <p style="margin:.75rem 0;">BillKarma can help you identify billing errors, check whether retroactive Medicaid coverage applies, and dispute charges you shouldn&rsquo;t owe.</p>
    <a href="/fight-debt" style="background:#4f46e5;color:#fff;padding:.75rem 1.5rem;border-radius:4px;text-decoration:none;font-weight:600;">Review My Bill &rarr;</a>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>What is the Medicaid income limit for a single adult in 2026?</h3>
        <p>In expansion states: $22,025/year (138% FPL). In non-expansion states: limits vary by category and can be as low as 50% FPL for parents, with most childless adults ineligible regardless of income.</p>
    </div>

    <div class="faq-item">
        <h3>Do I have to own very little property to qualify for Medicaid?</h3>
        <p>For most adults under 65 in expansion states, eligibility is income-based only&mdash;no asset test. For aged, blind, or disabled applicants using traditional Medicaid, asset limits typically apply ($2,000 individual, varies by state).</p>
    </div>

    <div class="faq-item">
        <h3>Can I apply for Medicaid at any time of year?</h3>
        <p>Yes. Medicaid has no open enrollment period. Apply through HealthCare.gov, your state agency, or a local office any time. Coverage may apply retroactively up to 3 months before your application. If you apply on or after January 1, 2027, the limit is 1 month for adults covered by the Medicaid expansion and 2 months for most others.</p>
    </div>

    <div class="faq-item">
        <h3>What is CHIP and how does it differ from Medicaid?</h3>
        <p>CHIP covers children in families above Medicaid limits but below private insurance affordability, typically up to 200&ndash;300% FPL. It may have small premiums and copays. Benefits are comprehensive and include dental and vision.</p>
    </div>

    <div class="faq-item">
        <h3>What is Medicaid estate recovery?</h3>
        <p>States are required to recover long-term care costs from the estates of beneficiaries who were 55+ when they received those services. Recovery is paused while a surviving spouse or certain dependents live in the home. Estate planning with an elder law attorney can help minimize exposure.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS &mdash; Poverty Guidelines</a></li>
    <li><a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">KFF &mdash; Status of state Medicaid expansion decisions</a></li>
    <li><a href="https://www.kff.org/affordable-care-act/state-indicator/medicaid-and-chip-income-eligibility-limits-for-children-as-a-percent-of-the-federal-poverty-level/" target="_blank" rel="noopener">KFF &mdash; Medicaid and CHIP income limits for children</a></li>
    <li><a href="https://www.health.ny.gov/health_care/child_health_plus/eligibility_and_cost.htm" target="_blank" rel="noopener">New York State Department of Health &mdash; Child Health Plus eligibility and cost</a></li>
</ul>
""",
})
