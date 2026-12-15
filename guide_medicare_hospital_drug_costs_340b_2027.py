"""Guide: Medicare Hospital Drug Costs in 2027: The 340B Change."""

from guides import register

register("medicare-hospital-drug-costs-340b-2027", {
    "title": "Medicare Hospital Drug Costs in 2027: The 340B Change",
    "meta_description": "Medicare cuts what it pays 340B hospitals for infused drugs in 2027, so your 20% share drops. Who saves, who doesn't, and how to check your claim.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Is the $900 savings guaranteed?",
            "a": "No. It is a CMS estimate of the average saving in 2027 for a patient who receives a qualifying drug in a hospital outpatient department. Yours depends on the drug, the dose, how often you get it, and whether you have other coverage.",
        },
        {
            "q": "Does this lower what uninsured patients pay for hospital drugs?",
            "a": "No. It changes what Medicare pays. Uninsured patients can ask about the hospital’s financial assistance policy and a discounted cash price.",
        },
        {
            "q": "What if I get the same drug at a doctor’s office?",
            "a": "This rule covers hospital outpatient departments. In a doctor’s office you usually pay up to 20% of the Medicare-approved amount for a Part B drug, so compare the two totals, including the charge for giving the drug.",
        },
        {
            "q": "Is there a limit on my copay for one hospital drug?",
            "a": "Yes, in Original Medicare. CMS says coinsurance for a separately paid outpatient hospital drug cannot be more than that year’s inpatient hospital deductible, which is $1,776 in 2027.",
        },
    ],
    "body": """
<p class="lead">If you have Original Medicare and get an infused or injected drug at a hospital that buys it through the 340B discount program, your 20% share of that drug should fall by roughly a third on January 1, 2027. CMS says patients who get a qualifying drug will save about $900 on average over the year. The catch: your share of other outpatient services goes up a little, and not every hospital or drug is included.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#one-drug">What the change looks like on one drug</a></li>
        <li><a href="#do-you-qualify">Will your drug be cheaper? Four checks</a></li>
        <li><a href="#other-services">Why the rest of your bill may rise</a></li>
        <li><a href="#reading-the-claim">How to spot a 340B drug on a claim</a></li>
        <li><a href="#could-it-be-undone">Could a court undo it?</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="one-drug">What the change looks like on one drug</h2>

<p>340B is a federal program that lets certain hospitals, often ones serving many low-income patients, buy outpatient drugs at a steep discount. In 2026 Medicare pays them the same rate as other hospitals: the drug’s average sales price plus 6%. You pay 20% of that, no matter how little the hospital paid.</p>

<p>In 2027 Medicare will pay these hospitals the <a href="https://www.cms.gov/newsroom/fact-sheets/calendar-year-2027-hospital-outpatient-prospective-payment-system-opps-ambulatory-surgical-center-0" target="_blank" rel="noopener">average sales price minus 28%</a>. CMS used Lupron Depot, a hormone injection, to show why. Its figures let us do the math:</p>

<table>
    <thead><tr><th>Lupron Depot, one package (prices from CMS’s 2026 survey)</th><th>Old formula</th><th>2027 formula</th></tr></thead>
    <tbody>
        <tr><td>Average sales price</td><td>$4,690.08</td><td>$4,690.08</td></tr>
        <tr data-example="1"><td>Medicare’s payment rate</td><td>$4,971.49 (plus 6%)</td><td>$3,376.86 (minus 28%)</td></tr>
        <tr data-example="1"><td><strong>Your 20% after the Part B deductible</strong></td><td><strong>$994.30</strong></td><td><strong>$675.37</strong></td></tr>
    </tbody>
</table>

<p>That is about $319 less for one dose. It is an estimate, because the average sales price is updated through the year. In CMS’s survey, hospitals in the program reported paying an average of <a href="https://www.federalregister.gov/documents/full_text/text/2026/11/06/2026-22739.txt" target="_blank" rel="noopener">$667.94</a> for that same package, so the old copay alone was more than the hospital’s cost.</p>

<h2 id="do-you-qualify">Will your drug be cheaper? Four checks</h2>

<ol>
    <li><strong>Is your coverage Original Medicare?</strong> The rule sets Original Medicare’s rates. Medicare Advantage plans set their own cost sharing, so ask your plan. If a Medigap policy pays your 20%, the plan sees the savings first.</li>
    <li><strong>Is it a Part B drug given at the hospital’s outpatient department?</strong> That means drugs you usually don’t give yourself, such as chemotherapy, biologics and many injections. Pharmacy prescriptions under Part D are separate.</li>
    <li><strong>Does the hospital take part in 340B?</strong> You can look it up in the government’s public <a href="https://340bopais.hrsa.gov/" target="_blank" rel="noopener">340B database</a> under "Search Covered Entities," or ask the billing office.</li>
    <li><strong>Is the hospital or drug exempt?</strong> See below.</li>
</ol>

<table>
    <thead><tr><th>Not getting the lower rate</th><th>Why</th></tr></thead>
    <tbody>
        <tr><td>Hospitals outside the 340B program</td><td>Still paid average sales price plus 6%</td></tr>
        <tr><td>Rural sole community hospitals, children’s hospitals and certain cancer hospitals</td><td>Exempted by the rule</td></tr>
        <tr><td>Critical access hospitals and rural emergency hospitals</td><td>Paid under a different system</td></tr>
        <tr><td>Vaccines, some newer drugs in a "pass-through" period, and certain non-opioid pain drugs</td><td>Left out of the rule</td></tr>
    </tbody>
</table>

<p>The cancer hospital exemption is easy to miss. It applies to a short list of cancer centers with their own payment status, not to every hospital with a cancer program. Ask yours: "Are you exempt from the 2027 340B payment rate?"</p>

<div class="key-takeaway">
    <h3>Paying for infusions now?</h3>
    <p>Drug lines are easy to get wrong, because one wrong unit count can multiply the price. <a href="/scan">Check the hospital bill free</a>, and read <a href="/guides/j-codes-hospital-drug-charges/">how J-codes and units work</a>.</p>
</div>

<h2 id="other-services">Why the rest of your bill may rise</h2>

<p>By law this change cannot simply save Medicare the money. What is taken off drug payments gets added to payments for other outpatient services, such as scans, procedures and the infusion visit itself. CMS puts that increase at <a href="https://www.federalregister.gov/documents/full_text/text/2026/11/06/2026-22739.txt" target="_blank" rel="noopener">about 7.5%</a>. Separately, CMS is trimming those same payments by 2% a year to recover extra money it paid out under an older version of the policy.</p>

<p>Your copay for those services is a share of the payment, so it moves the same way.</p>

<div class="bill-example">
<p><strong>Example (made-up prices, deductible met, looking only at the 7.5% change):</strong></p>
<ul>
    <li>Patient A gets a $2,000 (average sales price) drug at a 340B hospital, plus $400 of other hospital services. Drug share: 20% of $2,120 = $424 before, 20% of $1,440 = $288 after. Other services: $80 before, $86 after. Total: $504 falls to $374.</li>
    <li>Patient B has no drug, only the $400 of services. Share: $80 rises to $86.</li>
</ul>
</div>

<p>So the people who gain are those on costly infused drugs. People who commented on the rule made this point, calling it a shift between patients more than a saving. CMS answered that for the person getting the drug, the difference would be "substantial and noticeable."</p>

<div class="key-takeaway">
    <h3>Look up the non-drug lines</h3>
    <p>Use our <a href="/calculator">free Medicare rate calculator</a> for the infusion, scan or visit codes on your bill, so you can see what each one should roughly cost.</p>
</div>

<h2 id="reading-the-claim">How to spot a 340B drug on a claim</h2>

<p>From January 1, hospitals must put a two-letter tag, called a modifier, next to each separately paid drug. It won’t always print on a patient statement, so ask for an itemized bill with codes and modifiers.</p>

<table>
    <thead><tr><th>Modifier</th><th>Meaning in 2027</th><th>Rate</th></tr></thead>
    <tbody>
        <tr><td><strong>JG</strong></td><td>Bought through 340B</td><td>Lower rate applies</td></tr>
        <tr><td><strong>TB</strong></td><td>Reported for information only, such as a 340B drug at an exempt hospital</td><td>No cut</td></tr>
        <tr><td><strong>ND</strong></td><td>Not bought through 340B</td><td>No cut</td></tr>
    </tbody>
</table>

<p>If your hospital is in the program but your drug shows ND, that is not automatically an error. Hospitals do buy some drugs outside it. You can ask:</p>

<blockquote>
<p>"I received [drug] on [date]. Was it purchased under 340B? If so, was modifier JG on the claim, and is my coinsurance based on the 2027 rate?"</p>
</blockquote>

<p>Then compare the drug line with your Medicare Summary Notice. Our guide on <a href="/guides/medicare-summary-notice-vs-hospital-bill/">matching the notice to the bill</a> shows where to look.</p>

<div class="key-takeaway">
    <h3>Can’t cover your share?</h3>
    <p>Ask whether the hospital’s financial assistance policy covers Medicare coinsurance. See <a href="/guides/hospital-financial-assistance-charity-care/">how hospital charity care works</a> and ask before the next infusion.</p>
</div>

<h2 id="could-it-be-undone">Could a court undo it?</h2>

<p>It happened before. Medicare cut 340B drug payments in 2018, and in 2022 the Supreme Court ruled those cuts <a href="https://www.supremecourt.gov/opinions/21pdf/20-1114_09m1.pdf" target="_blank" rel="noopener">unlawful</a>, because the government had not first surveyed what hospitals pay for drugs. This time CMS ran a survey, from January to April 2026. Hospital groups say it was flawed. The Association of American Medical Colleges called it <a href="https://www.fiercehealthcare.com/regulatory/cms-final-2027-outpatient-pay-rule-brings-hospitals-little-relief-340b-site-neutral" target="_blank" rel="noopener">"hasty and faulty."</a></p>

<p>As of December 15, 2026, our news search did not turn up a lawsuit aimed at this rate. We did not search court dockets, and one could still be filed. The <a href="https://www.aha.org/legal-documents/2026-10-09-aha-files-340b-complaint-declaratory-and-injunctive-relief-against-hhs-hrsa" target="_blank" rel="noopener">American Hospital Association’s October lawsuit</a> is about something else, a 340B rebate program for drug makers. Would you get a bill later if the hospitals won? Last time, Medicare repaid hospitals in a lump sum for most claims and included the patients’ share, since hospitals were not legally able to collect it from patients. For some 2022 claims that had been reprocessed, though, hospitals could collect. Keep your notices and receipts.</p>

<p>Don’t delay treatment to wait for January, or switch hospitals for the price alone, without talking to your care team.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Is the $900 savings guaranteed?</h3>
        <p>No. It is a CMS estimate of the average saving in 2027 for a patient who receives a qualifying drug in a hospital outpatient department. Yours depends on the drug, the dose, how often you get it, and whether you have other coverage.</p>
    </div>
    <div class="faq-item">
        <h3>Does this lower what uninsured patients pay for hospital drugs?</h3>
        <p>No. It changes what Medicare pays. Uninsured patients can ask about the hospital’s financial assistance policy and a discounted cash price.</p>
    </div>
    <div class="faq-item">
        <h3>What if I get the same drug at a doctor’s office?</h3>
        <p>This rule covers hospital outpatient departments. In a doctor’s office you usually pay up to 20% of the Medicare-approved amount for a Part B drug, so compare the two totals, including the charge for giving the drug.</p>
    </div>
    <div class="faq-item">
        <h3>Is there a limit on my copay for one hospital drug?</h3>
        <p>Yes, in Original Medicare. CMS says coinsurance for a separately paid outpatient hospital drug cannot be more than that year’s inpatient hospital deductible, which is $1,776 in 2027.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.federalregister.gov/documents/full_text/text/2026/11/06/2026-22739.txt" target="_blank" rel="noopener">Federal Register &mdash; CY 2027 hospital outpatient final rule (full text)</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/calendar-year-2027-hospital-outpatient-prospective-payment-system-opps-ambulatory-surgical-center-0" target="_blank" rel="noopener">CMS &mdash; CY 2027 hospital outpatient final rule fact sheet</a></li>
    <li><a href="https://www.hfma.org/wp-content/uploads/2026/11/510160-CY-2027-OPPS-ASC-Final-Rule-Summary.pdf" target="_blank" rel="noopener">Healthcare Financial Management Association &mdash; Final rule summary (PDF)</a></li>
    <li><a href="https://www.aha.org/news/headline/2026-11-04-cms-finalizes-increases-medicare-hospital-outpatient-department-payment-rates-changes-site-neutral-and" target="_blank" rel="noopener">American Hospital Association &mdash; News on the final rule, Nov. 4, 2026</a></li>
    <li><a href="https://www.fiercehealthcare.com/regulatory/cms-final-2027-outpatient-pay-rule-brings-hospitals-little-relief-340b-site-neutral" target="_blank" rel="noopener">Fierce Healthcare &mdash; Final 2027 outpatient rule</a></li>
    <li><a href="https://www.supremecourt.gov/opinions/21pdf/20-1114_09m1.pdf" target="_blank" rel="noopener">Supreme Court &mdash; American Hospital Association v. Becerra (2022)</a></li>
    <li><a href="https://www.federalregister.gov/documents/full_text/text/2023/11/08/2023-24407.txt" target="_blank" rel="noopener">Federal Register &mdash; 2023 final rule on the 340B remedy</a></li>
    <li><a href="https://www.medicare.gov/coverage/prescription-drugs-outpatient" target="_blank" rel="noopener">Medicare.gov &mdash; Prescription drugs (outpatient)</a></li>
    <li><a href="https://340bopais.hrsa.gov/" target="_blank" rel="noopener">HRSA &mdash; 340B database</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles" target="_blank" rel="noopener">CMS &mdash; 2027 Medicare Parts A and B premiums and deductibles</a></li>
</ul>
""",
})
