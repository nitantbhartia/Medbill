"""Guide: ER hallway bed and boarding charges."""

from guides import register

register("er-hallway-bed-boarding-charges", {
    "title": "Billed for an ER Hallway Bed? What to Question",
    "meta_description": "Spent hours or days on an ER stretcher waiting for a room? How hospitals bill boarding time as ER, observation or inpatient, and which charges to question.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Emergency Room",
    "faqs": [
        {
            "q": "Is there a billing code for a hallway bed?",
            "a": "There is no separate Medicare billing category for one. The time usually shows up as an emergency room visit, as observation hours, or as inpatient room and board days, depending on what the doctor ordered and when.",
        },
        {
            "q": "Can the hospital charge a full room rate when I never got a room?",
            "a": "Once a doctor writes an inpatient admission order, the hospital can bill inpatient days even if you were still in the ER. What you can question is the type of room billed. Ask why a private or intensive care rate applies to time you spent on a hallway stretcher.",
        },
        {
            "q": "I waited 9 hours in the waiting room first. Is that billed?",
            "a": "Waiting-room time is not observation and is not an inpatient day. Under Medicare's rules, observation hours start at the time documented in your record when observation care began under a doctor's order, not when you walked in.",
        },
        {
            "q": "Does this matter if I'm not on Medicare?",
            "a": "Yes. The rules quoted here are Medicare's, but private plans also pay differently for outpatient and inpatient stays, and your copay or coinsurance can change with the status. Your plan's explanation of benefits shows which one was billed.",
        },
    ],
    "body": """
<p class="lead">Your bill probably won&rsquo;t say &ldquo;hallway bed.&rdquo; Time you spent on an ER stretcher waiting for a room is billed as one of three things: part of the ER visit, hourly observation, or inpatient days. Which one depends on the doctor&rsquo;s orders and the clock times in your chart, and those are what you check.</p>

<p>Doctors call this wait boarding. The American College of Emergency Physicians <a href="https://www.acep.org/administration/crowding--boarding" target="_blank" rel="noopener">describes it</a> as patients held in the emergency department while they wait for an inpatient bed or a transfer, for hours, days or longer.</p>

<h2 id="three-ways">Three ways the same stretcher gets billed</h2>

<table>
    <thead><tr><th>Your status</th><th>What starts it</th><th>How it appears on the bill</th></tr></thead>
    <tbody>
        <tr><td>ER patient (outpatient)</td><td>You are seen in the ER</td><td>One ER visit charge, level 1 to 5 (codes 99281 to 99285), plus tests, drugs and supplies</td></tr>
        <tr><td>Observation (still outpatient)</td><td>A doctor orders observation</td><td>Code G0378, one unit per hour</td></tr>
        <tr><td>Inpatient</td><td>A doctor writes an order admitting you</td><td>Room and board, one charge per day</td></tr>
    </tbody>
</table>

<p>Medicare&rsquo;s booklet <a href="https://www.medicare.gov/publications/11435-Medicare-Hospital-Benefits.pdf" target="_blank" rel="noopener">Are You a Hospital Inpatient or Outpatient?</a> puts the dividing line plainly. You are an inpatient starting when a doctor writes an order formally admitting you. Without that order you are an outpatient, even if you spend the night. It also says observation can be given in the emergency department. So the location tells you nothing. The order does.</p>

<h2 id="obs-hours">If you were billed observation hours</h2>

<p>Medicare&rsquo;s <a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c04.pdf" target="_blank" rel="noopener">claims manual, chapter 4, section 290</a> sets how hospitals count the hours on Medicare claims:</p>

<ul>
    <li>The count begins at the clock time in your record when observation care started under a physician&rsquo;s order. Time in the waiting room or before the order does not count.</li>
    <li>Hospitals round to the nearest hour.</li>
    <li>The count ends when the medically necessary observation care is finished. That can be earlier than the time you left the building.</li>
    <li>Time spent in a procedure that includes its own monitoring should not be billed as observation at the same time.</li>
</ul>

<p>If you have Medicare and were under observation for more than 24 hours, the hospital had to give you a written notice, called the MOON, within 36 hours of when observation began (<a href="https://www.law.cornell.edu/cfr/text/42/489.20" target="_blank" rel="noopener">42 CFR 489.20</a>). Not getting one is worth raising. Our <a href="/guides/medicare-observation-status-billing/">Medicare observation guide</a> explains why the status changes what you pay.</p>

<div class="key-takeaway">
    <h3>See what each line should cost</h3>
    <p><a href="/scan">Upload the bill for a free check</a>. It compares each charge with the Medicare rate and flags duplicate lines.</p>
</div>

<h2 id="inpatient-days">If you were billed inpatient days</h2>

<p>Once the admission order is written, inpatient billing can begin while you are still downstairs. Two Medicare rules help you check the count:</p>

<ul>
    <li><strong>Days.</strong> Medicare&rsquo;s <a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c03.pdf" target="_blank" rel="noopener">claims manual, chapter 3</a> counts the day of admission and does not count the day of discharge, unless both fall on the same day. It also says there are no accommodation (room) charges on the day of discharge.</li>
    <li><strong>The ER visit before it.</strong> The same chapter says outpatient services the admitting hospital provided within 3 days before, and on the day of, a Medicare admission are generally treated as inpatient services and included in the inpatient payment. Non-diagnostic services from those earlier days can be billed separately if the hospital attests they were unrelated, and the window is 1 day at some hospitals. For a Medicare patient, the hospital&rsquo;s ER charges usually fold into the inpatient claim. The ER doctor&rsquo;s own bill usually stays separate.</li>
</ul>

<p>Private plans set their own terms. Check your plan documents for what happens to the ER copay when you are admitted.</p>

<div class="bill-example">
<h3>Example: 27 hours on a hallway stretcher</h3>
<p>Made-up times for one patient with pneumonia.</p>
<table>
    <thead><tr><th>Clock time</th><th>What happened</th><th>What can be billed</th></tr></thead>
    <tbody>
        <tr><td>Mon 2:00 pm</td><td>Arrives, waits</td><td>Nothing yet</td></tr>
        <tr><td>Mon 4:00 pm</td><td>Seen by ER doctor, tests</td><td>ER visit and tests</td></tr>
        <tr><td>Mon 6:00 pm</td><td>Observation ordered, hallway stretcher</td><td>Observation hours start</td></tr>
        <tr><td>Tue 10:00 am</td><td>Doctor writes inpatient order, no bed upstairs</td><td>Observation ends at 16 hours. Inpatient day 1.</td></tr>
        <tr><td>Tue 9:00 pm</td><td>Moved to a regular room</td><td>Still day 1</td></tr>
        <tr><td>Wed</td><td>In the room</td><td>Inpatient day 2</td></tr>
        <tr><td>Thu 11:00 am</td><td>Discharged</td><td>Discharge day, no room charge</td></tr>
    </tbody>
</table>
<p>Monday 6 pm to Tuesday 10 am is 16 hours, so at most 16 units of G0378. Room and board should show 2 days, Tuesday and Wednesday. A bill with 20 observation units (counted from the 2 pm arrival) or 3 room days (counting Thursday) has something to question. So does a &ldquo;private room&rdquo; rate for Tuesday, when 11 of the hours were on a hallway stretcher.</p>
</div>

<h2 id="questions">What to question</h2>

<ol>
    <li><strong>Get the itemized bill and the order times.</strong> Ask billing for an <a href="/guides/how-to-get-itemized-hospital-bill/">itemized bill</a>, and ask medical records for the times of the observation order, the inpatient admission order and the discharge.</li>
    <li><strong>Count the observation units</strong> against the order time and the end time.</li>
    <li><strong>Count the room days.</strong> No charge for the discharge day. See our <a href="/guides/hospital-room-and-board-charges/">room and board guide</a>.</li>
    <li><strong>Check the room type.</strong> Ask which bed type each day was billed at and why.</li>
    <li><strong>Look for both observation and a room charge covering the same hours.</strong> Ask billing to explain any overlap.</li>
    <li><strong>Check the ER level.</strong> Ask what in your record supported the level billed. See <a href="/guides/er-level-5-charge-99285/">what a 99285 charge means</a>.</li>
</ol>

<div class="key-takeaway">
    <h3>Observation or inpatient?</h3>
    <p>The status decides your share of the bill. Our <a href="/guides/observation-status-billing/">observation versus inpatient guide</a> shows the difference in what you owe.</p>
</div>

<h2 id="say">What to say to billing</h2>

<blockquote>
    <p>&ldquo;I was in the emergency department from [date, time] to [date, time] waiting for a bed. Please send me the itemized bill and tell me the clock times of my observation order and my inpatient admission order. My bill shows [20] observation hours and [3] room days. By my count it should be [16] and [2]. Please review the account and put it on hold until you reply in writing.&rdquo;</p>
</blockquote>

<p>Keep it factual. Boarding is miserable, but the billing office can only correct units, days and room types. Complaints about the care itself go to the hospital&rsquo;s patient advocate.</p>

<div class="key-takeaway">
    <h3>A long stay you can&rsquo;t afford</h3>
    <p>Before setting up payments, <a href="/guides/hospital-financial-assistance-charity-care/">ask about the hospital&rsquo;s financial assistance policy</a>. Most hospitals have one.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Is there a billing code for a hallway bed?</h3>
        <p>There is no separate Medicare billing category for one. The time usually shows up as an emergency room visit, as observation hours, or as inpatient room and board days, depending on what the doctor ordered and when.</p>
    </div>
    <div class="faq-item">
        <h3>Can the hospital charge a full room rate when I never got a room?</h3>
        <p>Once a doctor writes an inpatient admission order, the hospital can bill inpatient days even if you were still in the ER. What you can question is the type of room billed. Ask why a private or intensive care rate applies to time you spent on a hallway stretcher.</p>
    </div>
    <div class="faq-item">
        <h3>I waited 9 hours in the waiting room first. Is that billed?</h3>
        <p>Waiting-room time is not observation and is not an inpatient day. Under Medicare's rules, observation hours start at the time documented in your record when observation care began under a doctor's order, not when you walked in.</p>
    </div>
    <div class="faq-item">
        <h3>Does this matter if I'm not on Medicare?</h3>
        <p>Yes. The rules quoted here are Medicare's, but private plans also pay differently for outpatient and inpatient stays, and your copay or coinsurance can change with the status. Your plan's explanation of benefits shows which one was billed.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.medicare.gov/publications/11435-Medicare-Hospital-Benefits.pdf" target="_blank" rel="noopener">Medicare &mdash; Are You a Hospital Inpatient or Outpatient? (publication 11435)</a></li>
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c04.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, chapter 4, section 290 (observation)</a></li>
    <li><a href="https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c03.pdf" target="_blank" rel="noopener">CMS &mdash; Medicare Claims Processing Manual, chapter 3 (inpatient hospital billing)</a></li>
    <li><a href="https://www.law.cornell.edu/cfr/text/42/489.20" target="_blank" rel="noopener">42 CFR 489.20 &mdash; Medicare Outpatient Observation Notice</a></li>
    <li><a href="https://www.acep.org/administration/crowding--boarding" target="_blank" rel="noopener">American College of Emergency Physicians &mdash; Emergency department boarding and crowding</a></li>
</ul>
""",
})
