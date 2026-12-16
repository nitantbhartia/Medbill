"""Guide: Idaho Medical Billing Laws & Patient Rights."""

from guides import register, _embed

register("idaho-medical-billing", {
    "title": "Idaho Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Idaho's Patient Act makes hospitals bill on time before they can sue you. Learn your rights, charity care options, and how to dispute an Idaho hospital bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "How long does a hospital have to sue me for a medical debt in Idaho?",
            "a": "Idaho gives 5 years for a written contract under Idaho Code § 5-216, and 4 years for an unwritten one under § 5-217. The clock starts when the debt becomes due. We did not find a separate time limit for medical debt. A payment or a signed written acknowledgment can restart the clock, so talk to a lawyer before you pay part of an old bill.",
        },
        {
            "q": "Does Idaho have surprise billing protections?",
            "a": "Yes, through federal law. We did not find an Idaho statute that bans surprise bills. The federal No Surprises Act limits you to in-network cost-sharing for emergency care and for most out-of-network care at in-network facilities. File complaints at cms.gov/nosurprises or call 1-800-985-3059.",
        },
        {
            "q": "When did Idaho expand Medicaid?",
            "a": "Idaho voters approved Medicaid expansion through Proposition 2 in November 2018, and expansion took effect January 1, 2020. Idaho Medicaid now covers adults up to 138% of the federal poverty level — approximately $20,783 for a single person in 2026. Apply through the Idaho Department of Health and Welfare at healthandwelfare.idaho.gov or call 1-877-456-1233.",
        },
        {
            "q": "Does Idaho require hospitals to provide charity care?",
            "a": "We did not find an Idaho law that makes hospitals give free care at a set income level. Nonprofit hospitals must have a written financial assistance policy under federal 501(r) rules. Each hospital sets its own income limits. Always ask for the hospital's Financial Assistance Policy before paying.",
        },
        {
            "q": "How much can a creditor garnish from my paycheck in Idaho?",
            "a": "Under Idaho Code § 11-207, a creditor with a court judgment can take the lesser of 25% of your weekly disposable earnings or the amount above 30 times the federal minimum wage. At $7.25 an hour, that means $217.50 a week is protected. The Idaho Patient Act also makes health care providers meet billing deadlines before they can garnish wages at all. If you are facing garnishment, contact Idaho Legal Aid at idaholegalaid.org for free assistance.",
        },
    ],
    "body": f"""
<p class="lead">Despite Medicaid expansion in 2020, roughly 12% of Idahoans remain uninsured &mdash; among the higher rates in the western US. Federal law is the main shield against surprise bills. But the Idaho Patient Act gives you strong rights before a provider can sue you or report your debt. Here&rsquo;s what every Idaho patient needs to know to protect themselves from inflated medical bills.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#surprise-billing">Surprise billing: federal protections that apply in Idaho</a></li>
        <li><a href="#charity-care">Charity care and financial assistance in Idaho</a></li>
        <li><a href="#real-bill">Annotated Idaho hospital bill</a></li>
        <li><a href="#major-hospitals">Idaho hospital prices and financial help</a></li>
        <li><a href="#medicaid">Idaho Medicaid expansion (Prop 2)</a></li>
        <li><a href="#complaints">How to file a complaint in Idaho</a></li>
        <li><a href="#sol">Idaho Patient Act, time limits and debt collection</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="surprise-billing">1. Surprise billing: federal protections that apply in Idaho</h2>

<p>We did not find an Idaho statute that bans surprise bills, including in the state&rsquo;s <a href="https://legislature.idaho.gov/statutesrules/idstat/Title41/T41CH39/" target="_blank" rel="noopener">managed care law</a>. The federal No Surprises Act (NSA), effective January 1, 2022, is the primary protection for Idaho patients with private insurance:</p>

<ul>
    <li><strong>Emergency care</strong>: Out-of-network providers cannot balance bill you for emergency services. Your cost-sharing is limited to your in-network amount, regardless of where you receive emergency care.</li>
    <li><strong>Non-emergency care at in-network facilities</strong>: Most out-of-network providers cannot balance bill you without advance written notice and your signed consent. Providers such as anesthesiologists, radiologists and assistant surgeons cannot ask you to sign away this protection.</li>
    <li><strong>Good Faith Estimates</strong>: Uninsured or self-pay patients must receive a written cost estimate before scheduled services. If the final bill is more than $400 above the estimate, you can dispute it through the Patient-Provider Dispute Resolution process.</li>
    <li><strong>Self-funded employer plans</strong>: Also covered by the federal NSA.</li>
</ul>

<p>File NSA complaints with CMS at cms.gov/nosurprises or call 1-800-985-3059. For state-regulated insurance, the <a href="https://doi.idaho.gov/consumers/health-insurance/" target="_blank" rel="noopener">Idaho Department of Insurance</a> handles complaints.</p>

<div class="key-takeaway">
    <strong>Got a surprise bill from an Idaho hospital?</strong> <a href="/scan">Upload it to BillKarma</a> &mdash; we flag balance billing violations, duplicate charges, and line items priced far above Medicare rates.
</div>

<h2 id="charity-care">2. Charity care and financial assistance in Idaho</h2>

<p>We did not find an Idaho law that sets a free care income limit for hospitals. Under federal 501(r) rules, each nonprofit hospital must have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a> and publicize it. You have at least <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days from the first bill</a> after discharge to apply. The largest Idaho health systems &mdash; St. Luke&rsquo;s Health System and St. Alphonsus Regional Medical Center (Trinity Health) &mdash; both operate financial assistance programs, though their thresholds and sliding scale percentages differ. The table shows typical ranges, not legal minimums.</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single Person (2026)</th><th>Family of Four (2026)</th><th>Typical Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 100% FPL</td><td>Under $15,060</td><td>Under $31,200</td><td>100% (free care) at most nonprofits</td></tr>
        <tr><td>100&ndash;200% FPL</td><td>$15,060&ndash;$30,120</td><td>$31,200&ndash;$62,400</td><td>100% at St. Luke&rsquo;s and St. Alphonsus</td></tr>
        <tr><td>200&ndash;300% FPL</td><td>$30,120&ndash;$45,180</td><td>$62,400&ndash;$93,600</td><td>40&ndash;65% discount (varies by hospital)</td></tr>
        <tr><td>300&ndash;400% FPL</td><td>$45,180&ndash;$60,240</td><td>$93,600&ndash;$124,800</td><td>20&ndash;40% discount (varies by hospital)</td></tr>
        <tr><td>Over 400% FPL</td><td>Over $60,240</td><td>Over $124,800</td><td>Negotiate directly; payment plans available</td></tr>
    </tbody>
</table>

<p><strong>How to apply:</strong> Contact the hospital billing or financial counseling department before paying anything. Ask specifically for the &ldquo;Financial Assistance Application&rdquo; or &ldquo;Charity Care Application.&rdquo; You will typically need two recent pay stubs or your most recent federal tax return, plus proof of Idaho residency. Most Idaho nonprofit hospitals process applications within 10&ndash;21 business days.</p>

<h2 id="real-bill">3. Annotated Idaho hospital bill</h2>

<p>Here&rsquo;s a sample ER bill from a Boise-area hospital for a patient treated for a laceration. The patient was uninsured and self-pay.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; St. Luke&rsquo;s Boise Medical Center &mdash; Date of Service: 02/06/2026</div>
    <div class="line-item">
        <span>99282 &mdash; Emergency Department Level 2 visit (facility)</span>
        <span>$1,840</span>
    </div>
    <div class="line-item">
        <span>12002 &mdash; Simple laceration repair, 2.6&ndash;7.5 cm</span>
        <span>$980</span>
    </div>
    <div class="line-item flagged">
        <span>A6216 &mdash; Gauze bandage &nbsp; &#9888; <em>Charged $124; Medicare allowable $0.43 &mdash; markup 288×</em></span>
        <span>$124</span>
    </div>
    <div class="line-item flagged">
        <span>J2001 &mdash; Lidocaine injection &nbsp; &#9888; <em>Charged $380; Medicare allowable $3.20 &mdash; markup 119×</em></span>
        <span>$380</span>
    </div>
    <div class="line-item error">
        <span>99282 &mdash; Emergency Department Level 2 (duplicate charge) &nbsp; &#10060; <em>Billed twice &mdash; same date, same code</em></span>
        <span>$1,840</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$5,164</span>
    </div>
</div>

<p>This self-pay bill has a duplicate ER charge and two severely inflated supply/medication charges. Disputing the duplicate and requesting a self-pay discount on the inflated line items could reduce the bill by $2,500&ndash;$3,000. As an uninsured patient, you&rsquo;re also entitled to a Good Faith Estimate for any future scheduled services.</p>

{_embed(mode="markup", title="Is your Idaho hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="major-hospitals">4. Idaho hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<div class="key-takeaway">
    <strong>Comparing Idaho hospitals?</strong> Use our <a href="/hospitals/">hospital directory</a> to see billing transparency grades, markup multiples, and charity care thresholds for all 58 Idaho hospitals before scheduling a procedure.
</div>

<h2 id="medicaid">5. Idaho Medicaid expansion (Prop 2)</h2>

<p>Idaho voters passed Proposition 2 in November 2018, approving ACA Medicaid expansion. It is now in <a href="https://legislature.idaho.gov/statutesrules/idstat/Title56/T56CH2/SECT56-267/" target="_blank" rel="noopener">Idaho Code &sect; 56-267</a>. The program took effect January 1, 2020, and has covered approximately 90,000 additional Idahoans. Idaho Medicaid now covers adults aged 19&ndash;64 with incomes up to 138% FPL.</p>

<p>In 2026, 138% FPL is approximately:</p>
<ul>
    <li>$20,783 for a single person</li>
    <li>$28,208 for a family of two</li>
    <li>$35,633 for a family of three</li>
    <li>$43,056 for a family of four</li>
</ul>

<p>Apply through the Idaho Department of Health and Welfare at healthandwelfare.idaho.gov or call 1-877-456-1233. If you qualify for Medicaid, it can cover care going forward &mdash; and in some cases retroactively for up to 3 months prior to your application date. If you apply on or after January 1, 2027, <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">federal law</a> cuts this to 1 month for adults covered by the Medicaid expansion and 2 months for most others.</p>

<h2 id="complaints">6. How to file a complaint in Idaho</h2>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing (federal NSA)</td><td>CMS / HHS</td><td>cms.gov/nosurprises &mdash; 1-800-985-3059</td></tr>
        <tr><td>Insurance claim denial (state-regulated)</td><td>Idaho Department of Insurance</td><td>doi.idaho.gov &mdash; 1-800-721-3272</td></tr>
        <tr><td>Medicaid billing errors</td><td>Idaho IDHW / Medicaid</td><td>healthandwelfare.idaho.gov</td></tr>
        <tr><td>Hospital billing fraud</td><td>HHS OIG</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
        <tr><td>Debt collection harassment</td><td>Idaho AG / CFPB</td><td>ag.idaho.gov &mdash; consumerfinance.gov/complaint</td></tr>
    </tbody>
</table>

<p>When filing any complaint, include your itemized bill, EOB (if applicable), and a written timeline of events.</p>

<h2 id="sol">7. Idaho Patient Act, time limits and debt collection</h2>

<h3>What a provider must do before it sues you</h3>

<p>The <a href="https://legislature.idaho.gov/statutesrules/idstat/Title48/T48CH3/SECT48-304/" target="_blank" rel="noopener">Idaho Patient Act (Idaho Code &sect; 48-304)</a> applies to hospitals, doctors and other providers. Before they can sue you, garnish your wages, put a lien on your property or report you to a credit bureau, they must:</p>

<ul>
    <li>Send the charges to your insurer within <strong>45 days</strong> of your care. If they have no insurer on file for you, they must send them to you.</li>
    <li>Make sure you get a free summary of services from the hospital or clinic within <strong>60 days</strong>. Some facilities are exempt.</li>
    <li>Send you a free final notice.</li>
    <li>Charge no interest or fees until at least <strong>60 days</strong> after you get the final notice or the summary, whichever comes later.</li>
    <li>Wait at least <strong>90 days</strong> after that notice, and until insurance appeals and good faith disputes are finished. Credit reporting can start after 45 days with a warning, but then the provider gives up the right to sue.</li>
</ul>

<p>A provider that misses the first deadlines gets <a href="https://legislature.idaho.gov/statutesrules/idstat/Title48/T48CH3/SECT48-306/" target="_blank" rel="noopener">some extra time</a> under the law. If it breaks the rules, you can recover <a href="https://legislature.idaho.gov/statutesrules/idstat/Title48/T48CH3/SECT48-311/" target="_blank" rel="noopener">your actual damages or $1,000, whichever is greater</a>, and you do not owe its collection costs or attorney&rsquo;s fees.</p>

<h3>Time limits</h3>

<p>The time limit to sue on a written contract in Idaho is <strong>5 years</strong> under <a href="https://legislature.idaho.gov/statutesrules/idstat/title5/t5ch2/sect5-216/" target="_blank" rel="noopener">Idaho Code &sect; 5-216</a>. It is <strong>4 years</strong> for an unwritten contract under <a href="https://legislature.idaho.gov/statutesrules/idstat/title5/t5ch2/sect5-217/" target="_blank" rel="noopener">&sect; 5-217</a>. The clock generally starts when the debt first became due. We did not find a separate limit for medical debt. After the limit passes, you can raise it as a defense if you are sued.</p>

<p><strong>Key considerations:</strong></p>
<ul>
    <li>A payment on an old debt <a href="https://legislature.idaho.gov/statutesrules/idstat/title5/t5ch2/sect5-238/" target="_blank" rel="noopener">can restart the clock</a> in Idaho. So can a written acknowledgment that you sign.</li>
    <li>Wage garnishment is capped at the <a href="https://legislature.idaho.gov/statutesrules/idstat/title11/t11ch2/sect11-207/" target="_blank" rel="noopener">lesser of 25% of weekly disposable earnings or the amount above 30 times the federal minimum wage</a>.</li>
    <li>Hospitals must obtain a court judgment before garnishing wages.</li>
    <li>Idaho Legal Aid at idaholegalaid.org provides free legal assistance to income-qualifying residents.</li>
</ul>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Boise self-pay patient eliminates duplicate ER charge</h3>
    <p>An uninsured Boise resident received a $5,164 ER bill after being treated for a laceration. Reviewing the itemized bill with BillKarma, the patient identified a duplicate Level 2 ER facility charge ($1,840) and extreme markups on lidocaine and gauze bandages. The patient submitted a written dispute to the St. Luke&rsquo;s billing department, attaching the itemized bill with the duplicate line item circled.</p>
    <p>The hospital confirmed the billing error and issued a corrected statement. The patient also applied for charity care (income at 165% FPL) and received 100% forgiveness of the remaining balance. <strong>Total savings: $5,164.</strong></p>
</div>

<div class="case-study">
    <h3>Idaho Falls family qualifies for Medicaid after hospitalization</h3>
    <p>An Idaho Falls family of four with income of $41,000/year (approximately 132% FPL) received a $22,000 hospital bill after a parent required emergency gallbladder surgery. They had been uninsured. After consulting with an Idaho IDHW caseworker, they learned they qualified for Medicaid expansion under Prop 2.</p>
    <p>Idaho Medicaid was approved retroactively for 3 months, covering the hospitalization in full. <strong>Total bill covered: $22,000.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long does a hospital have to sue me for a medical debt in Idaho?</h3>
        <p>Idaho gives 5 years for a written contract (Idaho Code &sect; 5-216) and 4 years for an unwritten one (&sect; 5-217). We did not find a separate time limit for medical debt. A payment or signed written acknowledgment can restart the clock, so consult Idaho Legal Aid before acting on old debts. The Idaho Patient Act also sets billing deadlines a provider must meet before it can sue.</p>
    </div>
    <div class="faq-item">
        <h3>Does Idaho have surprise billing protections?</h3>
        <p>Yes, through federal law. We did not find an Idaho statute that bans surprise bills. The federal No Surprises Act limits you to in-network cost-sharing for emergency care and most out-of-network care at in-network facilities. File complaints at cms.gov/nosurprises or 1-800-985-3059.</p>
    </div>
    <div class="faq-item">
        <h3>When did Idaho expand Medicaid?</h3>
        <p>Idaho voters approved Medicaid expansion (Proposition 2) in 2018, and it took effect January 1, 2020. Idaho Medicaid now covers adults up to 138% FPL &mdash; approximately $20,783 for a single person in 2026. Apply at healthandwelfare.idaho.gov or call 1-877-456-1233.</p>
    </div>
    <div class="faq-item">
        <h3>Does Idaho require hospitals to provide charity care?</h3>
        <p>We did not find an Idaho law that makes hospitals give free care at a set income level. Nonprofit hospitals must have a written financial assistance policy under federal 501(r) rules, and each one sets its own income limits. Always ask for the hospital&rsquo;s Financial Assistance Policy before paying anything.</p>
    </div>
    <div class="faq-item">
        <h3>How much can a creditor garnish from my paycheck in Idaho?</h3>
        <p>Under Idaho Code &sect; 11-207, the lesser of 25% of your weekly disposable earnings or the amount above 30 times the federal minimum wage ($217.50 a week at $7.25 an hour). A provider must meet the Idaho Patient Act deadlines, sue you and win a judgment first. Contact Idaho Legal Aid at idaholegalaid.org for free help if facing garnishment.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/Title48/T48CH3/SECT48-304/" target="_blank" rel="noopener">Idaho Code &sect; 48-304: Idaho Patient Act, rules before collection</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/Title48/T48CH3/SECT48-306/" target="_blank" rel="noopener">Idaho Code &sect; 48-306: Extra time for late billers</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/Title48/T48CH3/SECT48-311/" target="_blank" rel="noopener">Idaho Code &sect; 48-311: Penalties</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/title5/t5ch2/sect5-216/" target="_blank" rel="noopener">Idaho Code &sect; 5-216: Written contracts, 5 years</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/title5/t5ch2/sect5-217/" target="_blank" rel="noopener">Idaho Code &sect; 5-217: Unwritten contracts, 4 years</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/title5/t5ch2/sect5-238/" target="_blank" rel="noopener">Idaho Code &sect; 5-238: Payments and acknowledgments</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/title11/t11ch2/sect11-207/" target="_blank" rel="noopener">Idaho Code &sect; 11-207: Garnishment limit</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/Title56/T56CH2/SECT56-267/" target="_blank" rel="noopener">Idaho Code &sect; 56-267: Medicaid expansion</a></li>
    <li><a href="https://legislature.idaho.gov/statutesrules/idstat/Title41/T41CH39/" target="_blank" rel="noopener">Idaho Code Title 41, Chapter 39: Managed care</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">KFF: State Medicaid expansion decisions</a></li>
    <li><a href="https://healthandwelfare.idaho.gov/services-programs/medicaid-health" target="_blank" rel="noopener">Idaho Department of Health and Welfare: Medicaid and Health</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Federal Surprise Billing Protections</a></li>
    <li><a href="https://doi.idaho.gov/consumers/health-insurance/" target="_blank" rel="noopener">Idaho Department of Insurance: Health Insurance Consumer Assistance</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
    <li><a href="https://www.cms.gov/priorities/key-initiatives/hospital-price-transparency" target="_blank" rel="noopener">CMS: Hospital Price Transparency</a></li>
</ul>
""",
})
