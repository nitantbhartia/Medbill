"""Guide: Income-Based Medical Bill Discounts — Do You Qualify?"""

from guides import register, _embed

register("income-based-medical-bill-discounts", {
    "title": "Income-Based Medical Bill Discounts: Do You Qualify",
    "meta_description": "Hospitals set their own income limits for free or discounted care. See what the poverty-level percentages mean in dollars, how to find your hospital's policy, and how to apply.",
    "published": "2026-02-24",
    "reviewed_on": "2026-12-17",
    "author": "BillKarma Team",
    "category": "Negotiation",
    "faqs": [
        {
            "q": "What income qualifies for hospital bill discounts?",
            "a": "Income thresholds are based on the Federal Poverty Level (FPL) and vary by hospital. No federal law sets a number. In a study of nonprofit hospitals' 2018 policies, about two in three of those using the poverty level had a free care limit above 200% FPL ($31,920 for one person in 2026), and the rest stopped at 200% or lower. Some states set a minimum. Ask the hospital for its written policy.",
        },
        {
            "q": "What is the Federal Poverty Level and how is it calculated?",
            "a": "The Federal Poverty Level (FPL) is an income measure set annually by the Department of Health and Human Services. For 2026, 100% FPL is approximately $15,960 for an individual and $33,000 for a family of four, with $5,680 added for each additional family member. Hospital financial assistance thresholds are expressed as multiples of the FPL — for example, 200% FPL means twice the poverty level.",
        },
        {
            "q": "Can I get a medical bill discount if I have health insurance?",
            "a": "Yes. Hospital income-based discounts often apply to the patient-responsibility portion of a bill — your deductible, coinsurance, and copays after insurance has paid its share. If your insurance left you with a $6,000 out-of-pocket balance and your income qualifies, you can apply for a discount on that $6,000. Having insurance does not disqualify you at most hospitals.",
        },
        {
            "q": "How do I find out my hospital's income discount policy?",
            "a": "Nonprofit hospitals are required to make their Financial Assistance Policy publicly available — typically on their website and in the billing department. You can also check BillKarma's hospital directory, which lists income thresholds and charity care details for thousands of hospitals. If you cannot find the policy, call billing and ask: 'Can you send me your Financial Assistance Policy and application?'",
        },
        {
            "q": "Can I apply for income-based discounts after I already received the bill?",
            "a": "Yes. Most hospitals accept financial assistance applications for up to 240 days (about 8 months) after the first billing statement. You can apply even if you have already made partial payments, set up a payment plan, or received collection calls. The key is to apply before the bill is sold to an outside collection agency — though even then, some hospitals will still process an application.",
        },
    ],
    "body": f"""
<p class="lead">Every nonprofit hospital must have a written financial assistance policy. The programs exist at nearly every facility. The problem is that no one tells you about them.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#fpl-explained">The Federal Poverty Level, explained</a></li>
        <li><a href="#income-table">Income thresholds for medical bill discounts (2026)</a></li>
        <li><a href="#hospital-lookup">How to find your hospital's discount policy</a></li>
        <li><a href="#application-example">Annotated financial assistance application</a></li>
        <li><a href="#how-to-apply">How to apply — step by step</a></li>
        <li><a href="#insured-patients">Discounts for insured patients (yes, you qualify too)</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="fpl-explained">1. The Federal Poverty Level, explained</h2>

<p>The <strong>Federal Poverty Level (FPL)</strong> is an income number set by the government each year. Hospital discounts are based on how your household income compares to the FPL. When a hospital says "free care under 200% FPL," they mean free care for people earning less than twice the poverty level.</p>

<p>Here is the 2026 FPL for different household sizes:</p>

<table>
    <thead>
        <tr><th>Household size</th><th>100% FPL</th><th>200% FPL</th><th>300% FPL</th><th>400% FPL</th></tr>
    </thead>
    <tbody>
        <tr><td>1 person</td><td>$15,960</td><td>$31,920</td><td>$47,880</td><td>$63,840</td></tr>
        <tr><td>2 people</td><td>$21,640</td><td>$43,280</td><td>$64,920</td><td>$86,560</td></tr>
        <tr><td>3 people</td><td>$27,320</td><td>$54,640</td><td>$81,960</td><td>$109,280</td></tr>
        <tr><td>4 people</td><td>$33,000</td><td>$66,000</td><td>$99,000</td><td>$132,000</td></tr>
        <tr><td>5 people</td><td>$38,680</td><td>$77,360</td><td>$116,040</td><td>$154,720</td></tr>
        <tr><td>6 people</td><td>$44,360</td><td>$88,720</td><td>$133,080</td><td>$177,440</td></tr>
    </tbody>
</table>

<p><strong>Key point:</strong> Household size matters as much as income. A single person earning $35,000 is at 219% FPL. With two dependents (a household of 3), the same income is 128% FPL, which fits under many more hospitals&rsquo; limits.</p>

<h2 id="income-table">2. Income thresholds for medical bill discounts (2026)</h2>

<p>Policies differ by hospital. Use this table to find your income level, then look it up in the hospital&rsquo;s policy:</p>

<table>
    <thead>
        <tr><th>Income tier</th><th>Individual</th><th>Family of 4</th></tr>
    </thead>
    <tbody>
        <tr><td>Under 150% FPL</td><td>Under $23,940</td><td>Under $49,500</td></tr>
        <tr><td>150-200% FPL</td><td>$23,940-$31,920</td><td>$49,500-$66,000</td></tr>
        <tr><td>200-250% FPL</td><td>$31,920-$39,900</td><td>$66,000-$82,500</td></tr>
        <tr><td>250-300% FPL</td><td>$39,900-$47,880</td><td>$82,500-$99,000</td></tr>
        <tr><td>300-400% FPL</td><td>$47,880-$63,840</td><td>$99,000-$132,000</td></tr>
        <tr><td>400-500% FPL</td><td>$63,840-$79,800</td><td>$132,000-$165,000</td></tr>
    </tbody>
</table>

<p><strong>What these incomes get you depends on the hospital.</strong> Federal law makes tax-exempt hospitals <a href="https://www.law.cornell.edu/cfr/text/26/1.501(r)-4" target="_blank" rel="noopener">put their rules in writing</a>, but it sets no income limit. In <a href="https://www.kff.org/health-costs/hospital-charity-care-how-it-works-and-why-it-matters/" target="_blank" rel="noopener">a study of nonprofit hospitals&rsquo; 2018 policies</a>, about two in three of those using the poverty level had a free care limit above 200% of the poverty level. The rest stopped at 200% or lower. Some hospitals also look at savings or where you live. Some states <a href="/guides/hospital-charity-care-by-state/">set a minimum by law</a>.</p>


<div class="key-takeaway">
    <strong>Check your eligibility in 30 seconds.</strong> <a href="/scan">Upload your bill to BillKarma</a> &mdash; we identify your hospital, check nonprofit status, and show income thresholds alongside a full billing error analysis.
</div>

<h2 id="hospital-lookup">3. How to find your hospital's discount policy</h2>

<p>Nonprofit hospitals are legally required to make their Financial Assistance Policy (FAP) available. Here is where to find it:</p>

<ol>
    <li><strong>BillKarma's hospital directory</strong> — Our <a href="/hospitals/">hospital directory</a> lists financial assistance details, income thresholds, and discount levels for thousands of hospitals.</li>
    <li><strong>Hospital website</strong> — Search for "financial assistance" or "charity care" on your hospital's website. The policy must be posted publicly.</li>
    <li><strong>Billing department</strong> — Call the number on your bill and say: "I'd like a copy of your Financial Assistance Policy and application form."</li>
    <li><strong>Emergency department</strong> — Hospitals must post notice of financial assistance availability in the ER and admissions areas.</li>
</ol>

<p>If a nonprofit hospital claims they don't have a financial assistance program, they are either misinformed or non-compliant. IRS Section 501(r) requires it. Ask to speak with the patient financial services director.</p>

<h2 id="application-example">4. Annotated financial assistance application</h2>

<div class="bill-example">
    <p class="example-label"><strong>Made-up example.</strong> Not a real bill, patient or provider.</p>
    <div class="bill-header">FINANCIAL ASSISTANCE APPLICATION — Key Sections</div>
    <div class="line-item">
        <span>Section 1: Patient Information (name, DOB, address)</span>
        <span></span>
    </div>
    <div class="line-item flagged">
        <span>Section 2: Household Size: ____ &nbsp; &#9888; <em>Include ALL household members — children, spouse, dependents. Higher count = higher FPL threshold.</em></span>
        <span></span>
    </div>
    <div class="line-item flagged">
        <span>Section 3: Annual Household Income: $____ &nbsp; &#9888; <em>Use gross income from tax return. If income dropped recently, attach explanation + current pay stubs.</em></span>
        <span></span>
    </div>
    <div class="line-item">
        <span>Section 4: Insurance Status (insured / uninsured)</span>
        <span></span>
    </div>
    <div class="line-item flagged">
        <span>Section 5: Required Documents &nbsp; &#9888; <em>Tax return + pay stubs + government aid proof. Missing docs = delayed application.</em></span>
        <span></span>
    </div>
    <div class="line-item">
        <span>Section 6: Hospital Account Number(s) — list ALL outstanding accounts</span>
        <span></span>
    </div>
    <div class="line-total">
        <span>SUBMIT TO</span>
        <span>Patient Financial Services</span>
    </div>
</div>

<h2 id="how-to-apply">5. How to apply — step by step</h2>

<ol>
    <li><strong>Check your bill for errors first.</strong> <a href="/scan">Upload to BillKarma</a>. Reduce the bill to the correct amount before applying for a discount on it.</li>
    <li><strong>Check your eligibility.</strong> Use our <a href="/charity-care">charity care eligibility checker</a> to see what discount level you likely qualify for.</li>
    <li><strong>Gather documentation:</strong>
        <ul>
            <li>Most recent federal tax return (Form 1040)</li>
            <li>2-3 recent pay stubs (all household earners)</li>
            <li>Proof of government assistance (SNAP, SSI, unemployment, Medicaid for other household members)</li>
            <li>If income dropped recently: a brief letter explaining the change</li>
        </ul>
    </li>
    <li><strong>Request the application.</strong> Call billing or download from the hospital website.</li>
    <li><strong>Complete and submit.</strong> Include ALL required documents. Incomplete applications are the #1 reason for delays.</li>
    <li><strong>Request an account hold.</strong> Ask billing to freeze your account while the application is processed (30-45 days typical).</li>
    <li><strong>Follow up at 30 days.</strong> Call for a status update if you haven't heard back.</li>
    <li><strong>Appeal if denied.</strong> Get the denial reason in writing. Most denials are for incomplete paperwork — resubmit with the missing documents.</li>
</ol>

<div class="key-takeaway">
    <strong>Know your hospital's markup before applying.</strong> Use our <a href="/calculator">free calculator</a> to look up Medicare rates for every CPT code on your bill &mdash; this shows how inflated the starting price is, which strengthens your case if you need to appeal or negotiate.
</div>

<h2 id="insured-patients">6. Discounts for insured patients (yes, you qualify too)</h2>

<p>A common misconception: "I have insurance, so I don't qualify for financial assistance." This is wrong. Hospital income-based discounts often cover the <strong>patient-responsibility portion</strong> of a bill:</p>

<ul>
    <li><strong>Deductibles</strong> — The amount you pay before insurance kicks in (average: $1,735 for individual plans)</li>
    <li><strong>Coinsurance</strong> — Your percentage share after the deductible (typically 20%)</li>
    <li><strong>Copays</strong> — Fixed amounts per service or visit</li>
</ul>

<p>If your insurance leaves you with a $5,000 out-of-pocket bill and your income qualifies, you can apply for financial assistance on that $5,000. For example, a 75% discount would cut it to $1,250.</p>


<div class="key-takeaway">
    <strong>Research your hospital's financial policies.</strong> Our <a href="/hospitals/">hospital directory</a> shows each facility's nonprofit status, income thresholds for discounts, and whether they extend assistance to insured patients' out-of-pocket costs.
</div>






{_embed(mode="cost", title="Look up what Medicare pays", subtitle="Enter a CPT code to see the fair rate for any service.")}

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>What income qualifies for hospital bill discounts?</h3>
        <p>No federal law sets a number. In <a href="https://www.kff.org/health-costs/hospital-charity-care-how-it-works-and-why-it-matters/" target="_blank" rel="noopener">a study of nonprofit hospitals' 2018 policies</a>, about two in three of those using the poverty level had a free care limit above 200% FPL ($31,920 for one person in 2026), and the rest stopped at 200% or lower. Some states <a href="/guides/hospital-charity-care-by-state/">set a minimum by law</a>. Ask the hospital for its written policy.</p>
    </div>

    <div class="faq-item">
        <h3>What is the Federal Poverty Level and how is it calculated?</h3>
        <p>The FPL is an income measure set annually by HHS. For 2026, 100% FPL is ~$15,960 for an individual and ~$33,000 for a family of four. Hospital discount thresholds use multiples of the FPL. Household size matters — a family of 4 earning $60,000 is at ~182% FPL.</p>
    </div>

    <div class="faq-item">
        <h3>Can I get a medical bill discount if I have health insurance?</h3>
        <p>Yes. Hospital discounts often cover the patient-responsibility portion — deductibles, coinsurance, and copays. If insurance left you with a large balance and your income qualifies, apply for a discount on the amount you owe. Having insurance does not disqualify you at most hospitals.</p>
    </div>

    <div class="faq-item">
        <h3>How do I find out my hospital's income discount policy?</h3>
        <p>Check our <a href="/hospitals/">hospital directory</a>, search the hospital's website for "financial assistance," or call billing and ask for their Financial Assistance Policy. Nonprofit hospitals are legally required to make this information publicly available under IRS Section 501(r).</p>
    </div>

    <div class="faq-item">
        <h3>Can I apply for income-based discounts after I already received the bill?</h3>
        <p>Yes. Most hospitals accept applications for up to 240 days after the first billing statement. You can apply even after making partial payments or starting a <a href="/guides/hospital-payment-plans/">payment plan</a>. Apply before the bill goes to outside collections for the smoothest process — though some hospitals accept applications even after that.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.aha.org/statistics/fast-facts-us-hospitals" target="_blank" rel="noopener">American Hospital Association: Fast Facts on U.S. Hospitals</a></li>
    <li><a href="https://www.irs.gov/charities-non-profits/community-health-needs-assessment-for-charitable-hospital-organizations-section-501r3" target="_blank" rel="noopener">IRS Section 501(r): Financial Assistance Policy Requirements for Nonprofit Hospitals</a></li>
    <li><a href="https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines" target="_blank" rel="noopener">HHS: Federal Poverty Guidelines</a></li>
    <li><a href="https://www.kff.org/health-costs/poll-finding/kff-health-care-debt-survey/" target="_blank" rel="noopener">KFF: Health Care Debt Survey (2024)</a></li>
    <li><a href="https://www.cms.gov/medicare/payment/fee-schedules/physician" target="_blank" rel="noopener">CMS Medicare Physician Fee Schedule (2026)</a></li>
    <li><a href="https://www.consumerfinance.gov/data-research/research-reports/medical-debt-burden-in-the-united-states/" target="_blank" rel="noopener">CFPB: Medical Debt Burden in the United States</a></li>
</ul>
""",
})
