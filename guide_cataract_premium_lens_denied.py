"""Guide: Cataract Surgery or Premium Lens Denied? What to Do."""

from guides import register

register("cataract-premium-lens-denied", {
    "title": "Cataract Surgery or Premium Lens Denied? What to Do",
    "meta_description": "Cataract surgery denied, or billed extra for a premium lens? What plans check, what Medicare lets you be charged, what you must be told, and how to appeal.",
    "published": "2026-12-18",
    "reviewed_on": "2026-12-18",
    "author": "BillKarma Team",
    "category": "Appeals & Disputes",
    "faqs": [
        {
            "q": "Why would insurance deny cataract surgery?",
            "a": "Usually because the records did not show that the cataract is impairing your vision enough to meet the plan's criteria. Many policies look at best-corrected vision, glare testing, and how your vision limits daily tasks like reading or driving. Missing measurements are a common cause, and they can often be sent on appeal.",
        },
        {
            "q": "Does Medicare pay for a premium lens?",
            "a": "Medicare covers cataract surgery with a conventional lens. If you ask for a presbyopia-correcting or astigmatism-correcting lens, CMS rulings let the facility and doctor charge you for the part of their charges that exceeds what they charge for a conventional lens. Medicare still pays its share for the cataract surgery itself.",
        },
        {
            "q": "Can my eye surgeon require me to buy a premium lens?",
            "a": "Not under Medicare's rules. CMS's manual says the physician and facility may not require a patient to request a presbyopia-correcting or astigmatism-correcting lens as a condition of doing the cataract surgery, and may not charge for one unless the patient asks for it.",
        },
        {
            "q": "What is the V2787 or V2788 line on my Medicare notice?",
            "a": "Those codes report the extra, non-covered charges for an astigmatism-correcting lens (V2787) or a presbyopia-correcting lens (V2788). Medicare denies those lines as non-covered, often with reason code 96. That denial is expected and is usually not something to appeal, but check that you agreed to the upgrade and its price.",
        },
    ],
    "body": """
<p class="lead">Two different problems land people here. Some are told their plan <strong>denied cataract surgery</strong> because the records did not show the cataract limits their vision enough. Others had the surgery approved but were <strong>billed extra for a premium lens</strong> and want to know if that is allowed. The first is often fixable on appeal. The second follows specific Medicare rules, explained below.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#why-denied">Why plans deny cataract surgery</a></li>
        <li><a href="#criteria">What coverage policies usually ask for</a></li>
        <li><a href="#premium">Premium lenses: what you can be charged</a></li>
        <li><a href="#gather">What to gather</a></li>
        <li><a href="#doctor-letter">What the eye doctor&rsquo;s letter should say</a></li>
        <li><a href="#steps">What to do, step by step</a></li>
        <li><a href="#deadlines">Deadlines and the rules behind them</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<p>For prices, see our <a href="/guides/cataract-surgery-cost/">cataract surgery cost guide</a> and the code page for <a href="/guides/cpt-66984-cataract-surgery/">CPT 66984</a>. This guide covers what to do after a denial or a surprise lens charge.</p>

<h2 id="why-denied">1. Why plans deny cataract surgery</h2>

<ul>
    <li><strong>Vision not impaired enough on paper.</strong> The records did not include the measurements or the description of daily limits the policy asks for. On an EOB this often shows as <a href="/denial-codes/co-50/">CO-50</a>.</li>
    <li><strong>Another eye condition.</strong> The reviewer thought something else, like macular degeneration, explains the vision loss.</li>
    <li><strong>No prior authorization</strong>, if your plan requires it (<a href="/denial-codes/co-197/">CO-197</a>).</li>
    <li><strong>The premium lens part is not covered.</strong> This is a coverage limit, not a medical necessity judgment. It often shows as <a href="/denial-codes/co-96/">CO-96</a> (non-covered charge) or <a href="/denial-codes/pr-204/">PR-204</a>.</li>
</ul>

<h2 id="criteria">2. What coverage policies usually ask for</h2>

<p>Many plans ask for a best-corrected visual acuity measurement, glare testing in some cases, a description of how the cataract limits daily tasks, and a note that surgery is expected to help. Ask your plan for its actual policy. For job-based plans, the denial must give you any internal rule or criterion it relied on, or say you can get a copy free (29 CFR 2560.503-1(g)(1)(v)).</p>

<p><strong>A Medicare example.</strong> Medicare contractors publish local coverage determinations, and criteria can differ by region. CGS&rsquo;s Cataract Extraction policy (L33954), used in Kentucky and Ohio, asks for impaired vision from cataract that reduces your ability to carry out daily activities, such as reading, watching television or driving. It lists a best-corrected acuity of 20/50 or worse, or glare testing that lowers acuity by two lines. For acuity of 20/40 or better, it requires substantial documentation of medical necessity. It also asks that other eye disease not be the main cause, that significant improvement be expected, and that you were told the risks, benefits and alternatives.</p>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>A cataract surgery denial usually means a measurement or a description of daily limits was missing. Ask your eye doctor&rsquo;s office to send the best-corrected acuity, any glare test, and notes on what you can no longer do.</p>
</div>

<h2 id="premium">3. Premium lenses: what you can be charged</h2>

<p>Medicare.gov says Medicare may cover cataract surgery that implants a conventional lens, plus one pair of eyeglasses with standard frames, or one set of contact lenses, after each surgery with a lens implant. After the Part B deductible, you generally pay 20% of the Medicare-approved amount.</p>

<p>Two CMS rulings cover premium lenses:</p>

<ul>
    <li><strong>CMS Ruling 05-01 (2005)</strong> covers presbyopia-correcting lenses, which aim to give near and distance vision.</li>
    <li><strong>CMS Ruling 1536-R (2007)</strong> covers astigmatism-correcting lenses.</li>
</ul>

<p>Under both, if you <strong>ask for</strong> a premium lens, you are responsible for the part of the facility and physician charges that exceeds their charges for a conventional lens, including extra fitting and vision testing. Medicare still pays for the cataract surgery as if a conventional lens were used.</p>

<p>CMS&rsquo;s claims manual adds rules on what you must be told (Chapter 32, sections 120.3 and 120.4):</p>

<ul>
    <li>Before the surgery, the facility and the physician must tell you that Medicare will not pay for services specific to the premium function of the lens.</li>
    <li>They are not required to give you an Advance Beneficiary Notice, but CMS strongly encourages a written Notice of Exclusion from Medicare Benefits.</li>
    <li>They may not charge for a premium lens unless you asked for it.</li>
    <li>They may not require you to choose a premium lens as a condition of doing your cataract surgery.</li>
</ul>

<p>The extra charges are billed with code V2787 (astigmatism) or V2788 (presbyopia), and Medicare denies those lines as non-covered. If you were charged for an upgrade you did not ask for, or were told surgery depended on buying one, raise it with the practice in writing and report it to Medicare.</p>

<p>Private plans set their own rules for lens upgrades. Read your plan documents and ask the plan in writing what it pays toward a premium lens.</p>

<h2 id="gather">4. What to gather</h2>

<ul>
    <li>The denial letter, EOB or Medicare Summary Notice</li>
    <li>The plan&rsquo;s cataract surgery policy (ask for a free copy)</li>
    <li>Eye exam notes with best-corrected visual acuity for each eye</li>
    <li>Any glare testing results</li>
    <li>Notes on daily limits, such as trouble driving at night or reading</li>
    <li>Notes on other eye conditions and why the cataract is the main problem</li>
    <li>For a lens charge: any notice or estimate you signed, and the itemized bill</li>
</ul>

<h2 id="doctor-letter">5. What the eye doctor&rsquo;s letter should say</h2>

<ul>
    <li>Your diagnosis and best-corrected acuity, and glare test results if done</li>
    <li>How your vision limits daily activities</li>
    <li>Why the cataract, not another condition, is the main cause</li>
    <li>That surgery is expected to improve your vision and function</li>
    <li>An answer to each reason in the denial</li>
</ul>

<p>See our <a href="/guides/letter-of-medical-necessity/">letter of medical necessity guide</a> for a template.</p>

<h2 id="steps">6. What to do, step by step</h2>

<ol>
    <li><strong>Read the denial.</strong> Is it the surgery, or only the premium lens part?</li>
    <li><strong>Request the criteria</strong> the plan used, in writing.</li>
    <li><strong>Call your eye doctor&rsquo;s office.</strong> Ask whether the plan got the acuity and glare results. Many denials are fixed by sending them.</li>
    <li><strong>File the internal appeal</strong> with a cover letter, the doctor&rsquo;s letter and records.</li>
    <li><strong>For a premium lens bill,</strong> compare the charge to what you agreed to in writing before surgery.</li>
    <li><strong>Request external review</strong> if the plan upholds a medical necessity denial. See <a href="/guides/internal-appeal-vs-external-review/">internal appeal vs. external review</a>.</li>
</ol>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your denial letter, EOB or Medicare notice and BillKarma&rsquo;s free check reads the reason and the codes, and shows what the denial means, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="deadlines">7. Deadlines and the rules behind them</h2>

<ul>
    <li><strong>Job-based and most individual plans:</strong> at least <strong>180 days</strong> after you receive the denial (29 CFR 2560.503-1(h)(3)(i); 45 CFR 147.136). With one appeal level, the plan decides within 30 days for surgery not yet done and 60 days after surgery (29 CFR 2560.503-1(i)(2)).</li>
    <li><strong>External review:</strong> generally within <strong>4 months</strong> after the final internal denial; standard decisions within 45 days (45 CFR 147.136; HealthCare.gov).</li>
    <li><strong>Medicare Advantage:</strong> within <strong>65 days</strong> from the date on the denial notice (Medicare.gov). See <a href="/guides/medicare-advantage-denial-appeal/">Medicare Advantage denial appeals</a>.</li>
    <li><strong>Original Medicare:</strong> by the date on your Medicare Summary Notice (Medicare.gov).</li>
    <li><strong>Medicaid managed care:</strong> generally <strong>60 days</strong> from the notice date (42 CFR 438.402(c)(2)(ii)).</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Appeal a surgery denial with the missing measurements. Question a premium lens charge with the rules on asking first and telling you first. For the general process, see <a href="/guides/how-to-appeal-insurance-denial/">how to appeal a health insurance denial</a>.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Why would insurance deny cataract surgery?</h3>
        <p>Usually because the records did not show that the cataract is impairing your vision enough to meet the plan&rsquo;s criteria. Many policies look at best-corrected vision, glare testing, and how your vision limits daily tasks like reading or driving. Missing measurements are a common cause, and they can often be sent on appeal.</p>
    </div>
    <div class="faq-item">
        <h3>Does Medicare pay for a premium lens?</h3>
        <p>Medicare covers cataract surgery with a conventional lens. If you ask for a presbyopia-correcting or astigmatism-correcting lens, CMS rulings let the facility and doctor charge you for the part of their charges that exceeds what they charge for a conventional lens. Medicare still pays its share for the cataract surgery itself.</p>
    </div>
    <div class="faq-item">
        <h3>Can my eye surgeon require me to buy a premium lens?</h3>
        <p>Not under Medicare&rsquo;s rules. CMS&rsquo;s manual says the physician and facility may not require a patient to request a presbyopia-correcting or astigmatism-correcting lens as a condition of doing the cataract surgery, and may not charge for one unless the patient asks for it.</p>
    </div>
    <div class="faq-item">
        <h3>What is the V2787 or V2788 line on my Medicare notice?</h3>
        <p>Those codes report the extra, non-covered charges for an astigmatism-correcting lens (V2787) or a presbyopia-correcting lens (V2788). Medicare denies those lines as non-covered, often with reason code 96. That denial is expected and is usually not something to appeal, but check that you agreed to the upgrade and its price.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.medicare.gov/coverage/cataract-surgery" target="_blank" rel="noopener">Medicare.gov &mdash; Cataract surgery</a></li>
    <li><a href="https://cms.gov/rulings/downloads/CMSR0501.pdf" target="_blank" rel="noopener">CMS &mdash; Ruling 05-01, Presbyopia-Correcting Intraocular Lenses (May 3, 2005)</a></li>
    <li><a href="https://cms.gov/rulings/downloads/CMS1536R.pdf" target="_blank" rel="noopener">CMS &mdash; Ruling 1536-R, Astigmatism-Correcting Intraocular Lenses (2007)</a></li>
    <li><a href="https://www.cms.gov/medicare/medicare-fee-for-service-payment/hospitaloutpatientpps/downloads/pciol-aciol.pdf" target="_blank" rel="noopener">CMS &mdash; CMS Recognized Presbyopia-Correcting and Astigmatism-Correcting IOLs</a></li>
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c32.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, Chapter 32 (sections 120&ndash;120.4)</a></li>
    <li><a href="https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdId=33954" target="_blank" rel="noopener">CMS Medicare Coverage Database &mdash; LCD L33954, Cataract Extraction (CGS)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener">29 CFR 2560.503-1 &mdash; Claims procedure (via Cornell LII)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener">45 CFR 147.136 &mdash; Internal claims and appeals and external review processes (via Cornell LII)</a></li>
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/external-review/" target="_blank" rel="noopener">HealthCare.gov &mdash; External review</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Medicare health plans</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Original Medicare</a></li>
    <li><a href="https://ecfr.io/Title-42/Section-438.402" target="_blank" rel="noopener">42 CFR 438.402 &mdash; Medicaid managed care grievance and appeal system</a></li>
</ul>
""",
})
