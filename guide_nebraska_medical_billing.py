"""Guide: Nebraska Medical Billing Laws."""

from guides import register, _embed

register("nebraska-medical-billing", {
    "title": "Nebraska Medical Billing Laws & Patient Rights (2026)",
    "meta_description": "Nebraska bans surprise bills for emergency care and gives you a free itemized bill in 14 days. Learn the 5-year time limit and how to cut your bill.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "State Guides",
    "faqs": [
        {
            "q": "When did Nebraska expand Medicaid and who qualifies?",
            "a": "Nebraska voters approved Medicaid expansion through Initiative 427 in November 2018, and the expansion took effect October 1, 2020. The program, called Heritage Health Adult, covers adults age 19–64 with household incomes up to 138% of the Federal Poverty Level — approximately $20,783 for a single person in 2026. Since May 1, 2026, expansion members must meet work requirements unless they are exempt. Apply through dhhs.ne.gov.",
        },
        {
            "q": "What state laws protect Nebraska patients with hospital bills?",
            "a": "Nebraska law gives you a free itemized bill within 14 days if you ask in writing (Neb. Rev. Stat. § 71-464). It bans surprise bills for emergency care (§ 44-6847 and § 44-6848). It also limits how much of your pay a creditor can take (§ 25-1558). Federal IRS 501(r) rules add limits on how nonprofit hospitals collect.",
        },
        {
            "q": "What is the statute of limitations on medical debt in Nebraska?",
            "a": "Nebraska has a 5-year statute of limitations on written contracts under Nebraska Revised Statutes § 25-205. Most hospital bills — where you signed a financial responsibility form at admission — are treated as written contracts. The clock generally starts when the debt became due. A voluntary part payment or a written acknowledgment restarts it (§ 25-216). Use BillKarma's SOL lookup tool to check your specific debt.",
        },
        {
            "q": "Are Nebraska hospitals required to offer charity care?",
            "a": "We did not find a Nebraska law that requires nonprofit hospitals to give charity care. However, federal IRS rules (Section 501(r)) require all 501(c)(3) nonprofit hospitals to maintain a written financial assistance policy as a condition of their tax-exempt status. You can apply for at least 240 days after the first bill you get once you leave the hospital. Most Nebraska nonprofit hospitals provide free care up to 200% FPL and discounts up to 300% FPL.",
        },
        {
            "q": "Does Nebraska protect patients from surprise medical bills?",
            "a": "Yes. Nebraska's Out-of-Network Emergency Medical Care Act (2020) says hospitals and doctors cannot bill you more than your in-network cost-sharing for emergency care (Neb. Rev. Stat. § 44-6847 and § 44-6848). The federal No Surprises Act also covers most out-of-network care at in-network facilities. Report violations to CMS at 1-800-985-3059.",
        },
    ],
    "body": f"""
<p class="lead">Nebraska voters took matters into their own hands in 2018, approving Medicaid expansion through Initiative 427 after the legislature had failed to act. Since the expansion took effect in October 2020, over <strong>100,000 previously uninsured Nebraskans</strong> have gained coverage. State law also gives you a free itemized bill, bans surprise bills for emergency care, and sets a 5-year time limit on most hospital debt lawsuits. This guide explains all of them.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#medicaid">Nebraska Medicaid expansion (Initiative 427)</a></li>
        <li><a href="#lb1105">Itemized bills and collection limits in Nebraska</a></li>
        <li><a href="#charity-care">Charity care at Nebraska hospitals</a></li>
        <li><a href="#surprise-billing">Surprise billing protections (state and federal)</a></li>
        <li><a href="#statute-of-limitations">Statute of limitations on medical debt (5 years)</a></li>
        <li><a href="#debt-collection">Debt collection and wage garnishment</a></li>
        <li><a href="#how-to-dispute">How to dispute a Nebraska hospital bill</a></li>
        <li><a href="#bill-example">Annotated Nebraska hospital bill</a></li>
        <li><a href="#case-study">Illustrative examples</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="medicaid">1. Nebraska Medicaid expansion (Initiative 427)</h2>

<p>Nebraska&rsquo;s Medicaid expansion (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=68-992" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;68-992</a>) was approved through a citizen initiative and <a href="https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/" target="_blank" rel="noopener">took effect October 1, 2020</a>. It covers adults earning up to <strong>138% of the Federal Poverty Level</strong>.</p>

<p>Key details about Nebraska Medicaid expansion:</p>
<ul>
    <li><strong>Income threshold:</strong> Adults (age 19&ndash;64) with income at or below 138% FPL qualify. Approximately $20,783 for a single person or $44,367 for a family of four in 2026.</li>
    <li><strong>Work requirements:</strong> Since May 1, 2026, expansion members and applicants must <a href="https://dhhs.ne.gov/Pages/WorkRequirements.aspx" target="_blank" rel="noopener">meet work requirements</a> unless they are exempt. Check the exemptions before you apply.</li>
    <li><strong>Retroactive coverage:</strong> Federal law lets Medicaid <a href="https://www.law.cornell.edu/uscode/text/42/1396a" target="_blank" rel="noopener">go back up to 3 months</a> before the month you apply. In May 2026, Nebraska <a href="https://dhhs.ne.gov/Documents/Rescinding%20Notice%20of%20Section%201115%20Sustainable%20Coverage%20Demonstration.pdf" target="_blank" rel="noopener">dropped a plan</a> to shorten this. For applications on or after January 1, 2027, federal law cuts this to 1 month for expansion adults. Apply right after a hospital visit if you were uninsured.</li>
    <li><strong>Children (CHIP):</strong> Nebraska&rsquo;s CHIP program (Kids Connection) covers children in households up to 208% FPL.</li>
    <li><strong>Apply:</strong> <a href="https://dhhs.ne.gov/Pages/Medicaid-Clients.aspx" target="_blank" rel="noopener">dhhs.ne.gov</a> or the ACCESSNebraska portal.</li>
</ul>

<table>
    <thead>
        <tr><th>Household Size</th><th>100% FPL (2026)</th><th>138% FPL (Medicaid limit)</th><th>200% FPL</th><th>300% FPL</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$15,650</td><td>$21,597</td><td>$31,300</td><td>$46,950</td></tr>
        <tr><td>2 people</td><td>$21,150</td><td>$29,187</td><td>$42,300</td><td>$63,450</td></tr>
        <tr><td>3 people</td><td>$26,650</td><td>$36,777</td><td>$53,300</td><td>$79,950</td></tr>
        <tr><td>4 people</td><td>$32,150</td><td>$44,367</td><td>$64,300</td><td>$96,450</td></tr>
        <tr><td>5 people</td><td>$37,650</td><td>$51,957</td><td>$75,300</td><td>$112,950</td></tr>
        <tr><td>6 people</td><td>$43,150</td><td>$59,547</td><td>$86,300</td><td>$129,450</td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <strong>Nebraska Medicaid retroactive coverage can eliminate recent hospital bills.</strong> If you were uninsured within the past 3 months and earn under 138% FPL, apply at <a href="https://dhhs.ne.gov/Pages/Medicaid-Clients.aspx" target="_blank" rel="noopener">dhhs.ne.gov</a> today. Approval can zero out the entire bill.
</div>

<h2 id="lb1105">2. Itemized bills and collection limits in Nebraska</h2>

<p>Your rights in Nebraska come from several laws:</p>

<ul>
    <li><strong>Itemized bill on request.</strong> Ask in writing. The hospital must send a free itemized bill, with diagnostic codes, within 14 days (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=71-464" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;71-464</a>).</li>
    <li><strong>Cost estimate on request.</strong> You can also ask in writing for an estimate of charges before care (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=71-2075" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;71-2075</a>).</li>
    <li><strong>Financial assistance disclosure.</strong> Nonprofit hospitals must tell you about financial help in writing before they sue you, garnish your pay, or report the debt to credit bureaus (<a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6</a>).</li>
    <li><strong>Waiting period.</strong> Under the same federal rule, nonprofit hospitals must wait at least 120 days after the first bill before taking those steps.</li>
    <li><strong>Pause while you apply.</strong> If you send in an application within 240 days of the first bill, the hospital must pause those steps while it decides.</li>
    <li><strong>Payment plans.</strong> We did not find a Nebraska law that requires them, but most hospitals offer one if you ask. Get the terms in writing.</li>
</ul>

{_embed(mode="markup", title="Compare your Nebraska hospital bill to Medicare rates", subtitle="Enter a CPT code and charged amount to see the markup over Medicare.", height="420")}

<h2 id="charity-care">3. Charity care at Nebraska hospitals</h2>

<p>We did not find a Nebraska law that requires charity care, but most Nebraska nonprofit hospitals maintain financial assistance programs under:</p>

<ul>
    <li><strong>Federal IRS 501(r) rules.</strong> All 501(c)(3) nonprofit hospitals must maintain a <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">written financial assistance policy</a>, use reasonable efforts to determine patient eligibility before taking collection action, and limit charges to eligible patients to amounts generally billed (AGB) to insured patients.</li>
    <li><strong>Voluntary programs.</strong> Many Nebraska hospitals, including those in the Nebraska Health Network, offer free care up to 200% FPL and sliding-scale discounts up to 300% FPL.</li>
</ul>

<p><strong>How to apply:</strong></p>
<ol>
    <li>Call the hospital billing department and ask for a &ldquo;financial assistance application&rdquo; or &ldquo;charity care application.&rdquo;</li>
    <li>Gather income documentation: recent pay stubs, prior-year tax return, bank statements.</li>
    <li>Submit within 240 days of the first billing statement.</li>
    <li>Follow up in writing if you don&rsquo;t hear back within 30 days.</li>
</ol>

<div class="guide-cta-inline">
    <p><strong>Not sure if you qualify for Medicaid or financial assistance in Nebraska?</strong> BillKarma&rsquo;s free eligibility tool checks both simultaneously and generates a pre-filled application for your specific hospital. <a href="/charity-care">Check your eligibility now.</a></p>
</div>

<h2 id="surprise-billing">4. Surprise billing protections (state and federal)</h2>

<p>Nebraska passed the Out-of-Network Emergency Medical Care Act in 2020. For emergency care, neither the hospital (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=44-6847" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;44-6847</a>) nor the doctor (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=44-6848" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;44-6848</a>) can bill you more than your in-network deductible, copay or coinsurance. This applies whether or not the hospital is in your network.</p>

<p>The <strong>federal No Surprises Act</strong> (effective January 1, 2022) adds more:</p>

<ul>
    <li><strong>Emergency services:</strong> In-network cost-sharing only for emergency care, regardless of which providers treat you.</li>
    <li><strong>Ancillary providers at in-network facilities:</strong> Out-of-network anesthesiologists, radiologists, pathologists, and similar providers at in-network hospitals cannot balance bill you, and cannot ask you to waive this protection.</li>
    <li><strong>Good Faith Estimates:</strong> Uninsured patients are entitled to written cost estimates before any scheduled service costing $400 or more.</li>
    <li><strong>Air ambulance:</strong> No balance billing for out-of-network air ambulance services.</li>
</ul>

<p>Report NSA violations to <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS</a> at 1-800-985-3059 or file with the <a href="https://doi.nebraska.gov/consumer/file-complaint" target="_blank" rel="noopener">Nebraska Department of Insurance</a>.</p>

<h2 id="statute-of-limitations">5. Statute of limitations on medical debt in Nebraska (5 years)</h2>

<p>Nebraska Revised Statutes &sect;&nbsp;25-205 establishes a <strong>5-year statute of limitations</strong> on written contracts. Most hospital bills &mdash; where you signed any financial responsibility document &mdash; fall under this 5-year period.</p>

<table>
    <thead>
        <tr><th>Debt Type</th><th>Nebraska SOL</th><th>Notes</th></tr>
    </thead>
    <tbody>
        <tr><td>Written contract (signed financial agreement)</td><td>5 years</td><td>Neb. Rev. Stat. § 25-205; applies to most hospital bills</td></tr>
        <tr><td>Open account (no signed contract)</td><td>4 years</td><td>Neb. Rev. Stat. § 25-206; some physician or lab bills</td></tr>
        <tr><td>Court judgment</td><td>5 years (can be revived)</td><td>Goes dormant if not enforced for 5 years (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=25-1515" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;25-1515</a>), but can be revived within 10 more years (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=25-1420" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;25-1420</a>); respond to every lawsuit</td></tr>
    </tbody>
</table>

<p><strong>What resets the Nebraska SOL:</strong></p>
<ul>
    <li>A voluntary part payment on the debt restarts the period (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=25-216" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;25-216</a>).</li>
    <li>A written acknowledgment of the debt, or a written promise to pay, also restarts it.</li>
    <li>The law asks for a writing, so saying it out loud is not listed as enough.</li>
</ul>

<p>Use our <a href="/statute-of-limitations">free SOL lookup tool</a> before making any payment on old medical debt.</p>

<h2 id="debt-collection">6. Debt collection and wage garnishment in Nebraska</h2>

<p>Nebraska limits wage garnishment to the least of three amounts: <strong>25% of disposable earnings</strong>, the amount above 30 times the federal minimum wage, or <strong>15% if you are the head of a family</strong> (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=25-1558" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;25-1558</a>). Nebraska also provides:</p>

<ul>
    <li><strong>Homestead exemption.</strong> Up to $120,000 of your home is protected from most judgments (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=40-101" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;40-101</a>).</li>
    <li><strong>Personal property exemptions.</strong> Nebraska protects up to $3,000 in household goods, $5,000 in one motor vehicle, and $5,000 in tools of your trade (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=25-1556" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;25-1556</a>). The state adjusts these amounts over time, so check the current figures.</li>
    <li><strong>Exempt income.</strong> Workers&rsquo; compensation (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=48-149" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;48-149</a>) and unemployment benefits (<a href="https://nebraskalegislature.gov/laws/statutes.php?statute=48-647" target="_blank" rel="noopener">Neb. Rev. Stat. &sect;&nbsp;48-647</a>) are generally protected. Unemployment benefits can still be reached for debts for necessities from the time you were out of work. Federal law protects Social Security and veterans&rsquo; benefits.</li>
    <li><strong>Judgment required first.</strong> No wage garnishment or property seizure without a court judgment. Always respond to collections lawsuits.</li>
    <li><strong>Pending applications.</strong> Under federal rules, a nonprofit hospital must pause lawsuits and similar steps while it decides on your financial assistance application. If you&rsquo;ve applied for assistance and the hospital sues you before a decision is reached, document the timeline and consult an attorney.</li>
</ul>

<h2 id="how-to-dispute">7. How to dispute a Nebraska hospital bill</h2>

<h3>Step 1: Request an itemized bill (your right under state law)</h3>
<p>Under Neb. Rev. Stat. &sect;&nbsp;71-464, hospitals must send a free itemized bill within 14 days of a written request. Write to the billing department requesting a complete statement with every CPT code, revenue code, description, date, quantity, and unit price.</p>

<h3>Step 2: Check Nebraska Medicaid eligibility</h3>
<p>If your income is under 138% FPL, apply immediately at <a href="https://dhhs.ne.gov/Pages/Medicaid-Clients.aspx" target="_blank" rel="noopener">dhhs.ne.gov</a>. Coverage can go back up to 3 months, which may wipe out the bill. For applications on or after January 1, 2027, federal law cuts this to 1 month for expansion adults.</p>

<h3>Step 3: Apply for financial assistance</h3>
<p>Even without a state mandate, most Nebraska nonprofit hospitals offer IRS 501(r)-compliant financial assistance. Ask the billing department for the application. Nonprofit hospitals must tell you about this help before they sue you or garnish your pay.</p>

<h3>Step 4: Identify billing errors</h3>
<p>Use our <a href="/calculator">Medicare rate calculator</a> to benchmark charges. Common Nebraska billing errors include upcoded E&amp;M visits, surprise bills from out-of-network ancillary providers, and duplicate charges.</p>

<h3>Step 5: File complaints if needed</h3>
<ul>
    <li><strong>No itemized bill within 14 days:</strong> <a href="https://dhhs.ne.gov/licensure/Pages/default.aspx" target="_blank" rel="noopener">Nebraska DHHS, Health Facility Licensing</a></li>
    <li><strong>Insurance and surprise billing:</strong> <a href="https://doi.nebraska.gov/consumer/file-complaint" target="_blank" rel="noopener">Nebraska Department of Insurance</a></li>
    <li><strong>No Surprises Act:</strong> <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS Help Desk</a> (1-800-985-3059)</li>
    <li><strong>Debt collection abuse:</strong> <a href="https://ago.nebraska.gov/consumer-protection" target="_blank" rel="noopener">Nebraska Attorney General Consumer Protection</a></li>
</ul>

<div class="key-takeaway">
    <strong>Nonprofit hospitals must tell you about financial help before they sue.</strong> This comes from federal IRS 501(r) rules. If a hospital sues you or garnishes your pay without telling you, save all your letters and bills, apply for help right away, and talk to a lawyer or legal aid.
</div>

<h2 id="bill-example">8. Annotated Nebraska hospital bill</h2>

<div class="bill-example">
    <div class="bill-header">Itemized Statement &mdash; Cornhusker Valley Medical Center &mdash; Outpatient Surgery &mdash; Date of Service: 03/10/2026</div>
    <div class="line-item error">
        <span>99215 &mdash; Office Visit Level 5, same day as surgery &nbsp; &#10060; <em>An E&amp;M service on the day of a procedure is generally included in the global surgery fee. A separate E&amp;M code billed on the same day as a major procedure by the same provider may violate the global surgery billing rules. Request the modifier documentation to verify a separate, unrelated service was provided.</em></span>
        <span>$495.00</span>
    </div>
    <div class="line-item flagged">
        <span>29881 &mdash; Arthroscopy, knee, with meniscectomy &nbsp; &#9888; <em>Medicare pays approximately $2,100 for this code in a hospital outpatient setting. At $14,800 billed, this is 7.0&times; Medicare. Strong argument for charity care or negotiated settlement.</em></span>
        <span>$14,800.00</span>
    </div>
    <div class="line-item">
        <span>00400 &mdash; Anesthesia for extremity procedures</span>
        <span>$2,400.00</span>
    </div>
    <div class="line-item">
        <span>73721 &mdash; MRI knee without contrast (pre-surgical)</span>
        <span>$2,600.00</span>
    </div>
    <div class="line-item error">
        <span>Separate bill from Great Plains Anesthesiology (out-of-network) &nbsp; &#10060; <em>If this anesthesiologist treated you at an in-network facility without advance written consent, this likely violates the federal No Surprises Act. You owe only your in-network cost-sharing.</em></span>
        <span>$3,800.00</span>
    </div>
    <div class="line-total">
        <span>TOTAL BILLED</span>
        <span>$24,095.00</span>
    </div>
</div>

<h2 id="case-study">9. Illustrative examples</h2>
<p><em>Illustrative examples: they show how the process can work. They are not verified patient cases, and results vary.</em></p>

<div class="case-study">
    <h3>Case study: $12,000 surgical bill zeroed via retroactive Medicaid &mdash; Omaha</h3>
    <p><strong>Situation:</strong> An uninsured Omaha retail worker underwent emergency appendectomy surgery at Nebraska Medicine. Total bill: $12,000.</p>
    <p><strong>Patient profile:</strong> Single adult, annual income $19,500 &mdash; approximately 125% FPL. Under Nebraska&rsquo;s 138% Medicaid expansion limit.</p>
    <p><strong>Action:</strong> BillKarma identified Initiative 427 Medicaid eligibility and helped the patient apply through ACCESSNebraska within 45 days of surgery.</p>
    <p><strong>Result:</strong> Nebraska Medicaid approved retroactive coverage for the month of surgery. The patient&rsquo;s balance was reduced to zero.</p>
    <p><strong>Savings: $12,000.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: Financial assistance application pauses collections &mdash; Lincoln</h3>
    <p><strong>Situation:</strong> A Lincoln resident with a $5,800 hospital bill received a notice that the account had been sent to a collection agency &mdash; without ever hearing about the hospital&rsquo;s financial assistance program.</p>
    <p><strong>Action:</strong> The patient wrote to the hospital citing the federal 501(r) rules and applied for financial assistance. The nonprofit hospital had to accept the application because it came within 240 days of the first bill, even after the account went to collections.</p>
    <p><strong>Result:</strong> Collection was paused while the financial assistance application was processed. The hospital approved a 60% discount (the patient earned 155% FPL), reducing the balance from $5,800 to $2,320.</p>
    <p><strong>Savings: $3,480.</strong></p>
</div>

<div class="case-study">
    <h3>Case study: $3,800 anesthesia surprise bill dismissed &mdash; Grand Island</h3>
    <p><strong>Situation:</strong> A Grand Island patient had orthopedic surgery at an in-network hospital. The anesthesiologist was out-of-network. No advance consent was obtained. The patient received a $3,800 balance bill after insurance paid its portion.</p>
    <p><strong>Action:</strong> Dispute filed under the federal No Surprises Act. CMS confirmed the NSA violation.</p>
    <p><strong>Result:</strong> The anesthesiology group withdrew the balance bill within 28 days. The patient owed only their in-network surgical deductible.</p>
    <p><strong>Savings: $3,800.</strong></p>
</div>

<div class="key-takeaway">
    <strong>Act fast on Medicaid.</strong> Retroactive coverage gets shorter for applications on or after January 1, 2027. If you earn under 138% FPL and recently had a hospital visit without insurance, applying for retroactive Nebraska Medicaid is almost always your best first step. <a href="/charity-care">Check your eligibility now.</a>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>When did Nebraska expand Medicaid and who qualifies?</h3>
        <p>Nebraska voters approved Medicaid expansion through Initiative 427 in November 2018. The expansion took effect October 1, 2020, covering adults age 19&ndash;64 with incomes up to 138% FPL (approximately $20,783 for a single person in 2026). Apply at <a href="https://dhhs.ne.gov/Pages/Medicaid-Clients.aspx" target="_blank" rel="noopener">dhhs.ne.gov</a>. Coverage can go back up to 3 months. For applications on or after January 1, 2027, federal law cuts this to 1 month for expansion adults. Work requirements have applied since May 1, 2026.</p>
    </div>
    <div class="faq-item">
        <h3>What state laws protect Nebraska patients with hospital bills?</h3>
        <p>You can get a free itemized bill within 14 days of a written request (&sect;&nbsp;71-464). Surprise bills for emergency care are banned (&sect;&nbsp;44-6847 and &sect;&nbsp;44-6848). Wage garnishment is limited (&sect;&nbsp;25-1558). Federal 501(r) rules limit how nonprofit hospitals collect.</p>
    </div>
    <div class="faq-item">
        <h3>Are Nebraska hospitals required to offer charity care?</h3>
        <p>We did not find a Nebraska law that requires charity care, but federal IRS 501(r) rules require all 501(c)(3) nonprofit hospitals to maintain a financial assistance policy. Most Nebraska nonprofit hospitals provide free care up to 200% FPL and discounts up to 300% FPL. Always ask for the application before paying.</p>
    </div>
    <div class="faq-item">
        <h3>What is the statute of limitations on medical debt in Nebraska?</h3>
        <p>Nebraska has a 5-year SOL on written contracts under Neb. Rev. Stat. &sect;&nbsp;25-205 and a 4-year SOL on open accounts under &sect;&nbsp;25-206. The clock generally starts when the debt became due. A voluntary part payment or written acknowledgment restarts it. A judgment can last for years, so always respond to a lawsuit.</p>
    </div>
    <div class="faq-item">
        <h3>Does Nebraska protect patients from surprise medical bills?</h3>
        <p>Yes. Under a 2020 Nebraska law, hospitals and doctors cannot bill you more than your in-network cost-sharing for emergency care. The federal No Surprises Act also covers most out-of-network care at in-network facilities. Report violations to CMS at 1-800-985-3059 or the <a href="https://doi.nebraska.gov/consumer/file-complaint" target="_blank" rel="noopener">Nebraska Department of Insurance</a>.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://dhhs.ne.gov/Pages/Medicaid-Clients.aspx" target="_blank" rel="noopener">Nebraska DHHS: Medicaid</a></li>
    <li><a href="https://nebraskalegislature.gov/laws/statutes.php?statute=71-464" target="_blank" rel="noopener">Neb. Rev. Stat. § 71-464: Itemized billing statements</a></li>
    <li><a href="https://nebraskalegislature.gov/laws/statutes.php?statute=44-6847" target="_blank" rel="noopener">Neb. Rev. Stat. § 44-6847: Emergency bills limited to in-network cost-sharing</a></li>
    <li><a href="https://nebraskalegislature.gov/laws/statutes.php?statute=25-1558" target="_blank" rel="noopener">Neb. Rev. Stat. § 25-1558: Wage garnishment limits</a></li>
    <li><a href="https://nebraskalegislature.gov/laws/statutes.php?statute=40-101" target="_blank" rel="noopener">Neb. Rev. Stat. § 40-101: Homestead exemption</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-6" target="_blank" rel="noopener">26 CFR 1.501(r)-6: Hospital collection rules</a></li>
    <li><a href="https://dhhs.ne.gov/Pages/WorkRequirements.aspx" target="_blank" rel="noopener">Nebraska DHHS: Medicaid work requirements</a></li>
    <li><a href="https://nebraskalegislature.gov/laws/statutes.php?statute=25-205" target="_blank" rel="noopener">Nebraska Revised Statutes § 25-205: Statute of Limitations on Written Contracts</a></li>
    <li><a href="https://doi.nebraska.gov/consumer/file-complaint" target="_blank" rel="noopener">Nebraska Department of Insurance: File a Complaint</a></li>
    <li><a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">CMS: No Surprises Act Overview and Patient Rights</a></li>
    <li><a href="https://ago.nebraska.gov/consumer-protection" target="_blank" rel="noopener">Nebraska Attorney General: Consumer Protection</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
</ul>
""",
})
