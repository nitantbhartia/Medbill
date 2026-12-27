"""Guide: Dialysis Billing Costs and Medicare Coverage."""

from guides import register, _embed

register("dialysis-billing", {
    "title": "Dialysis Billing: Costs",
    "meta_description": 'How dialysis is billed under Medicare: when ESRD coverage starts, what is in the bundled payment, what you pay, and how to check your bills.',
    "published": "2026-02-26",
    "reviewed_on": "2026-12-26",
    "author": "BillKarma Team",
    "category": "Procedure Costs",
    "faqs": [
        {
            "q": 'How much do I pay for dialysis with Original Medicare?',
            "a": 'For dialysis at a facility, you generally pay 20% of the Medicare-approved amount after the Part B deductible. Other coverage, such as a Medigap policy, Medicaid or an employer plan, may pay some of that.',
        },
        {
            "q": 'When does Medicare coverage for dialysis start?',
            "a": 'Usually on the first day of the fourth month of dialysis treatments. It can start as early as the first month if you join a home dialysis training program at a Medicare-certified facility during the first three months and meet the other conditions.',
        },
        {
            "q": 'What is included in the Medicare dialysis payment?',
            "a": 'The bundled payment to the facility includes the treatment, drugs used to treat kidney failure, lab tests for it, supplies, equipment and home dialysis training. Some new drugs and equipment can be paid on top of the base amount.',
        },
        {
            "q": 'What if I have insurance through work?',
            "a": 'An employer or union group health plan pays first and Medicare pays second for 30 months. After that, Medicare pays first.',
        },
    ],
    "body": f"""
<p class="lead">Dialysis repeats week after week, so one billing mistake can repeat too. Here is how Medicare pays for it, what you may owe, and what to check.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#medicare-coverage">Medicare coverage</a></li>
        <li><a href="#waiting-period">When coverage starts</a></li>
        <li><a href="#billing-errors">What to check on a bill</a></li>
        <li><a href="#reducing-costs">Help with costs</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
    </ol>
</nav>

<h2 id="medicare-coverage">1. Medicare coverage</h2>

<p>Medicare covers dialysis for people with end-stage renal disease (ESRD). Part B covers <a href="https://www.medicare.gov/coverage/dialysis-services-supplies" target="_blank" rel="noopener">outpatient and home dialysis, home training, equipment, supplies, lab tests and dialysis drugs</a>. After the Part B deductible, you generally pay 20% of the Medicare-approved amount.</p>

<p>Medicare pays the facility a <a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/end-stage-renal-disease-esrd" target="_blank" rel="noopener">bundled amount for each treatment</a>. The bundle includes drugs used to treat ESRD, including oral drugs, as well as related lab tests and supplies. The <a href="https://www.cms.gov/newsroom/fact-sheets/calendar-year-cy-2026-end-stage-renal-disease-esrd-prospective-payment-system-final-rule" target="_blank" rel="noopener">2026 base rate is $281.71</a> per treatment. The actual payment is adjusted, so your amount will differ.</p>

<h2 id="waiting-period">2. When coverage starts</h2>

<p>Coverage usually starts on the <a href="https://www.medicare.gov/basics/end-stage-renal-disease" target="_blank" rel="noopener">first day of the fourth month of dialysis</a>. For example, if dialysis starts on July 1, coverage begins on October 1.</p>

<p><strong>Home dialysis training</strong> can move the start date to as early as the first month of dialysis. You must take part in training at a Medicare-certified facility during the first three months and meet the other conditions.</p>

<p><strong>Employer or union coverage:</strong> that plan pays first for <a href="https://www.medicare.gov/basics/end-stage-renal-disease" target="_blank" rel="noopener">30 months</a>, then Medicare pays first.</p>

<p><strong>No other coverage:</strong> ask the facility&rsquo;s social worker about Medicaid and financial assistance right away.</p>

<h2 id="billing-errors">3. What to check on a bill</h2>

<ul>
    <li><strong>Treatment count:</strong> compare the number of treatments billed with your own log.</li>
    <li><strong>Items billed separately:</strong> ask about separate lines for drugs or lab tests that should be in the Medicare bundle. Some items are allowed to be paid separately, so ask before you assume it is an error.</li>
    <li><strong>Payer order:</strong> check that the right plan was billed first.</li>
</ul>

{_embed(mode="cost", cpt="90999", title="Look up dialysis treatment costs", subtitle="Check Medicare rates for dialysis CPT codes on your bill.")}

<h2 id="reducing-costs">4. Help with costs</h2>

<p><strong>Medigap.</strong> A Medigap policy can help with the 20% share. Federal law generally does not require insurers to sell one to people <a href="https://www.medicare.gov/health-drug-plans/medigap/ready-to-buy" target="_blank" rel="noopener">under 65</a>, but some states do. Ask your State Insurance Department.</p>

<p><strong>Extra Help with drug costs.</strong> The 2026 limits for one person are <a href="https://www.medicare.gov/basics/costs/help/drug-costs" target="_blank" rel="noopener">$23,940 in income and $18,090 in resources</a>.</p>

<p><strong>American Kidney Fund.</strong> It offers <a href="https://www.kidneyfund.org/get-assistance" target="_blank" rel="noopener">grants for insurance premiums and for some costs insurance does not cover</a>. Eligibility rules apply.</p>

<p>You can also <a href="/scan">upload your bill to BillKarma</a> to check the charges, and see our <a href="/guides/how-to-appeal-a-medical-bill-denial/">appeal guide</a> if a claim is denied.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How much do I pay for dialysis with Original Medicare?</h3>
        <p>For dialysis at a facility, you generally pay 20% of the Medicare-approved amount after the Part B deductible. Other coverage, such as a Medigap policy, Medicaid or an employer plan, may pay some of that.</p>
    </div>
    <div class="faq-item">
        <h3>When does Medicare coverage for dialysis start?</h3>
        <p>Usually on the first day of the fourth month of dialysis treatments. It can start as early as the first month if you join a home dialysis training program at a Medicare-certified facility during the first three months and meet the other conditions.</p>
    </div>
    <div class="faq-item">
        <h3>What is included in the Medicare dialysis payment?</h3>
        <p>The bundled payment to the facility includes the treatment, drugs used to treat kidney failure, lab tests for it, supplies, equipment and home dialysis training. Some new drugs and equipment can be paid on top of the base amount.</p>
    </div>
    <div class="faq-item">
        <h3>What if I have insurance through work?</h3>
        <p>An employer or union group health plan pays first and Medicare pays second for 30 months. After that, Medicare pays first.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.medicare.gov/basics/end-stage-renal-disease" target="_blank" rel="noopener">Medicare.gov: End-stage renal disease</a></li>
    <li><a href="https://www.medicare.gov/coverage/dialysis-services-supplies" target="_blank" rel="noopener">Medicare.gov: Dialysis services and supplies</a></li>
    <li><a href="https://www.cms.gov/medicare/payment/prospective-payment-systems/end-stage-renal-disease-esrd" target="_blank" rel="noopener">CMS: ESRD prospective payment system</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/calendar-year-cy-2026-end-stage-renal-disease-esrd-prospective-payment-system-final-rule" target="_blank" rel="noopener">CMS: CY 2026 ESRD final rule</a></li>
    <li><a href="https://www.medicare.gov/health-drug-plans/medigap/ready-to-buy" target="_blank" rel="noopener">Medicare.gov: Buying a Medigap policy</a></li>
    <li><a href="https://www.medicare.gov/basics/costs/help/drug-costs" target="_blank" rel="noopener">Medicare.gov: Help with drug costs</a></li>
    <li><a href="https://www.kidneyfund.org/get-assistance" target="_blank" rel="noopener">American Kidney Fund: Get assistance</a></li>
</ul>
""",
})
