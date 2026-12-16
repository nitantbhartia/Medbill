"""Guide: Medicare Advantage Billing — What's Different and What to Watch For."""

from guides import register, _embed

register("medicare-advantage-billing", {
    "title": "Medicare Advantage Billing: What's Different",
    "meta_description": "Learn how Medicare Advantage billing differs from Original Medicare, common billing traps, and how to appeal denials when claims are not paid correctly.",
    "published": "2026-02-19",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Insurance Basics",
    "faqs": [
        {
            "q": "What is Medicare Advantage?",
            "a": "Medicare Advantage (MA), also called Medicare Part C, is a type of Medicare coverage provided by private insurance companies approved by CMS. Instead of receiving your Medicare benefits directly from the federal government (Original Medicare), you enroll in a private plan that must cover at least the same services as Original Medicare Parts A and B. Most MA plans also include Part D prescription drug coverage. As of 2024, about 54% of Medicare beneficiaries were enrolled in an MA plan.",
        },
        {
            "q": "How does Medicare Advantage billing differ from Original Medicare?",
            "a": "Original Medicare (Parts A and B) has standardized cost-sharing: a Part A deductible ($1,736 in 2026, $1,776 in 2027), 20% coinsurance under Part B, and no out-of-pocket maximum. Medicare Advantage plans set their own cost-sharing structures (copays, deductibles, coinsurance) within CMS limits, must have an out-of-pocket maximum ($9,250 for in-network services in 2026), and typically require you to use a network of providers. MA plans also frequently require prior authorization for services that Original Medicare does not.",
        },
        {
            "q": "Can Medicare Advantage plans deny care that Original Medicare would cover?",
            "a": "This has been a major concern. Of the prior authorization requests that Medicare Advantage plans denied, 13% met Medicare coverage rules, according to a 2022 HHS Inspector General report. An MA plan must cover any service that is medically necessary and covered by Original Medicare. If your plan denies a service citing medical necessity, you have the right to appeal.",
        },
        {
            "q": "What is the Medicare Advantage out-of-pocket maximum?",
            "a": "CMS sets an annual maximum out-of-pocket (MOOP) limit for Medicare Advantage plans. In 2026, the in-network MOOP limit is $9,250. Combined in-network and out-of-network MOOP can be higher. Once you reach the MOOP, your plan covers 100% of covered in-network services for the rest of the year. Original Medicare has no out-of-pocket maximum, which is why many beneficiaries choose MA plans despite the network restrictions.",
        },
        {
            "q": "Can I see any doctor with Medicare Advantage?",
            "a": "It depends on your plan type. HMO plans require you to use a specific network of providers and generally require a referral to see a specialist. PPO plans have a network but allow out-of-network care at higher cost-sharing. PFFS (Private Fee-for-Service) plans may allow any provider that agrees to the plan's terms. SNP (Special Needs Plans) serve people with specific chronic conditions, dual-eligible status, or institutional needs. Always verify that your providers are in-network before scheduling care.",
        },
        {
            "q": "What should I do if my Medicare Advantage plan denies a claim or prior authorization?",
            "a": "You have the right to appeal any denial. For prior authorization denials, request a written denial notice and file an internal appeal within 60 days. If the internal appeal fails, you can request an independent review by a Qualified Independent Contractor (QIC). For urgent situations, you can request an expedited appeal with a 72-hour decision timeline. CMS requires MA plans to follow the same coverage rules as Original Medicare — if a service is covered by Original Medicare and medically necessary, it should be covered by your MA plan.",
        },
    ],
    "body": f"""
<p class="lead">As of 2024, <strong>54% of Medicare beneficiaries</strong> &mdash; more than 33 million Americans &mdash; were enrolled in Medicare Advantage (MA) plans. That means more than half of Medicare patients are navigating a billing system that is fundamentally different from Original Medicare, with private insurers setting network rules, prior authorization requirements, and cost-sharing structures. Of the prior authorization requests that Medicare Advantage plans denied, 13% met Medicare coverage rules, according to a <a href="https://oig.hhs.gov/reports/all/2022/some-medicare-advantage-organization-denials-of-prior-authorization-requests-raise-concerns-about-beneficiary-access-to-medically-necessary-care/" target="_blank" rel="noopener">2022 HHS Inspector General report</a>. However, MA plans are legally required to cover everything Original Medicare covers. A 2023 CMS rule explicitly requires MA plans to use Medicare coverage criteria &mdash; not more restrictive internal criteria &mdash; for prior authorization decisions. If your MA plan denies a covered service, you have the right to appeal.</p>
    </div>

    <div class="faq-item">
        <h3>What is the Medicare Advantage out-of-pocket maximum?</h3>
        <p>In 2026, the CMS-set maximum is $9,250 for in-network services. Once you hit this limit, your plan covers 100% of covered in-network services for the rest of the year. Original Medicare has no out-of-pocket cap, making MA plans financially protective for beneficiaries with serious health conditions &mdash; as long as care stays in-network.</p>
    </div>

    <div class="faq-item">
        <h3>Can I see any doctor with Medicare Advantage?</h3>
        <p>It depends on your plan type. HMO plans restrict you to the plan network (emergencies excepted) and usually require referrals. PPO plans allow out-of-network care at higher cost-sharing. Always verify your specific providers are in-network before scheduling, as provider directories can be outdated. Call both the plan and the provider&rsquo;s office to confirm network status.</p>
    </div>

    <div class="faq-item">
        <h3>What should I do if my Medicare Advantage plan denies a claim or prior authorization?</h3>
        <p>Request the written denial, then file an internal appeal (Level 1) within 60 days. For urgent situations, request an expedited appeal &mdash; the plan must respond within 72 hours. If denied at Level 1, escalate to the QIC (Level 2). Your strongest appeals cite Original Medicare coverage rules and include physician documentation of medical necessity. See our <a href="/guides/how-to-appeal-an-insurance-denial/">appeal guide</a> for a full walkthrough.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://oig.hhs.gov/oei/reports/OEI-09-18-00260.asp" target="_blank" rel="noopener">HHS OIG: Medicare Advantage Prior Authorization Denials (2022)</a></li>
    <li><a href="https://www.kff.org/medicare/issue-brief/medicare-advantage-in-2024-enrollment-update-and-key-trends/" target="_blank" rel="noopener">KFF: Medicare Advantage Enrollment Update and Key Trends (2024)</a></li>
    <li><a href="https://www.cms.gov/medicare/health-drug-plans/managed-care-marketing/regulations-guidance" target="_blank" rel="noopener">CMS: Medicare Advantage Regulations and Guidance</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/contract-year-2024-medicare-advantage-and-part-d-final-rule-cms-4201-f" target="_blank" rel="noopener">CMS: CY2024 Medicare Advantage and Part D Final Rule — Prior Authorization Requirements</a></li>
    <li><a href="https://www.medpac.gov/publication/march-2024-report-to-the-congress-medicare-payment-policy/" target="_blank" rel="noopener">MedPAC: March 2024 Report to Congress — Medicare Advantage Payment Policy</a></li>
    <li><a href="https://www.kff.org/medicare/issue-brief/prior-authorization-in-medicare-advantage/" target="_blank" rel="noopener">KFF: Prior Authorization in Medicare Advantage — How It Affects Patients (2023)</a></li>
</ul>
""",
})
