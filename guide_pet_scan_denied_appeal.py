"""Guide: PET Scan Denied by Insurance? How to Appeal."""

from guides import register

register("pet-scan-denied-appeal", {
    "title": "PET Scan Denied by Insurance? How to Appeal",
    "meta_description": "PET scan denied for prior auth, medical necessity or too many scans? How Medicare's PET rules and imaging reviews work, what to gather, and deadlines.",
    "published": "2026-12-18",
    "reviewed_on": "2026-12-18",
    "author": "BillKarma Team",
    "category": "Appeals & Disputes",
    "faqs": [
        {
            "q": "Why was my PET scan denied when my doctor ordered it?",
            "a": "Common reasons are that prior authorization was missing or denied, the plan's imaging criteria were not met, the plan wanted a CT or MRI first, or the plan thinks you have had too many scans. The denial letter should say which one. Ask for the criteria the plan used.",
        },
        {
            "q": "How many PET scans does Medicare cover for cancer?",
            "a": "Under NCD 220.6.17, Medicare nationally covers one FDG PET study to help set the initial treatment plan for cancer that is biopsy-proven or strongly suspected, and three FDG PET scans to guide later treatment after initial therapy ends. Coverage of more than three later scans is decided by the local Medicare contractor.",
        },
        {
            "q": "Who decides a PET scan prior authorization at my plan?",
            "a": "Many health plans use a radiology benefit manager, an outside company that reviews imaging requests using the plan's criteria. The denial may come on that company's letterhead, but you appeal to your health plan using the steps in the letter.",
        },
        {
            "q": "What if the scan was already done and then denied?",
            "a": "File an appeal and ask the provider to hold the bill while it is open. If the denial says prior authorization was missing, ask the imaging center or ordering office whether they requested it and for any reference number or fax receipt.",
        },
        {
            "q": "Does Medicare cover PSMA PET scans for prostate cancer?",
            "a": "Medicare's national FDG PET policy does not cover FDG PET for the initial treatment plan of prostate adenocarcinoma, but PSMA PET uses different drugs. Since 2013, local Medicare contractors can decide coverage of PET with radiopharmaceuticals for their FDA-approved cancer imaging uses.",
        },
    ],
    "body": """
<p class="lead">A PET scan denial usually means one of three things: the <strong>prior authorization</strong> was missing or turned down, the plan says the scan was <strong>not medically necessary</strong> under its imaging criteria, or you hit a <strong>limit on how many scans</strong> it pays for. Each one has a different fix. Find the reason in your letter or EOB, then ask the ordering doctor to answer that exact reason.</p>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#why-denied">Why PET scans get denied</a></li>
        <li><a href="#rbm">Who reviewed the request</a></li>
        <li><a href="#medicare">Medicare&rsquo;s PET rules</a></li>
        <li><a href="#steps">What to do, step by step</a></li>
        <li><a href="#gather">What to gather</a></li>
        <li><a href="#deadlines">Deadlines and their legal sources</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<p>For prices and what insurance usually pays, see our guides to <a href="/guides/pet-scan-cost/">PET scan costs</a> and <a href="/guides/psma-pet-scan-cost/">PSMA PET scan costs</a>. For CT and MRI denials, see <a href="/guides/mri-ct-scan-denied-insurance-appeal/">MRI or CT scan denied</a>.</p>

<h2 id="why-denied">1. Why PET scans get denied</h2>

<ul>
    <li><strong>No prior authorization.</strong> The scan was done without approval, or the plan has no record of the request. On an EOB this often shows as <a href="/denial-codes/co-197/">CO-197</a>. See <a href="/guides/claim-denied-no-prior-authorization/">claim denied for no prior authorization</a>.</li>
    <li><strong>Imaging criteria not met.</strong> The reviewer decided the scan did not fit the plan&rsquo;s criteria for your diagnosis. This may show as <a href="/denial-codes/co-50/">CO-50</a>.</li>
    <li><strong>Another test first.</strong> The plan wanted a CT, MRI or other test before a PET.</li>
    <li><strong>Frequency.</strong> The plan says you had too many scans, or too close together. This may show as <a href="/denial-codes/co-151/">CO-151</a>.</li>
    <li><strong>Diagnosis or use not covered.</strong> The diagnosis code on the claim is not one the plan covers PET for. See <a href="/denial-codes/co-167/">CO-167</a>.</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Many PET denials are paperwork problems: a missing authorization, a wrong diagnosis code, or records the reviewer never saw. Check those first, because they can often be fixed faster than a full medical necessity dispute.</p>
</div>

<h2 id="rbm">2. Who reviewed the request</h2>

<p>Many health plans hand imaging prior authorization to a <strong>radiology benefit manager</strong>, an outside company that reviews requests for advanced scans like PET, CT and MRI against the plan&rsquo;s criteria. The denial may come from that company. Your rights are still with your health plan: the appeal goes where your plan&rsquo;s letter says.</p>

<p>Many plans&rsquo; imaging criteria ask for a confirmed or strongly suspected diagnosis, the reason the scan will change treatment, the results of earlier imaging, and when your last PET was. Get your plan&rsquo;s actual imaging policy for PET. For job-based plans, the denial must include any internal rule or guideline relied on, or say you can get a copy free (29 CFR 2560.503-1(g)(1)(v)).</p>

<h2 id="medicare">3. Medicare&rsquo;s PET rules</h2>

<p>Medicare used to have an umbrella national coverage determination for PET, NCD 220.6. CMS removed it effective January 1, 2022. Uses not covered by another NCD in section 220.6 are now decided by the local Medicare Administrative Contractors, and criteria can differ by region.</p>

<p>For cancer, the main national rule is <strong>NCD 220.6.17, FDG PET for Oncologic Conditions</strong>:</p>

<ul>
    <li><strong>Initial treatment plan:</strong> Medicare nationally covers one FDG PET study for cancer that is biopsy-proven or strongly suspected, when the treating doctor needs it to decide whether you are a candidate for a procedure, where to do it, or how far the tumor has spread when treatment depends on that.</li>
    <li><strong>Later treatment:</strong> three FDG PET scans are nationally covered to guide treatment after initial therapy ends. Coverage of more than three is decided by the local contractor.</li>
    <li><strong>National non-coverage:</strong> the NCD does not cover FDG PET for the initial treatment plan of prostate adenocarcinoma, for diagnosing breast cancer or initial staging of underarm lymph nodes, for regional lymph nodes in melanoma, or for diagnosing cervical cancer.</li>
</ul>

<p>Scans that use other radiopharmaceuticals, such as PSMA PET for prostate cancer, follow different rules. CMS&rsquo;s revision history says that since 2013 local contractors may decide coverage of PET with radiopharmaceuticals for their FDA-approved cancer imaging uses.</p>

<p>If you have a Medicare Advantage plan, it may require prior authorization. See <a href="/guides/medicare-advantage-denial-appeal/">Medicare Advantage denial appeals</a>.</p>

<h2 id="steps">4. What to do, step by step</h2>

<ol>
    <li><strong>Read the denial</strong> for the reason, the reviewer and the deadline.</li>
    <li><strong>If prior authorization is the issue,</strong> ask the ordering office whether they requested it, and for any reference number. Some plans allow a retroactive review.</li>
    <li><strong>Ask for the plan&rsquo;s PET criteria</strong> and your claim file in writing.</li>
    <li><strong>Ask the ordering doctor for a peer-to-peer review</strong> with the plan&rsquo;s reviewer.</li>
    <li><strong>File the internal appeal</strong> with the doctor&rsquo;s letter and records. Our <a href="/guides/sample-appeal-letter-prior-authorization-denial/">sample prior authorization appeal letter</a> can help.</li>
    <li><strong>Ask for an expedited review</strong> if a delay could seriously harm your health, for example when treatment decisions are waiting on the scan.</li>
    <li><strong>Request external review</strong> if the plan says no again.</li>
    <li><strong>Ask the provider to hold the bill</strong> while the appeal is open.</li>
</ol>

<p>The ordering doctor&rsquo;s letter should make these points:</p>

<ul>
    <li>Your diagnosis and how it was confirmed or why it is strongly suspected</li>
    <li>The specific question the PET will answer</li>
    <li>How the result will change your treatment</li>
    <li>Why CT, MRI or other imaging already done is not enough</li>
    <li>Dates of earlier PET scans and what changed since</li>
    <li>The plan criteria you meet, one by one</li>
</ul>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your denial letter or EOB and BillKarma&rsquo;s free check reads the reason and the codes, and shows what the denial means, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="gather">5. What to gather</h2>

<ul>
    <li>The denial letter, EOB or Medicare Summary Notice</li>
    <li>The plan&rsquo;s PET or imaging criteria and the reviewer&rsquo;s name</li>
    <li>The order, with diagnosis codes</li>
    <li>Pathology, biopsy and earlier imaging reports</li>
    <li>Dates and results of any earlier PET scans</li>
    <li>Treatment notes showing how the scan affects your care</li>
    <li>Any prior authorization reference number or fax receipt</li>
    <li>A log of every call (date, name, reference number)</li>
</ul>

<h2 id="deadlines">6. Deadlines and their legal sources</h2>

<ul>
    <li><strong>Job-based and most individual plans:</strong> at least <strong>180 days</strong> after you receive the denial to file an internal appeal (29 CFR 2560.503-1(h)(3)(i)). With one appeal level, the plan decides within 72 hours if urgent, 30 days for a scan not yet done, or 60 days for a scan already done (29 CFR 2560.503-1(i)(2)).</li>
    <li><strong>External review:</strong> generally within <strong>4 months</strong> of the final internal denial; standard decisions within 45 days, expedited within 72 hours (45 CFR 147.136; HealthCare.gov).</li>
    <li><strong>Medicare Advantage:</strong> 65 days from the date on the plan&rsquo;s denial notice (Medicare.gov).</li>
    <li><strong>Original Medicare:</strong> by the date shown on your Medicare Summary Notice. See <a href="/guides/medicare-appeal-redetermination-levels/">Medicare appeal levels</a>.</li>
    <li><strong>Medicaid managed care:</strong> generally <strong>60 days</strong> from the notice (42 CFR 438.402(c)(2)(ii)); varies by state.</li>
</ul>

<div class="key-takeaway">
    <h3>Key takeaway</h3>
    <p>Write down your deadline today. For the general process, see <a href="/guides/how-to-appeal-insurance-denial/">how to appeal a health insurance claim denial</a>.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Why was my PET scan denied when my doctor ordered it?</h3>
        <p>Common reasons are that prior authorization was missing or denied, the plan&rsquo;s imaging criteria were not met, the plan wanted a CT or MRI first, or the plan thinks you have had too many scans. The denial letter should say which one. Ask for the criteria the plan used.</p>
    </div>
    <div class="faq-item">
        <h3>How many PET scans does Medicare cover for cancer?</h3>
        <p>Under NCD 220.6.17, Medicare nationally covers one FDG PET study to help set the initial treatment plan for cancer that is biopsy-proven or strongly suspected, and three FDG PET scans to guide later treatment after initial therapy ends. Coverage of more than three later scans is decided by the local Medicare contractor.</p>
    </div>
    <div class="faq-item">
        <h3>Who decides a PET scan prior authorization at my plan?</h3>
        <p>Many health plans use a radiology benefit manager, an outside company that reviews imaging requests using the plan&rsquo;s criteria. The denial may come on that company&rsquo;s letterhead, but you appeal to your health plan using the steps in the letter.</p>
    </div>
    <div class="faq-item">
        <h3>What if the scan was already done and then denied?</h3>
        <p>File an appeal and ask the provider to hold the bill while it is open. If the denial says prior authorization was missing, ask the imaging center or ordering office whether they requested it and for any reference number or fax receipt.</p>
    </div>
    <div class="faq-item">
        <h3>Does Medicare cover PSMA PET scans for prostate cancer?</h3>
        <p>Medicare&rsquo;s national FDG PET policy does not cover FDG PET for the initial treatment plan of prostate adenocarcinoma, but PSMA PET uses different drugs. Since 2013, local Medicare contractors can decide coverage of PET with radiopharmaceuticals for their FDA-approved cancer imaging uses.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?ncdid=331" target="_blank" rel="noopener">CMS Medicare Coverage Database &mdash; NCD 220.6.17, Positron Emission Tomography (FDG) for Oncologic Conditions</a></li>
    <li><a href="https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?ncdid=211" target="_blank" rel="noopener">CMS Medicare Coverage Database &mdash; NCD 220.6, Positron Emission Tomography (PET) Scans (retired)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener">Cornell LII &mdash; 29 CFR 2560.503-1, Claims procedure</a></li>
    <li><a href="https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-147/section-147.136" target="_blank" rel="noopener">eCFR &mdash; 45 CFR 147.136, Internal claims and appeals and external review</a></li>
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/external-review/" target="_blank" rel="noopener">HealthCare.gov &mdash; External review</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Medicare health plans</a></li>
    <li><a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare" target="_blank" rel="noopener">Medicare.gov &mdash; Appeals in Original Medicare</a></li>
    <li><a href="https://ecfr.io/Title-42/Section-438.402" target="_blank" rel="noopener">42 CFR 438.402 &mdash; Medicaid managed care grievance and appeal system</a></li>
</ul>
""",
})
