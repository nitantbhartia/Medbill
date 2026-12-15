"""Guide: Hospitalist Bill Separate From the Hospital."""

from guides import register

register("hospitalist-bill-separate-from-hospital", {
    "title": "Hospitalist Bill: Why It's Separate and How to Check It",
    "meta_description": "A hospitalist is the doctor who ran your hospital stay, often billing from an outside group. Check codes 99221-99239 one day at a time before paying.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Why is there a hospitalist charge for every day I was in the hospital?",
            "a": "The main hospital visit codes are per-day codes. A hospitalist who sees you on each day of a stay can bill one visit for each of those days. Under Medicare's manual, the same doctor, or doctors of the same specialty in the same group, may report these visits only once per day.",
        },
        {
            "q": "The hospitalist only talked to me for five minutes. Can they bill a high-level visit?",
            "a": "Possibly. The level can be based on medical decision making, which includes reviewing tests, notes and treatment risks away from your bedside. If the level is based on time instead, the doctor has to meet a set number of minutes for the day. Ask which one was used and compare it with the progress note.",
        },
        {
            "q": "Does Medicare Part A cover the hospitalist?",
            "a": "No. Part A covers the hospital's own services. Medicare Part B generally pays 80% of the approved amount for doctors' services you get while you are in a hospital, and you or your supplemental plan cover the rest after the Part B deductible.",
        },
        {
            "q": "Can I ask for my own primary care doctor instead?",
            "a": "You can ask, but many primary care doctors no longer see patients in the hospital. If yours doesn't, the hospital assigns a hospitalist. You can still ask the hospitalist to send a discharge summary to your regular doctor.",
        },
    ],
    "body": """
<p class="lead">The hospitalist is the doctor who managed your care while you were admitted or under observation. Many work for an outside physician group, so their charges come on a separate bill from the hospital&rsquo;s. The bill is usually made up of one visit per day, which makes it easy to check: line up the codes with the days you were there.</p>

<h2 id="who">Who was this doctor?</h2>

<p>Hospital medicine is <a href="https://www.hospitalmedicine.org/about/what-is-a-hospitalist/" target="_blank" rel="noopener">a specialty focused on people who are in the hospital</a>. The hospitalist is the one who came by in the morning, read your results, changed your medicines and signed your discharge. You may have met three or four of them as shifts changed. Some visits may have been by a nurse practitioner or physician assistant from the same team.</p>

<p>Their group&rsquo;s name may mean nothing to you. A few national ones post billing help for patients:</p>

<table>
    <thead><tr><th>Name on the bill</th><th>What the group says</th><th>Billing phone it lists</th></tr></thead>
    <tbody>
        <tr><td>Sound Physicians</td><td>Its bill is for the clinician who treated you and is <a href="https://www.soundphysicians.com/patient-resources/" target="_blank" rel="noopener">separate from the hospital bill</a>. It recently changed billing partners and says some patients got unexpected messages as a result.</td><td>800-603-6571 (hospital and emergency medicine)</td></tr>
        <tr><td>Envision</td><td>Its clinicians often <a href="https://www.envisionhealth.com/billing" target="_blank" rel="noopener">contract with the hospital</a> instead of working for it directly, so they bill separately.</td><td>800-355-2470 if the account number has letters, 888-290-6710 if it is all numbers</td></tr>
        <tr><td>Vituity, CEP America or Galen Inpatient Physicians</td><td>Patients may be <a href="https://www.vituity.com/patients/billing/new-bill/" target="_blank" rel="noopener">billed under these legal names</a>.</td><td>888-788-0402</td></tr>
    </tbody>
</table>

<p>These were on each company&rsquo;s site on December 15, 2026. Check the site again before you call. Other names are in our <a href="/guides/who-is-this-medical-bill-from/">medical bill name lookup</a>.</p>

<h2 id="codes">The codes, in the order they should appear</h2>

<p>Each visit has a CPT code, the standard billing number for a medical service. The <a href="https://www.ama-assn.org/system/files/2023-e-m-descriptors-guidelines.pdf" target="_blank" rel="noopener">AMA&rsquo;s code descriptions</a> sort hospital visits like this:</p>

<table>
    <thead><tr><th>When</th><th>Codes</th><th>How the level is set</th></tr></thead>
    <tbody>
        <tr><td>First visit</td><td>99221, 99222, 99223</td><td>Low, moderate or high decision making. By time: at least 40, 55 or 75 minutes that day.</td></tr>
        <tr><td>Each day after</td><td>99231, 99232, 99233</td><td>Low, moderate or high decision making. By time, 99231 needs at least 25 minutes and 99232 at least 35.</td></tr>
        <tr><td>Discharge day</td><td>99238 or 99239</td><td>30 minutes or less, or more than 30 minutes</td></tr>
        <tr><td>In and out the same day</td><td>99234, 99235, 99236</td><td>One code covers both the admission and the discharge</td></tr>
    </tbody>
</table>

<p>Two things surprise people. The time includes work away from your bedside on that date. And since 2023 the same codes cover <strong>both inpatient and observation</strong> patients, so a 9922X code does not prove you were admitted. If your status matters for your costs, see <a href="/guides/observation-status-billing/">observation vs. inpatient</a>.</p>

<div class="key-takeaway">
    <h3>See what Medicare pays for your exact visit code</h3>
    <p>Type 99223 or 99232 into our <a href="/calculator">free calculator</a>. A charge far above that rate isn&rsquo;t automatically an error, but it gives you a number to talk about.</p>
</div>

<h2 id="count-the-days">Count the days: four patterns to question</h2>

<p>Medicare&rsquo;s <a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c12.pdf" target="_blank" rel="noopener">billing manual for doctors</a> sets clear limits. Private insurers may have their own rules, but many follow similar ones, so these are fair questions for any bill.</p>

<ol>
    <li><strong>Two visits on one date from the same group.</strong> Doctors of the same specialty in one group report hospital visits only once per day between them.</li>
    <li><strong>Two &ldquo;first visit&rdquo; codes from the hospitalist group.</strong> A shift change does not restart the stay. The second doctor&rsquo;s visits should be in the 99231&ndash;99233 range.</li>
    <li><strong>Two discharge codes, or one from a consultant.</strong> Medicare pays for one discharge service per stay, and only the attending doctor reports it.</li>
    <li><strong>A visit on a day you weren&rsquo;t there.</strong> Compare the dates with your discharge papers.</li>
</ol>

<p>A kidney doctor, heart doctor or surgeon who also saw you can bill for the same day. That isn&rsquo;t a duplicate, because the specialty is different.</p>

<div class="bill-example">
<h3>Example: checking a three-night stay</h3>
<p>Made-up bill. Admitted Monday evening, went home Thursday.</p>
<table>
    <thead><tr><th>Day</th><th>Code</th><th>Charge</th><th>Check</th></tr></thead>
    <tbody>
        <tr><td>Mon</td><td>99223</td><td>$610</td><td>First visit. Fits.</td></tr>
        <tr><td>Tue</td><td>99232</td><td>$260</td><td>Fits.</td></tr>
        <tr><td>Tue</td><td>99222</td><td>$430</td><td><strong>Question.</strong> Second &ldquo;first visit,&rdquo; and second visit that day, same group.</td></tr>
        <tr><td>Wed</td><td>99232</td><td>$260</td><td>Fits.</td></tr>
        <tr><td>Thu</td><td>99239</td><td>$310</td><td>Discharge over 30 minutes. Check the note for the time.</td></tr>
        <tr><td><strong>Total</strong></td><td></td><td><strong>$1,870</strong></td><td>$1,440 without the Tuesday repeat</td></tr>
    </tbody>
</table>
<p>$610 + $260 + $430 + $260 + $310 = $1,870, and $1,870 &minus; $430 = $1,440.</p>
</div>

<div class="key-takeaway">
    <h3>Let the day-by-day count run itself</h3>
    <p><a href="/scan">Upload the hospitalist bill with the hospital bill</a>. The free check flags repeated visit codes and compares each one with the Medicare rate.</p>
</div>

<h2 id="network">You didn&rsquo;t pick them, so out-of-network rules help you</h2>

<p>Federal rules name hospitalists directly. Under the No Surprises Act, if you have private insurance and were treated at an in-network hospital, an out-of-network hospitalist can bill you <a href="https://www.cms.gov/files/document/model-disclosure-notice-patient-protections-against-surprise-billing-providers-facilities-health.pdf" target="_blank" rel="noopener">no more than your plan&rsquo;s in-network cost share</a>. The hospitalist also may not ask you to sign that protection away.</p>

<p>If the bill is higher than the patient share on your explanation of benefits, send the group a copy and ask for a corrected statement. The federal help desk is <a href="https://www.cms.gov/medical-bill-rights/help/submit-a-complaint" target="_blank" rel="noopener">1-800-985-3059</a>. Medicare and Medicaid patients have separate protections under those programs.</p>

<h2 id="call">What to say when you call</h2>

<blockquote>
    <p>&ldquo;I have a bill for a stay at [hospital] from [date] to [date]. Please read me each date, code and clinician&rsquo;s name. On [date] I see two visits from your group. Were those two specialties, or the same one? Did you bill [insurer], and what patient share did it report back? Please send the corrected, itemized statement by mail, and hold the account while you review it.&rdquo;</p>
</blockquote>

<p>For the clinical side, ask the hospital&rsquo;s records office for the admission note, the daily progress notes and the discharge summary. There should be a note for every visit billed.</p>

<div class="key-takeaway">
    <h3>Can&rsquo;t pay both bills?</h3>
    <p>A nonprofit hospital&rsquo;s aid policy must say which outside doctors and groups it covers, so check whether the hospitalists are on the list. Our <a href="/guides/hospital-financial-assistance-charity-care/">charity care guide</a> explains how to apply.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Why is there a hospitalist charge for every day I was in the hospital?</h3>
        <p>The main hospital visit codes are per-day codes. A hospitalist who sees you on each day of a stay can bill one visit for each of those days. Under Medicare's manual, the same doctor, or doctors of the same specialty in the same group, may report these visits only once per day.</p>
    </div>
    <div class="faq-item">
        <h3>The hospitalist only talked to me for five minutes. Can they bill a high-level visit?</h3>
        <p>Possibly. The level can be based on medical decision making, which includes reviewing tests, notes and treatment risks away from your bedside. If the level is based on time instead, the doctor has to meet a set number of minutes for the day. Ask which one was used and compare it with the progress note.</p>
    </div>
    <div class="faq-item">
        <h3>Does Medicare Part A cover the hospitalist?</h3>
        <p>No. Part A covers the hospital's own services. Medicare Part B generally pays 80% of the approved amount for doctors' services you get while you are in a hospital, and you or your supplemental plan cover the rest after the Part B deductible.</p>
    </div>
    <div class="faq-item">
        <h3>Can I ask for my own primary care doctor instead?</h3>
        <p>You can ask, but many primary care doctors no longer see patients in the hospital. If yours doesn't, the hospital assigns a hospitalist. You can still ask the hospitalist to send a discharge summary to your regular doctor.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c12.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, Chapter 12, sections 30.6.5, 30.6.8 and 30.6.9</a></li>
    <li><a href="https://www.ama-assn.org/system/files/2023-e-m-descriptors-guidelines.pdf" target="_blank" rel="noopener">American Medical Association &mdash; CPT Evaluation and Management Code and Guideline Changes</a></li>
    <li><a href="https://www.hospitalmedicine.org/about/what-is-a-hospitalist/" target="_blank" rel="noopener">Society of Hospital Medicine &mdash; What is a hospitalist?</a></li>
    <li><a href="https://www.medicare.gov/coverage/inpatient-hospital-care" target="_blank" rel="noopener">Medicare.gov &mdash; Inpatient hospital care</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/45/149.420" target="_blank" rel="noopener">45 CFR 149.420 &mdash; Balance billing by nonparticipating providers at certain facilities</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/26/1.501%28r%29-4" target="_blank" rel="noopener">26 CFR 1.501(r)-4 &mdash; Financial assistance policy rules for nonprofit hospitals</a></li>
</ul>
""",
})
