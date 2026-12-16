"""Guide: Hawaii Medical Billing Laws & Patient Rights."""

from guides import register, _embed

register("hawaii-medical-billing", {
    "title": "Hawaii Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Hawaii requires most employers to offer health insurance. Learn your surprise billing rights, garnishment limits, and how to dispute Hawaii medical bills.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "How long does a hospital have to sue me for a medical debt in Hawaii?",
            "a": "Hawaii gives creditors 6 years to sue on a contract debt, including most hospital bills, under HRS § 657-1. The clock starts when the right to sue arises, usually when the bill goes unpaid. We did not find a separate time limit for medical debt. A payment or written acknowledgment may restart the clock, so get legal advice before you pay an old bill.",
        },
        {
            "q": "Does Hawaii have surprise billing protections?",
            "a": "Yes, mainly through federal law. The No Surprises Act limits you to in-network cost-sharing for emergency care and for most out-of-network care at in-network facilities. We did not find a Hawaii statute that bans out-of-network balance billing. Hawaii law does give you the right to appeal a health plan's denial and ask for an outside review under HRS Chapter 432E. Call the federal No Surprises Help Desk at 1-800-985-3059, or contact the Hawaii Insurance Division at cca.hawaii.gov/ins.",
        },
        {
            "q": "What is the Hawaii Prepaid Health Care Act?",
            "a": "The Hawaii Prepaid Health Care Act (PHCA), enacted in 1974, requires most employers to provide health insurance to employees who work 20 or more hours per week. This makes Hawaii's employer health coverage mandate one of the oldest in the nation and is a primary reason Hawaii has among the highest insured rates in the US at over 97%. The law is administered by the Hawaii Department of Labor and Industrial Relations.",
        },
        {
            "q": "Does Hawaii have Medicaid expansion?",
            "a": "Yes. Hawaii's Medicaid program is called Med-QUEST and covers adults up to 138% of the federal poverty level. In 2026, that is approximately $20,783 for a single person. Hawaii also uses a waiver program (QUEST Integration) that combines Medicaid and CHIP into a single managed care program. Apply at mybenefits.hawaii.gov or call 1-800-316-8005.",
        },
        {
            "q": "How much can a creditor garnish from my paycheck in Hawaii?",
            "a": "Hawaii uses a sliding scale under HRS § 652-1. A creditor can take 5% of the first $100 of monthly wages, 10% of the next $100, and 20% of everything above $200, after the withholding required by law. On $3,000 a month, that is $575. The federal cap also applies: the lesser of 25% of disposable earnings or the amount above 30 times the federal minimum wage per week. A creditor must first sue you and win a judgment.",
        },
    ],
    "body": f"""
<p class="lead">The state&rsquo;s 1974 Prepaid Health Care Act employer mandate and a 97%+ insured rate create a healthcare market fundamentally different from most states. Federal law protects Hawaii patients from most surprise bills, and state law limits how much of your pay a creditor can take. Here&rsquo;s what every Hawaii patient needs to know.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#phca">Hawaii Prepaid Health Care Act: employer mandate explained</a></li>
        <li><a href="#surprise-billing">Surprise billing protections in Hawaii</a></li>
        <li><a href="#charity-care">Charity care: who qualifies and how to apply</a></li>
        <li><a href="#real-bill">Annotated Hawaii hospital bill</a></li>
        <li><a href="#major-hospitals">Hawaii hospital prices and financial help</a></li>
        <li><a href="#complaints">How to file a complaint in Hawaii</a></li>
        <li><a href="#garnishment">Wage garnishment and debt collection rules</a></li>
        <li><a href="#case-studies">Case studies</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="phca">1. Hawaii Prepaid Health Care Act: employer mandate explained</h2>

<p>The <a href="https://labor.hawaii.gov/dcd/home/about-phc/" target="_blank" rel="noopener">Hawaii Prepaid Health Care Act (PHCA)</a>, enacted in 1974, is one of the most consequential healthcare laws in any US state. It requires employers to provide health insurance to employees who work at least 20 hours a week. Coverage starts after four weeks in a row of work. You must also earn at least 86.67 times the state minimum hourly wage each month. Key provisions include:</p>

<ul>
    <li><strong>Employer contribution</strong>: Employers must pay <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol07_Ch0346-0398/HRS0393/HRS_0393-0013.htm" target="_blank" rel="noopener">at least half of the premium</a>. Your share cannot be more than 1.5% of your wages.</li>
    <li><strong>Coverage scope</strong>: Plans must include <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol07_Ch0346-0398/HRS0393/HRS_0393-0007.htm" target="_blank" rel="noopener">hospital, surgical, medical and diagnostic benefits</a>.</li>
    <li><strong>Broad applicability</strong>: The law covers most private employers. It does <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol07_Ch0346-0398/HRS0393/HRS_0393-0003.htm" target="_blank" rel="noopener">not cover federal, state or local government jobs</a>.</li>
    <li><strong>Result</strong>: Hawaii consistently maintains an insured rate above 97% &mdash; the highest in the nation &mdash; and this broad coverage keeps negotiated rates and actual charges lower relative to other states.</li>
</ul>

<div class="key-takeaway">
    <strong>Working in Hawaii and not offered health insurance?</strong> If you work 20+ hours per week, your employer may be violating the Hawaii PHCA. File a complaint with the Hawaii DLIR at labor.hawaii.gov.
</div>

<h2 id="surprise-billing">2. Surprise billing protections in Hawaii</h2>

<p>We did not find a Hawaii statute that bans out-of-network balance billing. State lawmakers have <a href="https://data.capitol.hawaii.gov/sessions/session2020/Bills/SB2278_HD1_.HTM" target="_blank" rel="noopener">considered bills</a> to add one. Your main protection is the federal No Surprises Act, in effect since January 2022:</p>

<ul>
    <li><strong>Emergency services</strong>: You pay only your in-network cost-sharing, even if the provider or hospital is out-of-network. Ground ambulances are not covered by this rule.</li>
    <li><strong>Non-emergency care at in-network facilities</strong>: Most out-of-network providers cannot balance bill you. Anesthesiologists, radiologists and assistant surgeons cannot ask you to sign away this protection.</li>
    <li><strong>Good Faith Estimates</strong>: Uninsured patients must receive written cost estimates before scheduled services. Disputes for bills exceeding the estimate by $400+ go through the federal Patient-Provider Dispute Resolution process.</li>
    <li><strong>In-network providers</strong>: Hawaii law requires health plan contracts to <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol09_Ch0431-0435H/HRS0431/HRS_0431-0026-0104.htm" target="_blank" rel="noopener">bar in-network providers from balance billing you</a> for covered services.</li>
    <li><strong>Appeals</strong>: If your plan denies a claim, <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol09_Ch0431-0435H/HRS0432E/HRS_0432E-.htm" target="_blank" rel="noopener">HRS Chapter 432E</a>, the Patients&rsquo; Bill of Rights and Responsibilities Act, lets you appeal and then ask for an outside review.</li>
</ul>

<p>For surprise bills, call the No Surprises Help Desk at 1-800-985-3059. For help with a state-regulated health plan, contact the Hawaii Insurance Division at cca.hawaii.gov/ins or 1-808-586-2790.</p>

<h2 id="charity-care">3. Charity care: who qualifies and how to apply</h2>

<p>We did not find a Hawaii statute that sets a free care income limit for hospitals. Under federal 501(r) rules, each nonprofit hospital must have a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a> and publicize it. Each hospital sets its own income limits. The Queen&rsquo;s Health Systems and Hawaii Pacific Health both operate financial assistance programs. The table shows typical ranges, not legal minimums.</p>

<table>
    <thead>
        <tr><th>Income Level (% FPL)</th><th>Single Person (2026)</th><th>Family of Four (2026)</th><th>Typical Discount</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 100% FPL</td><td>Under $15,060</td><td>Under $31,200</td><td>100% (free care)</td></tr>
        <tr><td>100&ndash;200% FPL</td><td>$15,060&ndash;$30,120</td><td>$31,200&ndash;$62,400</td><td>100% at most nonprofits</td></tr>
        <tr><td>200&ndash;300% FPL</td><td>$30,120&ndash;$45,180</td><td>$62,400&ndash;$93,600</td><td>40&ndash;70% discount (varies)</td></tr>
        <tr><td>300&ndash;400% FPL</td><td>$45,180&ndash;$60,240</td><td>$93,600&ndash;$124,800</td><td>20&ndash;40% discount (varies)</td></tr>
        <tr><td>Over 400% FPL</td><td>Over $60,240</td><td>Over $124,800</td><td>Negotiate directly; payment plans available</td></tr>
    </tbody>
</table>

<p><strong>How to apply:</strong> Contact the hospital&rsquo;s financial counseling or patient accounts department. Ask for their &ldquo;Financial Assistance Application.&rdquo; You will need proof of income (two recent pay stubs or most recent tax return) and proof of Hawaii residency. Apply before making any payments. Nonprofit hospitals must accept applications for at least <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">240 days after the first bill</a> that follows your discharge, and must pause extraordinary collection while they review a complete application.</p>

<h2 id="real-bill">4. Annotated Hawaii hospital bill</h2>

<p>Here&rsquo;s a sample outpatient surgery bill from a Honolulu hospital for a patient with employer-sponsored insurance who received a bill from an out-of-network assistant surgeon.</p>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; The Queen&rsquo;s Medical Center &mdash; Honolulu &mdash; Date of Service: 03/01/2026</div>
    <div class="line-item">
        <span>27447 &mdash; Total knee replacement (facility fee)</span>
        <span>$28,400</span>
    </div>
    <div class="line-item">
        <span>00400 &mdash; Anesthesia, upper extremity (in-network)</span>
        <span>$3,200</span>
    </div>
    <div class="line-item flagged">
        <span>Assistant surgeon fee (out-of-network) &nbsp; &#9888; <em>Potential balance bill &mdash; out-of-network assistant surgeon at in-network facility; the federal No Surprises Act may apply</em></span>
        <span>$4,100</span>
    </div>
    <div class="line-item flagged">
        <span>J0696 &mdash; Cefazolin injection (per dose) &nbsp; &#9888; <em>Charged $520; Medicare allowable $8.40 &mdash; markup 62×</em></span>
        <span>$520</span>
    </div>
    <div class="line-item error">
        <span>27447 &mdash; Total knee replacement (duplicate facility fee) &nbsp; &#10060; <em>Billed twice &mdash; same date, same CPT code</em></span>
        <span>$28,400</span>
    </div>
    <div class="line-total">
        <span>TOTAL CHARGED</span>
        <span>$64,620</span>
    </div>
</div>

<p>This bill has three issues: a possible No Surprises Act violation by the out-of-network assistant surgeon, a 62&times; markup on a common antibiotic injection, and a duplicate facility fee. Resolving all three could eliminate $30,000&ndash;$33,000 from this bill.</p>

{_embed(mode="markup", title="Is your Hawaii hospital charge too high?", subtitle="Enter a CPT code and the amount charged to compare against Medicare rates.", height="420")}

<h2 id="major-hospitals">5. Hawaii hospital prices and financial help</h2>

<p>Prices and financial help rules differ from one hospital to the next. Look up your hospital in our <a href="/hospitals/">hospital directory</a>, and ask its billing office for the current financial assistance policy before you pay.</p>

<div class="key-takeaway">
    <strong>Choosing a Hawaii hospital?</strong> Check our <a href="/hospitals/">hospital directory</a> for billing transparency grades, markup levels, and charity care availability for every Hawaii hospital, broken out by island.
</div>

<h2 id="complaints">6. How to file a complaint in Hawaii</h2>

<table>
    <thead>
        <tr><th>Issue Type</th><th>Agency</th><th>Contact</th></tr>
    </thead>
    <tbody>
        <tr><td>Surprise billing / balance billing</td><td>No Surprises Help Desk (federal)</td><td>cms.gov/nosurprises &mdash; 1-800-985-3059</td></tr>
        <tr><td>Insurance claim denial</td><td>Hawaii Insurance Division</td><td>File online at cca.hawaii.gov/ins</td></tr>
        <tr><td>PHCA employer violation</td><td>Hawaii DLIR</td><td>labor.hawaii.gov</td></tr>
        <tr><td>Medicaid billing errors</td><td>Hawaii Med-QUEST / DHS</td><td>medquest.hawaii.gov</td></tr>
        <tr><td>Hospital billing fraud</td><td>HHS OIG</td><td>oig.hhs.gov/fraud/report-fraud</td></tr>
    </tbody>
</table>

<p>Include your itemized bill, insurance EOB, and a written timeline of events with any complaint.</p>

<h2 id="garnishment">7. Wage garnishment and debt collection rules</h2>

<p>Hawaii uses a sliding scale for wage garnishment. Under <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0652/HRS_0652-0001.htm" target="_blank" rel="noopener">HRS &sect; 652-1</a>, a creditor with a court judgment can take these shares of your monthly wages, after the withholding required by law:</p>

<ul>
    <li><strong>5%</strong> of the first $100</li>
    <li><strong>10%</strong> of the next $100</li>
    <li><strong>20%</strong> of everything above $200</li>
</ul>

<p>On $3,000 a month, that is $5 + $10 + $560 = <strong>$575</strong>, or about 19%. The <a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">federal cap</a> also applies: the lesser of 25% of disposable earnings or the amount above 30 times the federal minimum wage per week. If the two limits differ, the lower one protects you.</p>

<p>A hospital must sue you and win a judgment before any wages can be withheld. Hawaii also protects some property from creditors. <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0651/HRS_0651-0124.htm" target="_blank" rel="noopener">Most pensions and retirement accounts</a> are exempt, and so are <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0651/HRS_0651-0121.htm" target="_blank" rel="noopener">some household goods and tools</a>. The <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0651/HRS_0651-0092.htm" target="_blank" rel="noopener">home exemption</a> is $30,000 in equity for the head of a family or a person 65 or older, and $20,000 for others.</p>

<p>The time limit to sue on a contract debt is <strong>6 years</strong> under <a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0657/HRS_0657-0001.htm" target="_blank" rel="noopener">HRS &sect; 657-1</a>. We did not find a separate limit for medical debt.</p>

<h2 id="case-studies">8. Case studies</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Honolulu patient challenges OON assistant surgeon balance bill</h3>
    <p>A patient who underwent a scheduled knee replacement at an in-network Honolulu hospital received a $4,100 balance bill from an out-of-network assistant surgeon. The patient had not been informed in advance that the assistant surgeon was out-of-network and had not signed a consent form. Under the federal No Surprises Act, this was prohibited.</p>
    <p>The patient filed a complaint with the No Surprises Help Desk. The assistant surgeon&rsquo;s group then reprocessed the claim at the in-network rate. <strong>Total savings: $3,750.</strong></p>
</div>

<div class="case-study">
    <h3>Maui uninsured patient qualifies for Hawaii Pacific Health assistance</h3>
    <p>An uninsured Maui resident earning $27,000/year (approximately 179% FPL) was hospitalized for four days at Maui Memorial Medical Center after an appendectomy. The patient received a $42,000 itemized bill. After applying for the HHSC financial assistance program with two months of pay stubs and a recent bank statement, the application was reviewed under the state-operated hospital&rsquo;s charity care policy.</p>
    <p>The patient&rsquo;s income fell under 200% FPL, qualifying for full charity care. Application was approved in 16 days. <strong>Total bill eliminated: $42,000.</strong></p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long does a hospital have to sue me for a medical debt in Hawaii?</h3>
        <p>Usually 6 years, under HRS &sect; 657-1. The clock starts when the right to sue arises, often when the bill goes unpaid. We did not find a separate time limit for medical debt. A payment or written acknowledgment may restart the clock, so check the date and get legal advice before you pay an old bill.</p>
    </div>
    <div class="faq-item">
        <h3>Does Hawaii have surprise billing protections?</h3>
        <p>Yes, mainly through federal law. The No Surprises Act limits you to in-network cost-sharing for emergency care and most out-of-network care at in-network facilities. We did not find a Hawaii statute that bans out-of-network balance billing. HRS Chapter 432E does let you appeal a health plan&rsquo;s denial and ask for an outside review. Call the No Surprises Help Desk at 1-800-985-3059.</p>
    </div>
    <div class="faq-item">
        <h3>What is the Hawaii Prepaid Health Care Act?</h3>
        <p>The Hawaii PHCA (1974) requires most employers to provide health insurance to employees working 20+ hours per week, with employers paying at least 50% of premiums. This law is the primary reason Hawaii has an insured rate of over 97% &mdash; the highest in the nation.</p>
    </div>
    <div class="faq-item">
        <h3>Does Hawaii have Medicaid expansion?</h3>
        <p>Yes. Hawaii&rsquo;s Med-QUEST program covers adults up to 138% FPL &mdash; approximately $20,783 for a single person in 2026. Apply at mybenefits.hawaii.gov or call 1-800-316-8005. Hawaii also uses a combined QUEST Integration waiver covering both Medicaid and CHIP populations.</p>
    </div>
    <div class="faq-item">
        <h3>How much can a creditor garnish from my paycheck in Hawaii?</h3>
        <p>Under HRS &sect; 652-1, a creditor can take 5% of the first $100 of monthly wages, 10% of the next $100, and 20% of everything above $200. On $3,000 a month, that is $575. The federal cap also applies. A creditor must first obtain a court judgment.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0657/HRS_0657-0001.htm" target="_blank" rel="noopener">HRS &sect; 657-1: Time limit for contract debts</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0652/HRS_0652-0001.htm" target="_blank" rel="noopener">HRS &sect; 652-1: Garnishment of wages</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0651/HRS_0651-0092.htm" target="_blank" rel="noopener">HRS &sect; 651-92: Home exemption</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0651/HRS_0651-0124.htm" target="_blank" rel="noopener">HRS &sect; 651-124: Pension exemption</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol13_Ch0601-0676/HRS0651/HRS_0651-0121.htm" target="_blank" rel="noopener">HRS &sect; 651-121: Personal property exemption</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol09_Ch0431-0435H/HRS0432E/HRS_0432E-.htm" target="_blank" rel="noopener">HRS Chapter 432E: Patients&rsquo; Bill of Rights and Responsibilities Act</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol09_Ch0431-0435H/HRS0431/HRS_0431-0026-0104.htm" target="_blank" rel="noopener">HRS &sect; 431:26-104: In-network provider contracts</a></li>
    <li><a href="https://data.capitol.hawaii.gov/sessions/session2020/Bills/SB2278_HD1_.HTM" target="_blank" rel="noopener">Hawaii SB 2278 (2020): Proposed balance billing rules</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol07_Ch0346-0398/HRS0393/HRS_0393-0003.htm" target="_blank" rel="noopener">HRS &sect; 393-3: Prepaid Health Care Act definitions</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol07_Ch0346-0398/HRS0393/HRS_0393-0007.htm" target="_blank" rel="noopener">HRS &sect; 393-7: Required health care benefits</a></li>
    <li><a href="https://data.capitol.hawaii.gov/hrscurrent/Vol07_Ch0346-0398/HRS0393/HRS_0393-0013.htm" target="_blank" rel="noopener">HRS &sect; 393-13: Employer and employee shares</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4: Hospital financial assistance policies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Billing and collection limits</a></li>
    <li><a href="https://www.law.cornell.edu/uscode/text/15/1673" target="_blank" rel="noopener">15 U.S.C. &sect; 1673: Federal garnishment cap</a></li>
    <li><a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">KFF: State Medicaid expansion decisions</a></li>
    <li><a href="https://cca.hawaii.gov/ins/" target="_blank" rel="noopener">Hawaii Insurance Division</a></li>
    <li><a href="https://labor.hawaii.gov/dcd/home/about-phc/" target="_blank" rel="noopener">Hawaii DLIR: About Prepaid Health Care</a></li>
    <li><a href="https://medquest.hawaii.gov/" target="_blank" rel="noopener">Hawaii Med-QUEST: Medicaid Program Information</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act &mdash; Federal Surprise Billing Protections</a></li>
    <li><a href="https://oig.hhs.gov/fraud/report-fraud/" target="_blank" rel="noopener">HHS OIG: Report Healthcare Fraud</a></li>
</ul>
""",
})
