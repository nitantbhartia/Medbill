"""Guide: How Much Does Insulin Cost in 2026? (With & Without Insurance)"""

from guides import register, _embed

register("insulin-cost", {
    "title": "How Much Does Insulin Cost in 2026? (With & Without Insurance)",
    "meta_description": "Insulin costs $25–$300 per vial depending on brand, insurance, and discounts. See exact 2026 prices, the $35/month cap, savings programs, and how to fight a denial.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Procedure Costs",
    "faqs": [
        {
            "q": "How much does insulin cost per month in 2026?",
            "a": "It varies enormously by insurance status and which programs you use. Medicare Part D beneficiaries pay a $35/month cap per covered insulin product under the Inflation Reduction Act. ACA marketplace enrollees pay $35/month or less for covered insulins. Uninsured patients can pay $100–$300+ per vial at retail without discounts — but Walmart ReliOn insulin costs $25/vial over the counter (Regular and NPH formulations only), and manufacturer assistance programs can reduce costs to $0–$99/month for brand-name insulins.",
        },
        {
            "q": "What is the $35 insulin cap and who qualifies?",
            "a": "The Inflation Reduction Act of 2022 created a $35/month cap on insulin for Medicare Part D enrollees, effective January 2023. This cap applies to all covered insulin products in your Part D plan's formulary and is not income-based — all Medicare Part D enrollees qualify. Separately, most ACA marketplace plans are required to cover at least one insulin product per category (rapid-acting, intermediate, long-acting) at $35/month or less per benefit period.",
        },
        {
            "q": "Can I buy insulin over the counter without a prescription?",
            "a": "Some insulin formulations are available over the counter at Walmart pharmacies. Walmart's ReliOn brand Regular human insulin (R) and NPH human insulin (N) cost approximately $25/vial without a prescription or insurance. Important caveat: these are older human insulin formulations, not the modern analog insulins (like Humalog, NovoLog, or Lantus) that most people with Type 1 or well-controlled Type 2 diabetes use. Switching insulin types should only be done with physician guidance due to differences in onset and duration.",
        },
        {
            "q": "What are biosimilar insulins and are they cheaper?",
            "a": "Biosimilar insulins are biologically similar versions of brand-name insulin analogs, approved by the FDA. Examples include Rezvoglar (biosimilar to Lantus/glargine) and Semglee (also glargine biosimilar). They are therapeutically equivalent to the brand-name products. List prices for biosimilars are typically 40–65% lower than brand-name insulins, and GoodRx prices are often $30–$60 per vial. Your formulary tier for biosimilars may be more favorable than for brand-name products — check your plan's drug formulary.",
        },
        {
            "q": "What do I do if my insurer denies coverage for my insulin?",
            "a": "First, check if your plan covers a biosimilar or alternative insulin in the same category (rapid-acting, intermediate, or long-acting) and whether your doctor can prescribe that instead. If your specific insulin was denied and no equivalent is covered, file an internal appeal — your doctor must submit a letter of medical necessity explaining why that specific formulation is required. If the appeal is denied, request external review. Insulin denials are often reversed on appeal when supported by physician documentation.",
        },
    ],
    "body": f"""
<p class="lead">The list price of insulin in the US bears almost no resemblance to what most patients actually pay — but the gap between those prices can cost uninsured patients hundreds of dollars per month if they don't know their options. The Inflation Reduction Act capped insulin at <strong>$35/month for Medicare Part D enrollees</strong>. Manufacturer savings programs reduce brand-name insulin to <strong>$35–$99/month</strong> for many uninsured patients.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#price-table">2026 insulin prices: list, insured, and uninsured</a></li>
        <li><a href="#inflation-reduction-act">The $35 Medicare cap (Inflation Reduction Act)</a></li>
        <li><a href="#aca-plans">ACA marketplace insulin coverage</a></li>
        <li><a href="#manufacturer-programs">Manufacturer savings programs</a></li>
        <li><a href="#walmart-otc">Walmart ReliOn and over-the-counter options</a></li>
        <li><a href="#biosimilars">Biosimilar insulins: cheaper alternatives</a></li>
        <li><a href="#state-laws">State insulin cost caps</a></li>
        <li><a href="#fighting-denials">How to fight an insurance denial for insulin</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="price-table">1. 2026 insulin prices: list, insured, and uninsured</h2>

<p>There are three very different prices for insulin: the list price (what no one actually pays), the insured price (what patients with coverage pay after copays/deductibles), and the real uninsured price (what patients without insurance and without discount programs pay).</p>

<table>
    <thead>
        <tr><th>Insulin brand</th><th>Type</th><th>List price/vial</th><th>GoodRx approx.</th><th>Medicare Part D (cap)</th><th>Manufacturer program</th></tr>
    </thead>
    <tbody>
        <tr><td>Humalog (lispro)</td><td>Rapid-acting analog</td><td>$274–$325</td><td>$70–$110</td><td>$35/mo cap</td><td>Lilly Insulin Value Program: $35/mo</td></tr>
        <tr><td>NovoLog (aspart)</td><td>Rapid-acting analog</td><td>$289–$340</td><td>$75–$120</td><td>$35/mo cap</td><td>Novo Nordisk Patient Assistance</td></tr>
        <tr><td>Lantus (glargine)</td><td>Long-acting analog</td><td>$292–$360</td><td>$80–$130</td><td>$35/mo cap</td><td>Sanofi Insulins Valyou: up to $99/mo</td></tr>
        <tr><td>Basaglar (glargine)</td><td>Long-acting analog (follow-on)</td><td>$168–$215</td><td>$55–$95</td><td>$35/mo cap</td><td>Lilly Insulin Value Program: $35/mo</td></tr>
        <tr><td>Rezvoglar (glargine biosimilar)</td><td>Long-acting biosimilar</td><td>$92–$130</td><td>$30–$60</td><td>$35/mo cap</td><td>Lilly program eligibility varies</td></tr>
        <tr><td>Semglee (glargine biosimilar)</td><td>Long-acting biosimilar</td><td>$90–$125</td><td>$28–$55</td><td>$35/mo cap</td><td>Biocon patient assistance</td></tr>
        <tr><td>Walmart ReliOn Regular (R)</td><td>Short-acting human insulin</td><td>$25/vial OTC</td><td>N/A — OTC</td><td>N/A — OTC</td><td>N/A</td></tr>
        <tr><td>Walmart ReliOn NPH (N)</td><td>Intermediate human insulin</td><td>$25/vial OTC</td><td>N/A — OTC</td><td>N/A — OTC</td><td>N/A</td></tr>
    </tbody>
</table>

<p><em>Prices are approximate and vary by pharmacy, state, and plan. GoodRx prices reflect coupon pricing available as of early 2026. Always verify current pricing at your pharmacy.</em></p>

<h2 id="inflation-reduction-act">2. The $35 Medicare cap (Inflation Reduction Act)</h2>

<p>The Inflation Reduction Act of 2022 created a $35/month per covered insulin cap for <strong>Medicare Part D beneficiaries</strong>, effective January 1, 2023. Key details:</p>

<ul>
    <li><strong>Who qualifies:</strong> All Medicare Part D enrollees — no income test, no application required</li>
    <li><strong>Which insulins:</strong> All covered insulin products in your Part D plan's formulary. If your insulin is on the formulary, your copay is capped at $35/month per product.</li>
    <li><strong>Deductible phase:</strong> The $35 cap applies even during the deductible phase — you never pay the full list price even before your deductible is met</li>
    <li><strong>Per product:</strong> If you use two insulins (e.g., rapid-acting and long-acting), each is capped at $35/month separately</li>
    <li><strong>Medicare Advantage:</strong> Part C (Medicare Advantage) plans that include Part D drug coverage are also required to apply the $35 cap</li>
</ul>

<p>If you are being charged more than $35/month for a covered insulin under Medicare Part D, contact your plan and ask them to apply the Inflation Reduction Act cap. If they refuse, file a complaint with CMS at 1-800-MEDICARE.</p>

<h2 id="aca-plans">3. ACA marketplace insulin coverage</h2>

<p>Under rules that took effect for plan years beginning in 2023, most ACA marketplace plans must cover at least one insulin product in each of the following categories at no more than $35/month per covered insulin:</p>

<ul>
    <li>Rapid-acting insulin (e.g., Humalog, NovoLog, or biosimilar equivalent)</li>
    <li>Short-acting insulin (Regular human insulin)</li>
    <li>Intermediate-acting insulin (NPH)</li>
    <li>Long-acting insulin (e.g., Lantus, Basaglar, or biosimilar)</li>
    <li>Pre-mixed insulin combinations</li>
</ul>

<p>Key caveats:</p>
<ul>
    <li>The cap applies to <em>covered</em> insulins on your plan's formulary — your plan may cover a biosimilar but not a specific brand-name product at the $35 cap rate</li>
    <li>The $35 applies per benefit period (typically per 30-day supply), not per vial — if you use more than one vial per month, the cap still applies to the total monthly supply</li>
    <li>Some grandfathered or transitional plans may not be subject to this requirement — check with your plan</li>
</ul>

<div class="key-takeaway">
    <strong>Read your formulary before your prescription is filled.</strong> The specific insulin covered at the $35 cap rate may differ from what you've been prescribed. Ask your pharmacist which covered insulins qualify — then ask your doctor if switching is clinically appropriate.
</div>

<h2 id="manufacturer-programs">4. Manufacturer savings programs</h2>

<p>All three major insulin manufacturers operate patient assistance programs. These programs provide insulin free or at a steep discount to qualifying patients:</p>

<h3>Eli Lilly: Lilly Insulin Value Program</h3>
<ul>
    <li><strong>Cost:</strong> $35/month per prescription, regardless of quantity needed (up to a cap)</li>
    <li><strong>Eligibility:</strong> US residents, including insured patients who are paying out of pocket or have insurance that doesn't cover insulin</li>
    <li><strong>Products covered:</strong> Humalog, Basaglar, Rezvoglar, and other Lilly insulins</li>
    <li><strong>How to apply:</strong> insulinaffordability.com or at participating pharmacies</li>
    <li><strong>Income limit:</strong> None for the $35 program; additional free drug programs available for lower-income patients</li>
</ul>

<h3>Novo Nordisk: Patient Assistance Program</h3>
<ul>
    <li><strong>Products covered:</strong> NovoLog, Levemir, Tresiba, Victoza, and others</li>
    <li><strong>Eligibility:</strong> Uninsured or underinsured US residents who meet income criteria (typically under 400% FPL)</li>
    <li><strong>How to apply:</strong> novonordisk-us.com/patients/patient-assistance.html</li>
    <li><strong>For insured patients:</strong> NovoCare savings cards available that cap copays</li>
</ul>

<h3>Sanofi: Insulins Valyou Savings Program</h3>
<ul>
    <li><strong>Products covered:</strong> Lantus, Toujeo, Admelog, Apidra</li>
    <li><strong>Cost:</strong> As low as $99/month for qualifying patients, with free drug available for very low-income patients</li>
    <li><strong>How to apply:</strong> insulinsvalyou.com</li>
    <li><strong>Income limit:</strong> Generally under 400% FPL for the savings program; free drug for patients below 250% FPL</li>
</ul>

<h2 id="walmart-otc">5. Walmart ReliOn and over-the-counter options</h2>

<p>Walmart pharmacies sell two insulin products over the counter — no prescription required — for approximately <strong>$25 per vial</strong>:</p>

<ul>
    <li><strong>ReliOn Regular (R):</strong> Short-acting human insulin; used for mealtime dosing; slower onset and longer duration than modern rapid-acting analogs</li>
    <li><strong>ReliOn NPH (N):</strong> Intermediate-acting human insulin; used for background insulin coverage; different dosing profile than long-acting analogs like Lantus</li>
</ul>

<p><strong>Important warnings about OTC human insulin:</strong></p>
<ul>
    <li>Human insulin (R and NPH) has a different onset, peak, and duration than modern analog insulins (like Humalog and Lantus) — dosing protocols are different</li>
    <li>People with Type 1 diabetes should only switch insulin types under physician supervision</li>
    <li>Syringes for use with vials must be U-100 syringes — available at pharmacies without a prescription in most states</li>
    <li>For many Type 2 patients on a simple regimen, ReliOn may be clinically appropriate — but confirm with your provider first</li>
</ul>

<h2 id="biosimilars">6. Biosimilar insulins: cheaper alternatives</h2>

<p>Biosimilar insulins have been approved by the FDA and are therapeutically interchangeable with the brand-name products they are based on. They typically cost 40–65% less at list price, and even more with discounts:</p>

<table>
    <thead>
        <tr><th>Biosimilar</th><th>Reference product</th><th>FDA status</th><th>Approx. GoodRx price</th></tr>
    </thead>
    <tbody>
        <tr><td>Rezvoglar (insulin glargine-aglr)</td><td>Lantus (glargine)</td><td>Interchangeable biosimilar</td><td>$30–$60/vial</td></tr>
        <tr><td>Semglee (insulin glargine-yfgn)</td><td>Lantus (glargine)</td><td>Interchangeable biosimilar</td><td>$28–$55/vial</td></tr>
        <tr><td>Insulin lispro (authorized generic)</td><td>Humalog</td><td>Authorized generic</td><td>$35–$65/vial</td></tr>
        <tr><td>Insulin aspart (authorized generic)</td><td>NovoLog</td><td>Authorized generic</td><td>$40–$70/vial</td></tr>
    </tbody>
</table>

<p>If your formulary places brand-name insulin in a higher tier (higher copay) than a biosimilar equivalent, ask your doctor to prescribe the biosimilar. They are interchangeable — your pharmacist can substitute the biosimilar for the brand name in most states without a new prescription.</p>

<h2 id="state-laws">7. State insulin cost caps</h2>

<p>Several states have enacted insulin cost caps for state-regulated insurance plans:</p>

<ul>
    <li><strong>California:</strong> <a href="https://california.public.law/codes/health_and_safety_code_section_1367.51" target="_blank" rel="noopener">$35 cap for a 30-day supply</a> of an insulin drug in state-regulated health plans</li>
    <li><strong>Colorado:</strong> <a href="https://colorado.public.law/statutes/crs_10-16-151" target="_blank" rel="noopener">$100 cap on all your covered insulin</a> for a 30-day supply</li>
    <li><strong>New York:</strong> <a href="https://newyork.public.law/laws/n.y._insurance_law_section_3216" target="_blank" rel="noopener">no copay, deductible or coinsurance</a> for covered insulin in state-regulated plans</li>
    <li><strong>Illinois, Maine, New Hampshire, and Virginia:</strong> 30-day caps of <a href="https://www.ilga.gov/documents/legislation/ilcs/documents/021500050K356z.41.htm" target="_blank" rel="noopener">$35 in Illinois</a> (adjusted each year for inflation), <a href="https://legislature.maine.gov/statutes/24-A/title24-Asec4317-C.html" target="_blank" rel="noopener">$35 per prescription in Maine</a>, <a href="https://gc.nh.gov/rsa/html/XXXVII/415/415-6-e.htm" target="_blank" rel="noopener">$30 per prescription in New Hampshire</a>, and <a href="https://law.lis.virginia.gov/vacode/title38.2/chapter34/section38.2-3407.15:5/" target="_blank" rel="noopener">$35 in total in Virginia</a></li>
</ul>

<p>Note: These state laws apply to <em>state-regulated</em> insurance plans — primarily individual and small group plans sold in the state. They do not apply to self-insured employer plans (which are regulated by federal ERISA law, not state law), which cover 71% of insured workers (KFF, 2026).</p>

<h2 id="fighting-denials">8. How to fight an insurance denial for insulin</h2>

<p>Insulin denials often cite "not medically necessary," "not on formulary," or "step therapy required." Here is how to fight back:</p>

<ol>
    <li><strong>Check your formulary first.</strong> Log into your insurance portal and look up your specific insulin. If a biosimilar or alternative is covered at a lower tier, ask your doctor if switching is clinically appropriate — this is the fastest path.</li>
    <li><strong>File an exception request.</strong> If your specific insulin isn't covered or is placed at a high cost-sharing tier, your doctor can file a formulary exception request stating why the covered alternative is not clinically appropriate for you. For insulin, this often succeeds when documented by an endocrinologist.</li>
    <li><strong>Challenge step therapy.</strong> If your insurer requires you to try a different insulin first (step therapy), your doctor can request a step therapy override by documenting: (a) you have already tried the required alternative, (b) it was ineffective or caused adverse effects, or (c) starting with the alternative would be clinically contraindicated.</li>
    <li><strong>Internal appeal.</strong> If the exception or override is denied, file a formal internal appeal. You have 180 days from a denial. Your appeal should include a letter of medical necessity from your endocrinologist and any relevant clinical documentation.</li>
    <li><strong>External review.</strong> After exhausting internal appeals, request independent external review. For insulin denials tied to life-sustaining medication, most states and plans allow expedited external review within 72 hours.</li>
</ol>

<p>If you've received a bill for insulin-related care, <a href="/fight-debt">upload it to BillKarma</a> to check for errors before paying.</p>

{_embed(mode="cost", title="Check what your diabetes care should cost", subtitle="Look up Medicare rates for any CPT code — including office visits, lab work, and supplies.")}

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How much does insulin cost per month in 2026?</h3>
        <p>Medicare Part D enrollees: $35/month cap. ACA marketplace plans: $35/month for covered insulins. Uninsured with manufacturer programs: $35–$99/month. Uninsured without any programs: $100–$300+ per vial at list price. Walmart ReliOn human insulin (older formulation): $25/vial OTC. Biosimilars with GoodRx: $28–$70/vial.</p>
    </div>

    <div class="faq-item">
        <h3>Does the $35 insulin cap apply to me if I'm not on Medicare?</h3>
        <p>If you have an ACA marketplace plan, most plans must cover at least one insulin per category at $35/month. If you have an employer-sponsored plan, the $35 cap is not federally required — but many employers have voluntarily adopted it. Check your plan's Summary of Benefits or call member services. For employer plans that haven't adopted a cap, manufacturer savings programs are the next option.</p>
    </div>

    <div class="faq-item">
        <h3>Can I switch from Lantus to a biosimilar to save money?</h3>
        <p>Rezvoglar and Semglee are FDA-approved interchangeable biosimilars to Lantus — meaning your pharmacist can substitute either for Lantus without a new prescription in most states. They have the same active ingredient (insulin glargine) and are clinically equivalent. The list price is 40–65% lower. If your plan covers a biosimilar at a lower cost-sharing tier, this is a straightforward way to reduce your monthly cost.</p>
    </div>

    <div class="faq-item">
        <h3>What is the Lilly Insulin Value Program?</h3>
        <p>Eli Lilly's program caps out-of-pocket costs for its insulins (Humalog, Basaglar, Rezvoglar, and others) at $35/month per prescription for US residents — regardless of insurance status. There is no income limit for the $35 program. Apply at insulinaffordability.com or ask your pharmacist to run the Lilly savings card.</p>
    </div>

    <div class="faq-item">
        <h3>Can insulin billing errors cause me to be overcharged?</h3>
        <p>Yes. If you've received a medical bill involving insulin or diabetes management, review the itemized charges carefully. Upload your bill to BillKarma to check for errors before paying.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.kff.org/medicare/out-of-pocket-costs-for-insulin-among-people-with-medicare-decreased-by-half-between-2020-and-2024/" target="_blank" rel="noopener">KFF: Out-of-Pocket Insulin Costs for People with Medicare</a></li>
    <li><a href="https://www.fda.gov/drugs/biosimilars/biosimilar-product-information" target="_blank" rel="noopener">FDA: Biosimilar Product Information — Insulin Products</a></li>
    <li><a href="https://insulinaffordability.com/" target="_blank" rel="noopener">Eli Lilly: Insulin Value Program</a></li>
    <li><a href="https://www.novocare.com/" target="_blank" rel="noopener">Novo Nordisk: NovoCare</a></li>
    <li><a href="https://insulinsvalyou.com/" target="_blank" rel="noopener">Sanofi: Insulins Valyou Savings Program</a></li>
    <li><a href="https://www.cms.gov/medicare/payment/fee-schedules/physician" target="_blank" rel="noopener">CMS Medicare Physician Fee Schedule (2026)</a></li>
    <li><a href="https://california.public.law/codes/health_and_safety_code_section_1367.51" target="_blank" rel="noopener">California Health and Safety Code 1367.51</a></li>
    <li><a href="https://colorado.public.law/statutes/crs_10-16-151" target="_blank" rel="noopener">Colorado Revised Statutes 10-16-151</a></li>
    <li><a href="https://newyork.public.law/laws/n.y._insurance_law_section_3216" target="_blank" rel="noopener">New York Insurance Law 3216</a></li>
    <li><a href="https://www.ilga.gov/documents/legislation/ilcs/documents/021500050K356z.41.htm" target="_blank" rel="noopener">Illinois Insurance Code 356z.41</a></li>
    <li><a href="https://legislature.maine.gov/statutes/24-A/title24-Asec4317-C.html" target="_blank" rel="noopener">Maine Title 24-A, section 4317-C</a></li>
    <li><a href="https://gc.nh.gov/rsa/html/XXXVII/415/415-6-e.htm" target="_blank" rel="noopener">New Hampshire RSA 415:6-e</a></li>
    <li><a href="https://law.lis.virginia.gov/vacode/title38.2/chapter34/section38.2-3407.15:5/" target="_blank" rel="noopener">Code of Virginia 38.2-3407.15:5</a></li>
</ul>
""",
})
