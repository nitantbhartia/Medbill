"""Guide: NICU Bills Explained: Understanding and Fighting Newborn ICU Charges."""

from guides import register, _embed

register("nicu-bills-explained", {
    "title": "NICU Bills Explained: Why They're High & How to Lower Them",
    "meta_description": "The average NICU admission cost $71,158 in 2021 for families with job-based insurance. See what's on the bill, spot errors and find help paying.",
    "published": "2026-02-28",
    "reviewed_on": "2026-12-17",
    "author": "BillKarma Team",
    "category": "Billing Basics",
    "faqs": [
        {
            "q": "How much does a NICU stay cost per day?",
            "a": "For people with job-based insurance, the average NICU admission cost $71,158 in 2021, counting what insurers and patients paid together, according to the Health Care Cost Institute. The range was wide: about $4,500 at the low end to $162,000 at the high end. The average stay was 14 days. At the highest level of care (Level IV), the hospital portion averaged $3,741 a day. Doctors&rsquo; bills were extra. The price billed before insurance can be higher."
        },
        {
            "q": "Does insurance cover NICU stays?",
            "a": "Yes. Under the ACA, newborn care is an Essential Health Benefit, and medically necessary NICU care must be covered by marketplace and employer plans. However, you are still responsible for your deductible, coinsurance, and copays up to your plan&rsquo;s out-of-pocket maximum. Most families with a NICU stay hit their annual out-of-pocket maximum quickly, which means insurance covers 100% of remaining charges after that threshold. Verify your baby is enrolled on your insurance plan within 30 days of birth."
        },
        {
            "q": "Why did I get a separate bill for my baby&rsquo;s NICU stay?",
            "a": "Your baby is a separate patient from the moment of birth. The hospital opens a new medical record and billing account for the baby immediately. The mother&rsquo;s bill covers labor, delivery, and postpartum care. The baby&rsquo;s bill covers NICU room and board, physician services, labs, medications, and procedures. Each bill is processed through insurance independently, with separate deductibles and cost-sharing."
        },
        {
            "q": "Can my baby qualify for Medicaid to cover NICU costs?",
            "a": "Possibly. If the mother was eligible for Medicaid and received Medicaid-covered care on the day of birth, the baby is covered until the first birthday with no separate application. Otherwise Medicaid looks at household income, not the baby&rsquo;s own income. Income limits for infants are often higher than for adults, so a baby can qualify when the parents don&rsquo;t. You can apply at any time of year. Medicaid can also pay for care in the three months before the month you apply. For most applications made on or after January 1, 2027, that drops to two months. Ask the NICU social worker to help you apply."
        },
        {
            "q": "What should I do if I think my NICU bill has errors?",
            "a": "Request a line-by-line itemized bill from the hospital billing department. Compare the number of days billed to your baby&rsquo;s actual NICU admission and discharge dates from the medical record. Verify the level of care billed (Level II, III, or IV) matches what the medical record documents. Check for duplicate daily charges and supplies that should be included in the daily room rate. Use the <a href='/scan'>BillKarma scanner</a> to automatically flag discrepancies."
        },
        {
            "q": "What is the difference between NICU Level II, III, and IV?",
            "a": "Level II (special care nursery) provides care for moderately ill newborns &mdash; IV feeding, oxygen therapy, and monitoring. Level III (NICU) handles critically ill infants requiring sustained life support, advanced respiratory care, and subspecialty consultations. Level IV (regional NICU) provides the highest level of care including complex surgical repair of congenital conditions. Each level carries significantly higher daily rates, and billing your baby at a higher level than the care actually provided is one of the most common NICU billing errors."
        },
    ],
    "body": f"""
<p class="lead">
  A NICU stay is one of the most expensive events in American healthcare &mdash; averaging
  <strong>$71,158 per admission</strong> in 2021 for families with job-based insurance, according to the <a href="https://healthcostinstitute.org/hcci-research/nicu-use-and-spending-1" target="_blank" rel="noopener">Health Care Cost Institute</a>.
  For parents already dealing with the stress of a sick newborn, the bills can be devastating.
  But NICU bills are also among the most error-prone in hospital billing, and there are more
  financial protections available than most families realize. This guide walks you through every component of a NICU bill, shows you how to
  spot the most common errors, and connects you with the financial resources that can help.
</p>

<nav class="toc">
  <h2>In this guide</h2>
  <ol>
    <li><a href="#nicu-costs">How much does a NICU stay cost?</a></li>
    <li><a href="#who-gets-the-bill">Who gets the bill &mdash; mom vs. baby</a></li>
    <li><a href="#common-errors">The 5 most common NICU billing errors</a></li>
    <li><a href="#reading-your-bill">Reading your NICU itemized bill</a></li>
    <li><a href="#insurance-coverage">Insurance coverage for NICU stays</a></li>
    <li><a href="#financial-assistance">Financial assistance for NICU families</a></li>
    <li><a href="#negotiating">Negotiating and disputing NICU bills</a></li>
    <li><a href="#protecting-yourself">Protecting yourself during the NICU stay</a></li>
    <li><a href="#faq">Frequently asked questions</a></li>
    <li><a href="#sources">Sources</a></li>
  </ol>
</nav>

<h2 id="nicu-costs">1. How much does a NICU stay cost?</h2>
<p>
  NICU costs depend primarily on the level of care your baby requires and the length of stay.
  Hospitals classify their neonatal units into four levels, each with dramatically different
  staffing ratios, equipment, and daily rates. The table shows what insurers and patients together
  paid in 2021 under job-based insurance, from the <a href="https://healthcostinstitute.org/hcci-research/nicu-use-and-spending-1" target="_blank" rel="noopener">Health Care Cost Institute</a>. The price billed before insurance can be higher.
</p>

<table>
  <thead>
    <tr><th>2021, job-based insurance</th><th>Amount</th></tr>
  </thead>
  <tbody>
    <tr><td>Average NICU admission, hospital and doctors</td><td>$71,158</td></tr>
    <tr><td>Lower-cost admissions (10th percentile)</td><td>$4,488</td></tr>
    <tr><td>Higher-cost admissions (90th percentile)</td><td>$161,929</td></tr>
    <tr><td>Average stay that reached Level IV, the highest level</td><td>Over $128,000</td></tr>
    <tr><td>Hospital portion per day, Level IV</td><td>$3,741</td></tr>
    <tr><td>Hospital portion per day, regular newborn nursery</td><td>$1,203</td></tr>
  </tbody>
</table>

<p>
  The average NICU stay in that data was 14 days. One in ten lasted 3 days or less, and one in ten
  lasted 34 days or more. The most you pay is set by your plan&rsquo;s out-of-pocket limit, not by the size
  of the bill, as long as the care is covered and in network. A stay that runs into a new plan year can
  count toward two years&rsquo; limits.
</p>

<div class="key-takeaway">
  <h3>Key Takeaway</h3>
  <p>
    Expect more than one bill. Neonatologists and other doctors often bill separately from the hospital.
    Use our <a href="/calculator">cost calculator</a> to estimate what your insurance should
    actually pay for common NICU services.
  </p>
</div>

<h2 id="who-gets-the-bill">2. Who gets the bill &mdash; mom vs. baby</h2>
<p>
  This is one of the most critical &mdash; and most misunderstood &mdash; aspects of NICU billing.
  From the moment your baby is born, the hospital opens a separate patient account in the baby&rsquo;s
  name. The mother&rsquo;s bill covers labor, delivery, and her postpartum care. The baby&rsquo;s
  bill covers everything related to the NICU stay: room and board, physician services, labs,
  medications, procedures, and supplies.
</p>
<p>
  <strong>The insurance enrollment trap:</strong> Your baby is a separate person who needs their
  own insurance coverage. Most employer plans and marketplace plans have a <strong>30-day window</strong>
  to add a newborn as a dependent. If you miss this window, the mother&rsquo;s plan may cover
  the delivery but <strong>not</strong> the baby&rsquo;s NICU stay &mdash; leaving you personally
  responsible for tens or hundreds of thousands of dollars.
</p>
<p>
  <strong>Newborn coverage period:</strong> Most insurance plans provide automatic coverage for
  a newborn for the first 30 days of life, even before you formally add the baby to the plan.
  This gives you a grace period to complete paperwork, but you must still officially enroll the
  baby within that window to maintain coverage beyond the initial period.
</p>
<p>
  <strong>Medicaid for newborns:</strong> If the mother was eligible for Medicaid and received Medicaid-covered care on the day of birth, the baby is <a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/pdf/CFR-2025-title42-vol4-sec435-117.pdf" target="_blank" rel="noopener">covered until the first birthday without an application</a>. Otherwise Medicaid looks at <a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/pdf/CFR-2025-title42-vol4-sec435-118.pdf" target="_blank" rel="noopener">household income</a>, not the baby&rsquo;s own income. Income limits for infants are often higher than for adults, so a baby can qualify when the parents don&rsquo;t.
</p>


<h2 id="common-errors">3. The 5 most common NICU billing errors</h2>
<p>
  NICU billing is among the most complex in hospital medicine, and complexity breeds errors.</p>
<p>
  <strong>a) Duplicate daily charges:</strong> Hospital billing systems sometimes enter the
  admission day twice, creating a duplicate room-and-board charge on day one. One extra day can add
  thousands of dollars. This happens most often when a baby
  is admitted to the NICU directly from the delivery room and the system logs both the birth
  admission and the NICU admission as separate billable events on the same calendar date.
</p>
<p>
  <strong>b) Charges continuing after discharge or transfer:</strong> When a baby is stepped down
  from Level III to Level II care, or discharged from the NICU entirely, the billing system should
  reflect the lower rate (or stop charges altogether) on the transfer or discharge date. Compare those dates with the medical
  record, because extra days at the higher rate add up quickly.
</p>
<p>
  <strong>c) Unbundled lab panels:</strong> A complete blood count (CBC) and basic metabolic panel
  (BMP) are routine NICU labs. When billed as a panel (CPT 85025 for CBC, CPT 80048 for BMP),
  they cost significantly less than when each component is billed individually. Some hospitals
  bill each test in the panel as a separate line item &mdash; for example, billing white blood cell
  count, hemoglobin, hematocrit, and platelet count as four separate charges instead of one CBC.
  This &ldquo;unbundling&rdquo; can triple the lab charges on a NICU bill.
</p>
<p>
  <strong>d) Room-level upcoding:</strong> This occurs when Level II (special care) is billed
  at Level III (intensive care) rates, or Level III care is billed at Level IV rates. The higher level has a
  higher daily rate, so the error grows with every day of the stay. The only
  way to verify is to compare the revenue codes on the itemized bill against the medical record&rsquo;s
  documentation of where the baby was physically located and what level of monitoring was provided.
</p>
<p>
  <strong>e) Supplies already included in the daily rate billed separately:</strong> NICU daily
  room rates are supposed to include routine supplies: pulse oximetry sensors, standard IV tubing,
  temperature probes, and basic feeding supplies. Some hospitals bill these items as separate
  line charges on top of the daily rate. This double-billing is difficult to catch without an
  itemized bill and knowledge of what the daily rate is supposed to include.
</p>

<div class="bill-example">
    <p class="example-label"><strong>Made-up example.</strong> Not a real bill, patient or provider.</p>
  <h3>Sample NICU Bill With Flagged Errors</h3>
  <div class="line-item">
    <span class="desc">NICU Level III &mdash; Day 1 (Admission)</span>
    <span class="amount">$3,500.00</span>
  </div>
  <div class="line-item flagged">
    <span class="desc">NICU Level III &mdash; Day 1 (Duplicate admission charge)</span>
    <span class="amount">$3,500.00</span>
    <span class="flag">Duplicate daily charge &mdash; same date of service billed twice &mdash; dispute</span>
  </div>
  <div class="line-item">
    <span class="desc">NICU Level III &mdash; Days 2&ndash;7</span>
    <span class="amount">$21,000.00</span>
  </div>
  <div class="line-item flagged">
    <span class="desc">NICU Level III &mdash; Days 8&ndash;10 (medical record shows transfer to Level II on Day 8)</span>
    <span class="amount">$10,500.00</span>
    <span class="flag">Room-level upcoding &mdash; baby was in Level II from Day 8 &mdash; correct rate: $7,500 &mdash; dispute $3,000</span>
  </div>
  <div class="line-item">
    <span class="desc">Neonatologist daily care (CPT 99469 x 10 days)</span>
    <span class="amount">$8,200.00</span>
  </div>
  <div class="line-item flagged">
    <span class="desc">WBC count (CPT 85048), Hemoglobin (CPT 85018), Hematocrit (CPT 85014), Platelet (CPT 85049)</span>
    <span class="amount">$480.00</span>
    <span class="flag">Unbundled CBC &mdash; should be billed as CPT 85025 at ~$120 &mdash; dispute $360</span>
  </div>
  <div class="line-item">
    <span class="desc">Basic metabolic panel (CPT 80048 x 4)</span>
    <span class="amount">$520.00</span>
  </div>
  <div class="line-item flagged">
    <span class="desc">Pulse oximetry sensor (supply) x 10</span>
    <span class="amount">$350.00</span>
    <span class="flag">Routine supply included in daily room rate &mdash; should not be billed separately &mdash; dispute</span>
  </div>
  <div class="line-item">
    <span class="desc">Respiratory therapy (CPT 94660 x 7 days)</span>
    <span class="amount">$2,800.00</span>
  </div>
  <div class="line-item">
    <span class="desc">IV therapy / medications</span>
    <span class="amount">$1,650.00</span>
  </div>
  <div class="line-total">
    <span class="desc">Total Billed (with errors)</span>
    <span class="amount">$52,500.00</span>
  </div>
  <div class="line-total">
    <span class="desc">Corrected Total (after removing duplicates, upcoding, unbundling, and supply errors)</span>
    <span class="amount">$45,290.00</span>
  </div>
</div>

<p>
  <strong>That&rsquo;s $7,210 in potential billing errors on a single 10-day NICU stay.</strong>
  With 20% coinsurance, the family&rsquo;s overpayment would be $1,442. On a longer stay, these
  errors compound dramatically.
  <a href="/scan">Upload your NICU bill to BillKarma</a> &mdash; we check for duplicate charges,
  unbundled labs, and room-level upcoding automatically.
</p>

<h2 id="reading-your-bill">4. Reading your NICU itemized bill</h2>
<p>
  An itemized NICU bill can run dozens of pages. Knowing the key codes helps you navigate it
  efficiently and spot problems. Here are the codes you&rsquo;ll see most often.
</p>
<p>
  <strong>Neonatal critical care codes:</strong> CPT 99468 is the initial day of neonatal critical
  care (used for the first day of NICU admission for a critically ill neonate 28 days or younger).
  CPT 99469 covers each subsequent day of neonatal critical care. These are physician charges
  billed by the neonatologist &mdash; not the facility daily rate.
</p>
<p>
  <strong>Intensive care by current weight:</strong> CPT 99477 covers initial hospital care of a
  neonate requiring intensive care. After the first day, the code depends on the
  baby&rsquo;s weight that day, according to the <a href="https://www.aafp.org/family-physician/practice-and-career/getting-paid/coding/newborn-care-services.html" target="_blank" rel="noopener">American Academy of Family Physicians</a>: CPT 99478 for under 1,500 grams, 99479 for
  1,500&ndash;2,500 grams, and 99480 for 2,501&ndash;5,000 grams.
</p>
<p>
  <strong>Revenue codes for NICU room and board:</strong> Revenue code 0173 is used for NICU
  room and board charges on the hospital facility bill. Revenue code 0171 is for the newborn
  nursery (Level I), and 0172 is for the special care nursery (Level II). If you see revenue
  code 0173 on dates when your baby&rsquo;s medical record shows Level II care, the room rate
  is being upcoded.
</p>
<p>
  <strong>Common lab codes:</strong> CPT 85025 (complete blood count with differential), CPT
  80048 (basic metabolic panel), CPT 82247 (bilirubin, total &mdash; very common in NICU for
  jaundice monitoring), CPT 82803 (blood gas analysis). If you see individual component codes
  instead of panel codes for CBC or BMP, the bill may contain unbundled lab charges.
</p>
<p>
  <strong>How to request an itemized bill:</strong> Call the hospital billing department and
  specifically ask for a &ldquo;line-by-line itemized statement with CPT codes, revenue codes,
  and dates of service.&rdquo; A summary bill is not sufficient for an audit. Under federal law
  and most state laws, you have the right to receive an itemized bill. For a comprehensive walkthrough,
  read our guide on <a href="/guides/how-to-get-itemized-hospital-bill/">how to get an itemized
  hospital bill</a>.
</p>

<h2 id="insurance-coverage">5. Insurance coverage for NICU stays</h2>
<p>
  Under the Affordable Care Act, newborn care is an Essential Health Benefit. All marketplace
  plans and most employer-sponsored plans must cover medically necessary NICU care. Here&rsquo;s
  what you need to know about how coverage works in practice.
</p>
<p>
  <strong>What&rsquo;s typically covered:</strong> All medically necessary NICU services are
  covered, including room and board, physician care, labs, imaging, respiratory therapy,
  medications, and surgical procedures. Insurance does not question the medical necessity of a
  NICU admission itself &mdash; if a neonatologist admits your baby to the NICU, that decision
  is presumed medically necessary.
</p>
<p>
  <strong>What&rsquo;s sometimes denied:</strong> Insurance may deny coverage for experimental
  treatments not yet FDA-approved, extended monitoring after the baby is medically stable for
  discharge (so-called &ldquo;social admissions&rdquo; where the baby is ready but the family
  is not), and certain non-formulary medications when a formulary alternative exists.
</p>
<p>
  <strong>How to appeal a NICU claim denial:</strong> If any portion of your NICU claim is
  denied, you have the right to an internal appeal with your insurer and, if that fails, an
  external review by an independent third party. For NICU claims, the most effective appeal
  strategy is obtaining a letter of medical necessity from the attending neonatologist explaining
  why the denied service was required. Read our full guide on
  <a href="/guides/appeal-insurance-denial/">how to appeal an insurance denial</a> for step-by-step
  instructions.
</p>
<p>
  <strong>Max out-of-pocket (MOOP):</strong> Most families with a NICU baby hit their annual
  out-of-pocket maximum within days. For 2026 Marketplace plans, the <a href="https://www.healthcare.gov/glossary/out-of-pocket-maximum-limit/" target="_blank" rel="noopener">highest limit allowed</a> is $10,600 for
  one person and $21,200 for a family. In 2027 it is $12,000 and $24,000. Once you reach this limit, your plan
  pays 100% of covered services for the rest of the plan year. This means a $300,000 NICU bill
  could cost you no more than your family limit &mdash; but only if your baby is enrolled on the plan
  and the care is covered and in network.
</p>

<div class="key-takeaway">
  <h3>Key Takeaway</h3>
  <p>
    Add your baby to your insurance plan within 30 days of birth &mdash; this is the single most
    important financial step you can take during a NICU stay. Missing this deadline can leave you
    responsible for the full NICU bill. If your baby&rsquo;s NICU stay crosses from one plan year
    into the next (for example, born in December with discharge in January), your out-of-pocket
    maximum resets &mdash; meaning you could pay up to the max twice. Use our
    <a href="/calculator">out-of-pocket calculator</a> to estimate your total exposure.
  </p>
</div>

<h2 id="financial-assistance">6. Financial assistance for NICU families</h2>
<p>
  Even with insurance, NICU bills can be financially devastating. Multiple programs exist to help
  NICU families, and most are underutilized because parents don&rsquo;t know they exist or are
  too overwhelmed to apply during the NICU stay.
</p>
<p>
  <strong>Nonprofit hospital charity care:</strong> This is especially important for NICU families.
  Under IRS Section 501(r), every nonprofit hospital is legally required to offer a Financial
  Assistance Policy (charity care) to patients who cannot afford their bills. Each
  hospital sets its own income limits, and some states <a href="/guides/hospital-charity-care-by-state/">set a minimum by law</a>. Since the majority of children&rsquo;s hospitals and academic medical centers with
  Level III/IV NICUs are nonprofit institutions, most NICU families can apply. Use our
  <a href="/charity-care">charity care eligibility tool</a> to check whether your hospital offers
  financial assistance and what income limits apply.
</p>
<p>
  <strong>Medicaid for the baby:</strong> Even if the parents don&rsquo;t qualify for Medicaid,
  the baby may qualify independently. Medicaid eligibility for children extends to higher income
  levels than for adults in most states (often up to 200&ndash;300% of the federal poverty level).
  You can apply at any time of year. If the baby would have qualified, Medicaid can pay for care in the <a href="https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/pdf/CFR-2025-title42-vol4-sec435-915.pdf" target="_blank" rel="noopener">three months before the month you apply</a>. For most applications made on or after January 1, 2027, <a href="https://www.congress.gov/119/plaws/publ21/PLAW-119publ21.htm" target="_blank" rel="noopener">a 2025 federal law</a> cuts that to two months. CHIP, the program for children in families that earn too much for Medicaid, has its own start dates, which vary by state. Apply soon after the birth.
</p>
<p>
  <strong>SSI for severely ill newborns:</strong> Babies born with significant medical conditions
  may qualify for Supplemental Security Income (SSI). SSI eligibility is based on the baby&rsquo;s
  medical condition and the family&rsquo;s income and assets. In most states, SSI eligibility also
  triggers automatic Medicaid enrollment. The application process can begin while the baby is still
  in the NICU.
</p>
<p>
  <strong>Hospital social workers:</strong> Every NICU has a social worker assigned to help families
  navigate financial resources. Ask to speak with the NICU social worker as soon as possible after
  admission. They can help you apply for Medicaid, connect you with charity care programs, and
  identify other assistance programs specific to your hospital and state.
</p>
<p>
  <strong>Nonprofit support organizations:</strong> The Ronald McDonald House provides free or
  low-cost housing for families with children in the hospital. The March of Dimes offers a NICU
  Family Support program. Hand to Hold provides peer mentoring for NICU parents. These organizations
  don&rsquo;t pay medical bills directly, but they reduce the ancillary costs (housing, transportation,
  meals) that compound the financial burden of a NICU stay.
</p>
<p>
  If your NICU bill is already in collections or you simply cannot afford to pay, read our guide on
  <a href="/guides/cant-afford-medical-bill/">what to do when you can&rsquo;t afford a medical bill</a>
  for additional options including payment plans, hardship programs, and debt negotiation strategies.
</p>

<h2 id="negotiating">7. Negotiating and disputing NICU bills</h2>
<p>
  NICU bills are not fixed prices. They are starting points for negotiation. Here are specific
  strategies for reducing your NICU bill.
</p>
<p>
  <strong>Request a line-by-line itemized bill:</strong> This is always the first step. You cannot
  identify errors or negotiate effectively from a summary bill that shows only a total. Call the
  hospital billing department and request the full itemized statement with CPT codes, revenue codes,
  dates of service, and unit quantities. For more detail, see our guide on
  <a href="/guides/how-to-get-itemized-hospital-bill/">how to get an itemized hospital bill</a>.
</p>
<p>
  <strong>Ask how your insurer&rsquo;s price was set:</strong> Hospitals must post the prices they have agreed with
  insurers. If you are uninsured, ask for the cash price in writing, and compare it with those rates when you negotiate.
</p>
<p>
  <strong>Challenge charges after the discharge date:</strong> Cross-reference every line item&rsquo;s
  date of service against the baby&rsquo;s actual discharge date from the medical record. Any charge
  dated after discharge is an error. Similarly, if the baby was transferred to a lower level of care
  mid-stay, charges at the higher rate after the transfer date are disputable.
</p>
<p>
  <strong>Ask for re-adjudication if baby was retro-enrolled in Medicaid:</strong> If your baby
  was retroactively enrolled in Medicaid, the hospital must re-submit the bill to Medicaid for
  payment. Contact the hospital billing department with the baby&rsquo;s Medicaid ID number and
  effective date. The hospital is required to bill Medicaid as the primary payer (or secondary
  payer if the baby also has private insurance) and cannot hold you responsible for amounts
  Medicaid would cover.
</p>


<h2 id="protecting-yourself">8. Protecting yourself during the NICU stay</h2>
<p>
  The best time to protect yourself financially is during the NICU stay &mdash; not after the
  bills arrive. Here are the steps every NICU parent should take.
</p>
<p>
  <strong>Add baby to insurance immediately:</strong> You have 30 days from the date of birth
  to add your baby to your health insurance plan as a qualifying life event. Do not wait. Call
  your insurance company or your employer&rsquo;s HR department within the first 48 hours and
  start the enrollment process. Coverage is typically retroactive to the date of birth.
</p>
<p>
  <strong>Ask about Medicaid eligibility:</strong> Even if you have private insurance, your baby
  may qualify for Medicaid as a secondary payer, which can cover your deductible and coinsurance.
  Ask the hospital social worker or a Medicaid eligibility specialist whether your baby qualifies.
  In states that expanded Medicaid, income limits for children are often higher than you might expect.
</p>
<p>
  <strong>Talk to the hospital social worker early:</strong> Do not wait until discharge or until
  the bill arrives. Meet with the NICU social worker within the first few days of admission. They
  can start financial assistance applications, connect you with Medicaid, and identify programs
  you may not know about.
</p>
<p>
  <strong>Keep a log of treatments and procedures:</strong> Maintain a simple daily log of what
  happens to your baby: what tests were done, what medications were given, what equipment was used,
  when the baby was moved to a different unit or level of care. This log becomes invaluable when
  you receive the itemized bill and need to verify that every charge corresponds to care that was
  actually provided.
</p>
<p>
  <strong>Request interim itemized bills:</strong> For NICU stays longer than 2 weeks, ask the
  billing department for interim itemized statements. Reviewing charges while the stay is still
  in progress lets you catch errors early &mdash; before they compound over weeks or months. It
  also gives you time to start the dispute process before the final bill arrives.
</p>
<p>
  For a complete walkthrough of understanding and auditing all charges related to your baby&rsquo;s
  hospital stay (not just the NICU portion), see our <a href="/guides/newborn-hospital-bill-guide/">guide
  to newborn hospital bills</a>. And for the mother&rsquo;s side of the bill, read our
  <a href="/guides/maternity-hospital-bill/">maternity hospital bill guide</a>.
</p>
<p>
  <a href="/scan">Upload your NICU bill to BillKarma now</a> &mdash; our scanner checks for
  duplicate charges, unbundled labs, room-level upcoding, charges past the discharge date, and
  supply double-billing. Most families get results in under 2 minutes.
</p>

<h2 id="faq">Frequently asked questions</h2>
<div class="faq-section">
  <div class="faq-item">
    <h3>How much does a NICU stay cost per day?</h3>
    <p>
      For people with job-based insurance, the average NICU admission cost $71,158 in 2021, counting what insurers and patients paid together, according to the Health Care Cost Institute. The range was wide: about $4,500 at the low end to $162,000 at the high end. The average stay was 14 days. At the highest level of care (Level IV), the hospital portion averaged $3,741 a day. Doctors&rsquo; bills were extra. The price billed before insurance can be higher.
    </p>
  </div>
  <div class="faq-item">
    <h3>Does insurance cover NICU stays?</h3>
    <p>
      Yes. Under the ACA, newborn care is an Essential Health Benefit, and medically necessary
      NICU care must be covered by marketplace and employer plans. However, you are still responsible
      for your deductible, coinsurance, and copays up to your plan&rsquo;s out-of-pocket maximum.
      Most families with a NICU stay hit their annual out-of-pocket maximum quickly, which means
      insurance covers 100% of remaining charges after that threshold. Verify your baby is enrolled
      on your insurance plan within 30 days of birth.
    </p>
  </div>
  <div class="faq-item">
    <h3>Why did I get a separate bill for my baby&rsquo;s NICU stay?</h3>
    <p>
      Your baby is a separate patient from the moment of birth. The hospital opens a new medical
      record and billing account for the baby immediately. The mother&rsquo;s bill covers labor,
      delivery, and postpartum care. The baby&rsquo;s bill covers NICU room and board, physician
      services, labs, medications, and procedures. Each bill is processed through insurance
      independently, with separate deductibles and cost-sharing.
    </p>
  </div>
  <div class="faq-item">
    <h3>Can my baby qualify for Medicaid to cover NICU costs?</h3>
    <p>
      Possibly. If the mother was eligible for Medicaid and received Medicaid-covered care on the day of birth, the baby is covered until the first birthday with no separate application. Otherwise Medicaid looks at household income, not the baby&rsquo;s own income. Income limits for infants are often higher than for adults, so a baby can qualify when the parents don&rsquo;t. You can apply at any time of year. Medicaid can also pay for care in the three months before the month you apply. For most applications made on or after January 1, 2027, that drops to two months.
    </p>
  </div>
  <div class="faq-item">
    <h3>What should I do if I think my NICU bill has errors?</h3>
    <p>
      Request a line-by-line itemized bill from the hospital billing department. Compare the number
      of days billed to your baby&rsquo;s actual NICU admission and discharge dates from the medical
      record. Verify the level of care billed (Level II, III, or IV) matches what the medical record
      documents. Check for duplicate daily charges and supplies that should be included in the daily
      room rate. Use the <a href="/scan">BillKarma scanner</a> to automatically flag discrepancies.
    </p>
  </div>
  <div class="faq-item">
    <h3>What is the difference between NICU Level II, III, and IV?</h3>
    <p>
      Level II (special care nursery) provides care for moderately ill newborns &mdash; IV feeding,
      oxygen therapy, and monitoring. Level III (NICU) handles critically ill infants requiring
      sustained life support, advanced respiratory care, and subspecialty consultations. Level IV
      (regional NICU) provides the highest level of care including complex surgical repair of
      congenital conditions. Each level carries significantly higher daily rates, and billing your
      baby at a higher level than the care actually provided is one of the most common NICU billing
      errors.
    </p>
  </div>
</div>

<h2 id="sources">Sources</h2>
<ul class="sources-list">
  <li><a href="https://healthcostinstitute.org/hcci-research/nicu-use-and-spending-1" target="_blank" rel="noopener">Health Care Cost Institute: NICU Admissions and Spending, 2017&ndash;2021</a></li>
  <li><a href="https://www.healthcare.gov/glossary/out-of-pocket-maximum-limit/" target="_blank" rel="noopener">HealthCare.gov: Out-of-pocket maximum/limit</a></li>
  <li><a href="https://publications.aap.org/pediatrics/article/149/1/e2021052641/183898" target="_blank" rel="noopener">American Academy of Pediatrics &mdash; Levels of Neonatal Care (Policy Statement)</a></li>
  <li><a href="https://www.kff.org/health-costs/health-costs-associated-with-pregnancy-childbirth-and-postpartum-care/" target="_blank" rel="noopener">KFF: Health Costs Associated with Pregnancy, Childbirth, and Infant Care</a></li>
  <li><a href="https://www.medicaid.gov/medicaid/eligibility-policy" target="_blank" rel="noopener">Medicaid.gov: Eligibility Policy</a></li>
  <li><a href="https://www.irs.gov/charities-non-profits/financial-assistance-policy-and-emergency-medical-care-policy-section-501r4" target="_blank" rel="noopener">IRS &mdash; Section 501(r): Financial Assistance Policy Requirements for Nonprofit Hospitals</a></li>
</ul>
""",
})
