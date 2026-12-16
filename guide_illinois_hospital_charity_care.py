"""Guide: Illinois Hospital Charity Care."""

from guides import register, _embed

register("illinois-hospital-charity-care", {
    "title": "Illinois Hospital Charity Care: Free",
    "meta_description": "Illinois hospitals must give uninsured patients free care up to 200% FPL and discounts up to 600% FPL. Learn the income limits and how to apply.",
    "published": "2026-02-22",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "What is the income limit for free charity care at Illinois hospitals?",
            "a": "Under the Hospital Uninsured Patient Discount Act (210 ILCS 89), most Illinois hospitals must give free medically necessary care to uninsured Illinois residents at or below 200% of the Federal Poverty Level. In 2026, that is approximately $31,200 for a single individual or $64,400 for a family of four. Uninsured patients up to 600% FPL, or about $93,600 for a single person or $193,200 for a family of four, qualify for a discount. At rural and Critical Access hospitals the limits are 125% for free care and 300% for a discount. If you have insurance, ask about the hospital's own policy.",
        },
        {
            "q": "Does Illinois allow wage garnishment for medical debt?",
            "a": "Yes, but only after a creditor wins a court judgment. Under 735 ILCS 5/12-803, a creditor can take the lesser of 15% of your gross weekly wages or the amount of your disposable earnings above 45 times the state or federal minimum wage, whichever wage is higher. Many lower-wage workers cannot be garnished at all. You can also protect up to $4,000 in personal property, including money in the bank.",
        },
        {
            "q": "What is Illinois's statute of limitations on medical debt?",
            "a": "Illinois gives 5 years for unwritten contracts (735 ILCS 5/13-205) and 10 years for written contracts (735 ILCS 5/13-206). The 10-year limit can apply if you signed a financial responsibility agreement with the hospital. We did not find a separate time limit for medical debt. The clock starts when the right to sue arises, usually when the bill goes unpaid. A payment or new written promise to pay on a written contract can start a new 10 years. Always respond to a lawsuit.",
        },
        {
            "q": "How do I apply for charity care at an Illinois hospital?",
            "a": "Ask the billing department or patient financial services for the financial assistance application. Under the Fair Patient Billing Act (210 ILCS 88), hospitals must offer to screen every uninsured patient for public coverage and financial assistance. Gather proof of income (your most recent federal tax return or recent pay stubs), proof of household size, and proof that you live in Illinois. You have at least 90 days after discharge to apply for the uninsured discount. If a hospital does not follow the rules, call the Illinois Attorney General's Health Care hotline at 1-877-305-5145.",
        },
        {
            "q": "What is the 600% FPL sliding scale for Illinois hospital charity care?",
            "a": "The Hospital Uninsured Patient Discount Act requires most Illinois hospitals to discount bills for uninsured residents with income up to 600% FPL. In 2026, that is approximately $93,600 for a single person or $193,200 for a family of four. State law sets the discount by formula: an eligible patient cannot be charged more than about 135% of what the care cost the hospital. A hospital also cannot collect more than 20% of your family income in 12 months, though it may make an exception for people with large assets.",
        },
    ],
    "body": f"""
<p class="lead">Illinois requires most hospitals to provide free care to uninsured residents earning up to 200% of the Federal Poverty Level &mdash; and discounts all the way to 600% FPL ($193,200 for a family of four in 2026). This guide tells you exactly how to claim yours &mdash; and warns you about the state&rsquo;s 10-year time limit on written contracts, which can work against you if a hospital does take you to court.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#charitable-health-care-act">Illinois charity care laws (210 ILCS 89 and 210 ILCS 88)</a></li>
        <li><a href="#income-thresholds">2026 income thresholds: free care and discounts to 600% FPL</a></li>
        <li><a href="#cook-county-health">Cook County Health: care regardless of ability to pay</a></li>
        <li><a href="#how-to-apply">How to apply for charity care in Illinois</a></li>
        <li><a href="#bill-example">Annotated Illinois outpatient surgery bill</a></li>
        <li><a href="#statute-of-limitations">Illinois statute of limitations: the 10-year written contract rule</a></li>
        <li><a href="#wage-garnishment">Wage garnishment protections in Illinois</a></li>
        <li><a href="#case-studies">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="charitable-health-care-act">1. Illinois charity care laws (210 ILCS 89 and 210 ILCS 88)</h2>

<p>Two state laws protect hospital patients in Illinois. The <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000890K10" target="_blank" rel="noopener">Hospital Uninsured Patient Discount Act (210 ILCS 89)</a> sets free care and discounts for <strong>uninsured Illinois residents</strong>. The <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K16" target="_blank" rel="noopener">Fair Patient Billing Act (210 ILCS 88)</a> sets rules for screening, billing and collections. Both cover for-profit hospitals as well as nonprofits, so they go further than the federal 501(r) rules.</p>

<p>Core requirements:</p>

<ul>
    <li><strong>Free care at or below 200% FPL.</strong> Hospitals must write off the full charge for medically necessary services over $150 per visit.</li>
    <li><strong>Discounts up to 600% FPL.</strong> The hospital cannot charge an eligible patient more than about 135% of what the care cost the hospital. The law sets this <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000890K5" target="_blank" rel="noopener">by formula</a>.</li>
    <li><strong>Yearly cap.</strong> A hospital cannot collect more than 20% of your family income in a 12-month period. It may make an exception if you own large assets.</li>
    <li><strong>Lower limits at rural and Critical Access hospitals.</strong> Free care is required up to 125% FPL and discounts up to 300% FPL, for services over $300 per visit.</li>
    <li><strong>Screening required.</strong> Hospitals must offer to screen each uninsured patient for public insurance and financial assistance as early as reasonably possible.</li>
    <li><strong>Notice on the bill.</strong> Every bill sent to an uninsured patient <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K20" target="_blank" rel="noopener">must explain how to apply</a>. The hospital must also give you an itemized bill if you ask.</li>
    <li><strong>Limits on collections.</strong> Before sending an uninsured patient to collections, the hospital <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K30" target="_blank" rel="noopener">must screen you, apply your discount</a>, and give you a chance to set up a payment plan. Starting January 1, 2027, a hospital that sues over medical debt cannot put a lien on your main home.</li>
</ul>

<p><strong>If you have insurance:</strong> The discount law does not cover you, even if you have a high-deductible plan. Ask about the hospital&rsquo;s own policy. Federal rules require every nonprofit hospital to have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a>, and many cover insured patients too. The hospital must also offer insured patients a chance to ask for a payment plan before it uses a collection agency.</p>

<div class="key-takeaway">
    <strong>No insurance?</strong> If your household earns less than $193,200 (family of four) or $93,600 (single), you may qualify for a reduced hospital bill. Check your hospital&rsquo;s specific policy in our <a href="/hospitals/">hospital directory</a> and use our <a href="/calculator">calculator</a> to benchmark your charges against Medicare rates before applying.
</div>

<h2 id="income-thresholds">2. 2026 income thresholds: free care and discounts to 600% FPL</h2>

<table>
    <thead>
        <tr><th>Household Size</th><th>200% FPL (free care)</th><th>400% FPL</th><th>600% FPL (max for discount)</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$31,300</td><td>$62,600</td><td>$93,900</td></tr>
        <tr><td>2 people</td><td>$42,300</td><td>$84,600</td><td>$126,900</td></tr>
        <tr><td>3 people</td><td>$53,300</td><td>$106,600</td><td>$159,900</td></tr>
        <tr><td>4 people</td><td>$64,300</td><td>$128,600</td><td>$192,900</td></tr>
        <tr><td>5 people</td><td>$75,300</td><td>$150,600</td><td>$225,900</td></tr>
    </tbody>
</table>

<p><em>These limits are for uninsured patients at hospitals that are not rural or Critical Access hospitals. FPL figures based on 2026 HHS poverty guidelines. Verify current thresholds at <a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">aspe.hhs.gov</a> before applying.</em></p>

<p>Between 200% and 600% FPL, your discount depends on the hospital&rsquo;s costs. The law starts with the hospital&rsquo;s cost-to-charge ratio, which is its costs divided by its list prices. It multiplies that by 1.35 to set the most you can owe:</p>

<table>
    <thead>
        <tr><th>Hospital&rsquo;s Cost-to-Charge Ratio</th><th>Minimum Discount</th><th>Most You Can Owe on a $20,000 Bill</th></tr>
    </thead>
    <tbody>
        <tr><td>0.20</td><td>73%</td><td>$5,400</td></tr>
        <tr><td>0.30</td><td>59.5%</td><td>$8,100</td></tr>
        <tr><td>0.40</td><td>46%</td><td>$10,800</td></tr>
    </tbody>
</table>

<p><em>The ratios are examples. Ask your hospital for its cost-to-charge ratio. Many hospitals offer larger discounts under their own policies. The 20% of income cap may lower what you owe even more.</em></p>

<p>Use our calculator to compare what Medicare pays for your procedures and understand what &ldquo;reasonable&rdquo; looks like even after the charity care discount:</p>

{_embed(mode="markup", title="Compare your Illinois hospital bill to Medicare rates", subtitle="Enter a CPT code and billed amount to see the markup over Medicare.", height="420")}

<h2 id="cook-county-health">3. Cook County Health: care regardless of ability to pay</h2>

<p>For Chicago-area residents, <strong>Cook County Health</strong> (formerly the Cook County Bureau of Health Services) operates two hospitals &mdash; John H. Stroger Jr. Hospital and Provident Hospital &mdash; and more than 20 community health centers that provide care to Cook County residents regardless of ability to pay or insurance status.</p>

<p>Cook County Health&rsquo;s sliding-scale fee structure is separate from the state discount law and applies specifically to Cook County residents:</p>

<ul>
    <li><strong>Uninsured patients:</strong> Eligible for the sliding-scale discount based on income, with free care available at the lowest income levels</li>
    <li><strong>No credit check or citizenship requirement</strong> for the county care program</li>
    <li><strong>CountyCare:</strong> Illinois Medicaid managed care plan operated by Cook County Health for eligible Cook County residents</li>
    <li><strong>Enrollment assistance:</strong> Financial counselors at every Cook County Health facility can help patients enroll in CountyCare, marketplace plans, or the hospital&rsquo;s own financial assistance program</li>
</ul>

<p>If you received care at a private hospital in Cook County or a collar county and are struggling with the bill, you can still apply for that hospital&rsquo;s financial assistance. If you are uninsured, the Hospital Uninsured Patient Discount Act applies there too.</p>

<h2 id="how-to-apply">4. How to apply for charity care in Illinois</h2>

<h3>Step 1: Request the financial assistance application</h3>
<p>Illinois hospitals must offer to screen uninsured patients for financial assistance. If yours did not, call the billing department and say: &ldquo;I would like to apply for financial assistance under the Hospital Uninsured Patient Discount Act.&rdquo; You have <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000890K15" target="_blank" rel="noopener">at least 90 days after discharge</a> or your date of service to apply for the uninsured discount. Nonprofit hospitals must take applications for at least 240 days from the first bill after discharge under federal rules.</p>

<h3>Step 2: Gather your documents</h3>
<ul>
    <li>Most recent federal tax return (Form 1040) &mdash; pages 1 and 2</li>
    <li>Two to three recent pay stubs, or proof of unemployment/disability benefits</li>
    <li>Documentation of household size (birth certificates, tax dependents)</li>
    <li>Proof that you live in Illinois, such as a utility bill, lease or state ID</li>
    <li>Bank statements, if the hospital asks about assets</li>
    <li>Documentation of financial hardship if applicable (layoff notice, divorce decree, other medical bills)</li>
</ul>

<h3>Step 3: Submit a complete application</h3>
<p>Fill in every field &mdash; incomplete applications are a common cause of delays and denials. If a question does not apply, write &ldquo;N/A.&rdquo; Include a brief cover letter: &ldquo;I am requesting financial assistance under the Hospital Uninsured Patient Discount Act for care received on [date]. My household income is $[amount] for a household of [number].&rdquo; If the hospital asks for more papers, send them within 30 days. Once approved, your eligibility is <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K27" target="_blank" rel="noopener">good for at least 12 months</a>.</p>

<h3>Step 4: Follow up and appeal if denied</h3>
<p>Call within 5 business days to confirm receipt. Ask for a reference number. If denied, request the denial reason in writing and resubmit with any missing documents. Escalate to the hospital patient advocate if needed, or file a complaint with the <a href="https://illinoisattorneygeneral.gov/consumer-protection/health-care/" target="_blank" rel="noopener">Illinois Attorney General&rsquo;s Health Care Bureau</a> at 1-877-305-5145.</p>

<h2 id="bill-example">5. Annotated Illinois outpatient surgery bill</h2>

<p>The following example shows an Illinois outpatient surgery at a hospital-affiliated clinic (a Hospital Outpatient Department, or HOPD) with four billing problems: an inflated facility fee versus an independent ASC rate, a duplicate supply charge, upcoded procedure complexity, and a balance bill from an in-facility assistant surgeon.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Prairie Lakes Medical Pavilion (HOPD) &mdash; Date of Service: 02/04/2026</div>
    <div class="line-item error">
        <span>Revenue Code 0510 &mdash; HOPD Facility Fee &nbsp; &#10060; <em>Same procedure (laparoscopic cholecystectomy) at an independent ASC would cost $3,200 in facility fees. Hospital-affiliated HOPD fee is $8,900 &mdash; a 2.8&times; markup for using a hospital-owned clinic. If the patient could have been referred to an ASC, this may be an opportunity to negotiate. Request comparison quote in writing.</em></span>
        <span>$8,900.00</span>
    </div>
    <div class="line-item">
        <span>47562 &mdash; Laparoscopic Cholecystectomy (Surgeon Fee)</span>
        <span>$3,200.00</span>
    </div>
    <div class="line-item error">
        <span>A4550 &mdash; Surgical Tray/Supply Kit &times; 2 &nbsp; &#10060; <em>Only one surgical procedure was performed. Two surgical supply kit charges (billed as $840 each = $1,680 total) for a single operation is a duplicate charge. Dispute the second kit as a billing error.</em></span>
        <span>$1,680.00</span>
    </div>
    <div class="line-item flagged">
        <span>47562 with modifier 80 &mdash; Assistant Surgeon Fee (Out-of-Network) &nbsp; &#9888; <em>Assistant surgeon was employed by the HOPD but is not in the patient&rsquo;s insurance network. Balance bill of $2,400 issued for assistant surgeon not disclosed pre-operatively. Under the No Surprises Act, an assistant surgeon at an in-network facility cannot balance bill you or ask you to waive that protection. Dispute immediately.</em></span>
        <span>$2,400.00</span>
    </div>
    <div class="line-item">
        <span>00790 &mdash; Anesthesia (In-Network)</span>
        <span>$1,100.00</span>
    </div>
    <div class="line-item">
        <span>80053 &mdash; Comprehensive Metabolic Panel (Pre-op)</span>
        <span>$380.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$17,660.00</span>
    </div>
    <div class="line-total">
        <span>AFTER DUPLICATE SUPPLY FIX + BALANCE BILL REMOVAL + HOPD NEGOTIATION</span>
        <span>~$8,180.00</span>
    </div>
</div>

<p><strong>Dispute strategy for this bill:</strong></p>
<ul>
    <li><strong>Duplicate supply charge:</strong> Submit a written dispute identifying both A4550 line items and requesting removal of the second charge ($840). Reference the single procedure date and operative note.</li>
    <li><strong>Out-of-network assistant surgeon balance bill:</strong> Dispute citing the No Surprises Act. At an in-network facility, an assistant surgeon cannot balance bill you or ask you to sign a consent form. File with CMS if not resolved within 30 days.</li>
    <li><strong>HOPD facility fee:</strong> Request the hospital&rsquo;s standard facility fee schedule and ask whether the procedure could have been safely performed at an in-network ASC. Use this as leverage to negotiate a reduction on the HOPD premium.</li>
</ul>

<p>Want to know the Medicare rate for CPT 47562 (laparoscopic cholecystectomy)? <a href="/calculator">Use our free calculator</a> &mdash; it gives you instant Medicare benchmark data for any CPT code.</p>

<h2 id="statute-of-limitations">6. Illinois statute of limitations: the 10-year written contract rule</h2>

<p>Illinois has two very different time limits that can apply to medical debt &mdash; and the distinction matters enormously. We did not find a separate limit for medical debt.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Illinois SOL</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Unwritten contract (nothing signed)</td><td>5 years</td><td><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K13-205" target="_blank" rel="noopener">735 ILCS 5/13-205</a></td></tr>
        <tr><td>Written contract (signed financial agreement)</td><td>10 years</td><td><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K13-206" target="_blank" rel="noopener">735 ILCS 5/13-206</a>. A payment or new written promise can start a new 10 years.</td></tr>
        <tr><td>Consumer debt judgment entered in 2026 or later</td><td>15 years</td><td>Cannot be renewed (<a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K2-1602" target="_blank" rel="noopener">735 ILCS 5/2-1602</a>)</td></tr>
        <tr><td>Consumer debt judgment entered from 2020 through 2025</td><td>7 years</td><td>Can be renewed if the creditor files within 10 years of the judgment</td></tr>
    </tbody>
</table>

<p>Many hospitals ask you to sign a financial responsibility agreement at check-in. If you signed one, a collector may argue that the <strong>10-year written contract limit</strong> applies. That works against patients who ignore old debt.</p>

<div class="case-study">
    <h3>Important warning: Illinois&rsquo;s 10-year limit can work against debtors</h3>
    <p><strong>Situation:</strong> An uninsured Chicago patient received a $9,400 hospital bill in 2017 following elective knee surgery. She signed the standard patient financial responsibility agreement at admission. Overwhelmed by debt and unaware of her legal options, she did not respond to any billing or collections notices. In 2026 &mdash; 9 years after the date of service &mdash; a debt buyer filed a lawsuit against her for the original $9,400 plus interest, totaling $14,200.</p>
    <p><strong>Key issue:</strong> Because she signed a written financial responsibility agreement in 2017, the 10-year written contract limit can apply &mdash; not the 5-year limit. The lawsuit is still on time in 2026. She made no payments and never disputed the charges.</p>
    <p><strong>What she should have done:</strong> In 2017, her income was 280% FPL, so she could have asked for the state&rsquo;s uninsured discount. She could also have disputed the debt with the hospital or negotiated a settlement for a fraction of the balance. A payment on the debt could have started a new 10-year clock, so it pays to get advice first.</p>
    <p><strong>Lesson:</strong> Illinois&rsquo;s 10-year written contract limit means old hospital debt does not go away quickly. Address hospital bills early &mdash; apply for charity care, dispute errors, and negotiate settlements before debts age and accumulate interest.</p>
</div>

<h2 id="wage-garnishment">7. Wage garnishment protections in Illinois</h2>

<p>Illinois limits wage garnishment under <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-803" target="_blank" rel="noopener">735 ILCS 5/12-803</a>. After a court judgment, a creditor can take only the <strong>lesser</strong> of these two amounts each week:</p>

<ul>
    <li>15% of your <strong>gross</strong> wages</li>
    <li>The amount of your disposable earnings above 45 times the state or federal minimum wage, whichever wage is higher</li>
</ul>

<p>Illinois also protects some property. You can keep up to <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-1001" target="_blank" rel="noopener">$4,000 in personal property</a>, including money in the bank. For consumer debt judgments entered since 2020, the <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-1001.1" target="_blank" rel="noopener">first $1,000 in a bank account is protected automatically</a>. Since January 1, 2026, the <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-901" target="_blank" rel="noopener">home exemption</a> is $50,000 in equity for one owner. Interest on a consumer debt judgment of $25,000 or less is <a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K2-1303" target="_blank" rel="noopener">5% a year</a>.</p>

<p>A garnishment still requires a court judgment first. The best strategy is to address the bill directly through financial assistance or a dispute, well before a judgment is ever entered.</p>

<div class="key-takeaway">
    <strong>Facing a large Illinois hospital bill?</strong> <a href="/scan">Upload it to BillKarma</a> &mdash; we flag overcharges, identify CPT codes billed above Medicare rates, and generate an audit report you can take directly to the hospital patient financial services department when you submit your financial assistance application.
</div>

<div class="key-takeaway">
    <strong>Illinois hospital bill above Medicare rates?</strong> Use our <a href="/calculator">free calculator</a> to benchmark every CPT code on your bill and our <a href="/hospitals/">hospital directory</a> to see your facility&rsquo;s markup rate and charity care policy. You can attach a Medicare comparison report to your application or use it to negotiate what is left.
</div>

<h2 id="case-studies">8. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study 1: $31,000 inpatient bill eliminated under Illinois 200% FPL free care &mdash; Chicago</h3>
    <p><strong>Situation:</strong> A family of four in Chicago received a $31,000 inpatient hospital bill after the father underwent emergency gallbladder surgery. The family had no insurance at the time of service due to a recent job loss.</p>
    <p><strong>Patient profile:</strong> Family of 4, household income $61,000/year (approximately 189% of FPL for a family of four &mdash; below the 200% free care threshold).</p>
    <p><strong>Action:</strong> A hospital financial counselor screened the family during the post-discharge follow-up and found that their income fell below the 200% FPL limit for free care under the Hospital Uninsured Patient Discount Act. The family submitted the financial assistance application with proof of income within 30 days of discharge.</p>
    <p><strong>Result:</strong> The entire $31,000 bill was written off as charity care under 210 ILCS 89 and the hospital&rsquo;s own policy. The family owed $0.</p>
    <p><strong>Savings: $31,000.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 2: Insured patient&rsquo;s $8,200 balance cut to $2,460 &mdash; Springfield</h3>
    <p><strong>Situation:</strong> A single patient in Springfield received a $14,000 bill after outpatient surgery. She had insurance with a high deductible, leaving $8,200 in patient responsibility after insurance paid its share.</p>
    <p><strong>Patient profile:</strong> Single individual, income $52,000/year (approximately 332% of FPL in 2026). The state discount law did not cover her because she had insurance. But the hospital&rsquo;s own financial assistance policy included insured patients.</p>
    <p><strong>Action:</strong> The patient applied under the hospital&rsquo;s written financial assistance policy. Its sliding scale at her income level provided a 70% discount. Applied to the $8,200 patient responsibility balance, this reduced her liability to $2,460.</p>
    <p><strong>Result:</strong> Patient responsibility reduced from $8,200 to $2,460. Combined with a BillKarma-identified duplicate supply charge ($340 refunded), total savings on the $14,000 original bill exceeded $11,500.</p>
    <p><strong>Savings: $11,540.</strong></p>
</div>

<div class="case-study">
    <h3>Case study 3: Illinois 10-year limit &mdash; 2017 debt still collectible in 2026 &mdash; cautionary case</h3>
    <p><strong>Situation:</strong> An uninsured Rockford patient signed a standard patient financial responsibility agreement for a $9,400 surgical procedure in 2017. She never disputed the charges and ignored all bills and collections notices. In March 2026, a debt buyer filed a lawsuit seeking $14,200 (original principal plus 9 years of interest).</p>
    <p><strong>What happened:</strong> Because she signed a written contract, the 10-year Illinois limit applied. The lawsuit was filed in year 9 &mdash; within the limit. She could not use the time limit as a defense. The debt buyer obtained a judgment for $14,200.</p>
    <p><strong>What could have been done differently:</strong> In 2017, her household income of $72,000 (family of 4) was above the 200% free care limit but well below the 600% limit for the state&rsquo;s uninsured discount. She could have applied for that discount. She could also have disputed several billing errors in the original itemized bill. Instead, 9 years of inaction turned a disputable $9,400 bill into a $14,200 court judgment.</p>
    <p><strong>Lesson:</strong> Hospital bills do not expire quickly in Illinois. Act early: apply for charity care, dispute errors, and negotiate before the bill ages.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>What is the income limit for free charity care at Illinois hospitals?</h3>
        <p>Under the Hospital Uninsured Patient Discount Act (210 ILCS 89), most hospitals must give free medically necessary care to uninsured Illinois residents at or below 200% FPL &mdash; approximately $31,300 for a single person or $64,300 for a family of four in 2026. Uninsured patients up to 600% FPL ($93,900 single / $192,900 family of four) qualify for a discount. Rural and Critical Access hospitals use 125% and 300%. For-profit hospitals must comply too. If you have insurance, ask about the hospital&rsquo;s own policy.</p>
    </div>

    <div class="faq-item">
        <h3>Does Illinois allow wage garnishment for medical debt?</h3>
        <p>Yes, after a court judgment. Under 735 ILCS 5/12-803, a creditor can take the lesser of 15% of your gross weekly wages or the amount of your disposable earnings above 45 times the state or federal minimum wage, whichever wage is higher. The best protection is to apply for financial assistance or dispute the bill before it becomes a judgment.</p>
    </div>

    <div class="faq-item">
        <h3>What is Illinois&rsquo;s statute of limitations on medical debt?</h3>
        <p>Illinois gives 5 years for unwritten contracts and 10 years for written contracts. If you signed a financial responsibility form, the 10-year limit may apply. We did not find a separate limit for medical debt. Address hospital bills promptly through financial assistance or disputes rather than ignoring them; in Illinois, old debt can stay collectible for a long time.</p>
    </div>

    <div class="faq-item">
        <h3>How do I apply for charity care at an Illinois hospital?</h3>
        <p>Ask patient financial services for the financial assistance application. Hospitals must offer to screen uninsured patients under the Fair Patient Billing Act (210 ILCS 88). Submit your most recent tax return or pay stubs, household size documents, and proof that you live in Illinois. You have at least 90 days after discharge to apply for the uninsured discount. If a hospital does not follow the rules, contact the <a href="https://illinoisattorneygeneral.gov/consumer-protection/health-care/" target="_blank" rel="noopener">Illinois Attorney General&rsquo;s Health Care Bureau</a> at 1-877-305-5145.</p>
    </div>

    <div class="faq-item">
        <h3>What is the 600% FPL sliding scale for Illinois hospital charity care?</h3>
        <p>The Hospital Uninsured Patient Discount Act requires most hospitals to discount bills for uninsured residents with income up to 600% FPL. In 2026, that is approximately $93,900 for a single person or $192,900 for a family of four. You cannot be charged more than about 135% of what the care cost the hospital, and the hospital cannot collect more than 20% of your family income in 12 months unless you own large assets. Many hospitals offer more under their own policies.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000890K10" target="_blank" rel="noopener">210 ILCS 89/10: Hospital Uninsured Patient Discount Act, who qualifies</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000890K5" target="_blank" rel="noopener">210 ILCS 89/5: Definitions and discount formula</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000890K15" target="_blank" rel="noopener">210 ILCS 89/15: How to apply</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K16" target="_blank" rel="noopener">210 ILCS 88/16: Fair Patient Billing Act, screening</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K20" target="_blank" rel="noopener">210 ILCS 88/20: Bill information</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K27" target="_blank" rel="noopener">210 ILCS 88/27: Applications</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=021000880K30" target="_blank" rel="noopener">210 ILCS 88/30: Collection limits</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K13-205" target="_blank" rel="noopener">735 ILCS 5/13-205: Five-year limit</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K13-206" target="_blank" rel="noopener">735 ILCS 5/13-206: Ten-year limit</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K2-1602" target="_blank" rel="noopener">735 ILCS 5/2-1602: Consumer debt judgments</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-108" target="_blank" rel="noopener">735 ILCS 5/12-108: Judgment time limits</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-803" target="_blank" rel="noopener">735 ILCS 5/12-803: Wage garnishment limit</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-1001" target="_blank" rel="noopener">735 ILCS 5/12-1001: Personal property exemption</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-1001.1" target="_blank" rel="noopener">735 ILCS 5/12-1001.1: Automatic bank account protection</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K12-901" target="_blank" rel="noopener">735 ILCS 5/12-901: Home exemption</a></li>
    <li><a href="https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=073500050K2-1303" target="_blank" rel="noopener">735 ILCS 5/2-1303: Judgment interest</a></li>
    <li><a href="https://illinoisattorneygeneral.gov/consumer-protection/health-care/" target="_blank" rel="noopener">Illinois Attorney General: Health Care Bureau</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.irs.gov/charities-non-profits/charitable-organizations/requirements-for-501c3-hospitals-under-the-affordable-care-act-section-501r" target="_blank" rel="noopener">IRS: Requirements for 501(c)(3) Hospitals, Section 501(r)</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Federal Patient Rights</a></li>
    <li><a href="https://www.consumerfinance.gov/consumer-tools/debt-collection/" target="_blank" rel="noopener">CFPB: Debt Collection Resources and Rights</a></li>
</ul>
""",
})
