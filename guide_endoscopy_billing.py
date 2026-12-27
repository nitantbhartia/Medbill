"""Guide: Endoscopy Billing Explained: Costs, Codes, and Common Errors (2026)."""

from guides import register, _embed

register("endoscopy-billing", {
    "title": "Endoscopy Billing: Costs, Codes & Common Errors (2026)",
    "meta_description": 'Upper endoscopy billing: CPT codes, the separate bills to expect, why it usually is not free preventive care, and how to check for errors.',
    "published": "2026-04-05",
    "reviewed_on": "2026-12-26",
    "author": "BillKarma Team",
    "category": "Billing Basics",
    "faqs": [
        {
            "q": 'How much does an upper endoscopy (EGD) cost?',
            "a": 'It depends on the site, your plan and what is done during the scope. Ask the facility and doctor for a written estimate, including anesthesia and pathology.',
        },
        {
            "q": 'Is an upper endoscopy free preventive care?',
            "a": 'Usually you should not expect it to be. Upper endoscopy is not on the US Preventive Services Task Force list of A and B recommendations that drives free preventive coverage. You may owe your deductible and coinsurance even if no biopsy is taken. Ask your plan.',
        },
        {
            "q": 'What is the difference between a diagnostic EGD and one with a procedure?',
            "a": 'A diagnostic EGD (43235) only looks. If a biopsy (43239), snare removal (43251) or another treatment is done, the bill uses the code for that. A separate diagnostic charge for the same session is worth questioning.',
        },
        {
            "q": 'Will I get more than one bill?',
            "a": 'Often. The facility, gastroenterologist, anesthesia provider and pathologist can each bill.',
        },
        {
            "q": 'Can an out-of-network anesthesiologist or pathologist balance bill me?',
            "a": 'At an in-network facility, federal rules bar balance billing for anesthesiology and pathology, and you cannot be asked to waive that protection for them. You still owe in-network cost-sharing.',
        },
    ],
    "body": f"""
<p class="lead">An upper endoscopy (EGD) can bring several bills. It also usually is not covered as free preventive care, so a bill after a &ldquo;routine&rdquo; scope is not by itself an error.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#whats-on-bill">What is on the bill</a></li>
        <li><a href="#cpt-codes">EGD codes</a></li>
        <li><a href="#preventive-trap">Why it is usually not free preventive care</a></li>
        <li><a href="#anesthesia-pathology">Anesthesia and pathology</a></li>
        <li><a href="#hospital-vs-asc">Hospital or surgery center</a></li>
        <li><a href="#dispute">How to check and dispute charges</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
    </ol>
</nav>

<h2 id="whats-on-bill">1. What is on the bill</h2>

<ul>
    <li><strong>Facility fee</strong> from the hospital or surgery center</li>
    <li><strong>Gastroenterologist fee</strong></li>
    <li><strong>Anesthesia fee</strong>, if a separate provider gave sedation</li>
    <li><strong>Pathology fee</strong>, if tissue was removed</li>
</ul>

<h2 id="cpt-codes">2. EGD codes</h2>

<table>
    <thead><tr><th>CPT code</th><th>What it means</th></tr></thead>
    <tbody>
        <tr><td>43235</td><td>Diagnostic EGD, looking only</td></tr>
        <tr><td>43239</td><td>EGD with biopsy</td></tr>
        <tr><td>43247</td><td>EGD with foreign body removal</td></tr>
        <tr><td>43251</td><td>EGD with snare removal of a polyp or growth</td></tr>
    </tbody>
</table>

<p>Other codes cover dilation and other treatments. More than one code can be correct when different things were done, so compare them with your procedure report.</p>

{_embed(mode="cost", cpt="43239", title="Upper Endoscopy with Biopsy", subtitle="CPT 43239 &mdash; Compare costs at hospitals near you")}

<h2 id="preventive-trap">3. Why it is usually not free preventive care</h2>

<p>Many plans must cover a <a href="https://www.healthcare.gov/coverage/preventive-care-benefits/" target="_blank" rel="noopener">set of preventive services at no cost</a> when you stay in network. Upper endoscopy is <a href="https://uspstf.ahrq.gov/uspstf/recommendation-topics/uspstf-a-and-b-recommendations" target="_blank" rel="noopener">not on the Task Force&rsquo;s A and B list</a>. That means a scope for reflux, Barrett&rsquo;s esophagus surveillance or celiac disease can be subject to your deductible and coinsurance, with or without a biopsy. Some plans may cover more, so read your plan and call before the procedure.</p>

<p>Colonoscopy is different: colorectal cancer screening <a href="https://uspstf.ahrq.gov/uspstf/recommendation-topics/uspstf-a-and-b-recommendations" target="_blank" rel="noopener">is on the list</a>. Original Medicare has its own rule: you pay nothing for a screening colonoscopy, but <a href="https://www.medicare.gov/coverage/colonoscopies" target="_blank" rel="noopener">15% if a polyp or tissue is removed</a>. See our <a href="/guides/colonoscopy-billing/">colonoscopy billing guide</a>.</p>

<h2 id="anesthesia-pathology">4. Anesthesia and pathology</h2>

<p>At an in-network facility, <a href="https://www.law.cornell.edu/cfr/text/45/149.420" target="_blank" rel="noopener">anesthesiology and pathology providers cannot ask you to waive surprise billing protections</a>. If an out-of-network provider balance bills you, send the bill to your insurer and cite the No Surprises Act. You still owe your in-network share.</p>

<h2 id="hospital-vs-asc">5. Hospital or surgery center</h2>

<p>Ask your gastroenterologist whether a surgery center is safe for you, then compare written estimates. With Original Medicare you generally pay <a href="https://www.medicare.gov/coverage/ambulatory-surgical-centers" target="_blank" rel="noopener">20% of the approved amount at a surgery center</a> after the Part B deductible. At a hospital outpatient department you generally pay <a href="https://www.medicare.gov/coverage/outpatient-medical-surgical-services-supplies" target="_blank" rel="noopener">20% for doctor services plus a copayment to the hospital</a>. Compare facilities in our <a href="/hospitals/">hospital directory</a>.</p>

<h2 id="dispute">6. How to check and dispute charges</h2>

<ol>
    <li>Ask for the itemized bill from each provider and your procedure report.</li>
    <li>Check that the codes match what was done and that nothing is listed twice.</li>
    <li>If you see both 43235 and 43239 for one session, ask the billing office to review it.</li>
    <li>If the plan processed a claim in a way you disagree with, file an appeal.</li>
</ol>

<p>See our <a href="/guides/dispute-bill/">dispute guide</a>, or <a href="/scan">upload your bill to BillKarma</a>.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How much does an upper endoscopy (EGD) cost?</h3>
        <p>It depends on the site, your plan and what is done during the scope. Ask the facility and doctor for a written estimate, including anesthesia and pathology.</p>
    </div>
    <div class="faq-item">
        <h3>Is an upper endoscopy free preventive care?</h3>
        <p>Usually you should not expect it to be. Upper endoscopy is not on the US Preventive Services Task Force list of A and B recommendations that drives free preventive coverage. You may owe your deductible and coinsurance even if no biopsy is taken. Ask your plan.</p>
    </div>
    <div class="faq-item">
        <h3>What is the difference between a diagnostic EGD and one with a procedure?</h3>
        <p>A diagnostic EGD (43235) only looks. If a biopsy (43239), snare removal (43251) or another treatment is done, the bill uses the code for that. A separate diagnostic charge for the same session is worth questioning.</p>
    </div>
    <div class="faq-item">
        <h3>Will I get more than one bill?</h3>
        <p>Often. The facility, gastroenterologist, anesthesia provider and pathologist can each bill.</p>
    </div>
    <div class="faq-item">
        <h3>Can an out-of-network anesthesiologist or pathologist balance bill me?</h3>
        <p>At an in-network facility, federal rules bar balance billing for anesthesiology and pathology, and you cannot be asked to waive that protection for them. You still owe in-network cost-sharing.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://uspstf.ahrq.gov/uspstf/recommendation-topics/uspstf-a-and-b-recommendations" target="_blank" rel="noopener">USPSTF: A and B recommendations</a></li>
    <li><a href="https://www.healthcare.gov/coverage/preventive-care-benefits/" target="_blank" rel="noopener">HealthCare.gov: Preventive care benefits</a></li>
    <li><a href="https://www.medicare.gov/coverage/ambulatory-surgical-centers" target="_blank" rel="noopener">Medicare.gov: Ambulatory surgical centers</a></li>
    <li><a href="https://www.medicare.gov/coverage/outpatient-medical-surgical-services-supplies" target="_blank" rel="noopener">Medicare.gov: Outpatient surgery costs</a></li>
    <li><a href="https://www.medicare.gov/coverage/colonoscopies" target="_blank" rel="noopener">Medicare.gov: Colonoscopies</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/149.420" target="_blank" rel="noopener">45 CFR 149.420: Services where surprise billing protections cannot be waived</a></li>
    <li><a href="https://www.cms.gov/newsroom/fact-sheets/no-surprises-understand-your-rights-against-surprise-medical-bills" target="_blank" rel="noopener">CMS: No Surprises Act</a></li>
</ul>
""",
})
