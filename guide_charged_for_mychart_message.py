"""Guide: Charged for a MyChart Message? When It's Allowed."""

from guides import register

register("charged-for-mychart-message", {
    "title": "Charged for a MyChart Message? When It's Allowed",
    "meta_description": "A portal message can be billed when it takes a doctor at least 5 minutes of medical judgment. What stays free, what Medicare pays, and how to question it.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Will I be warned before a message is billed?",
            "a": "Practices differ. Some portals show a notice before you send a medical advice message, and others explain it only on a web page. Neurology practice guidance says patients must consent to receive online visits, so it is fair to ask when and how you agreed.",
        },
        {
            "q": "Can a nurse's reply be billed as 99421?",
            "a": "These codes are for the medical decision-making of a physician or another qualified professional, such as a nurse practitioner or physician assistant. If only a staff member answered you, ask the billing office who performed the billed service.",
        },
        {
            "q": "Is a message billed to insurance cheaper than an office visit?",
            "a": "Often, but not always. With a flat copay it may cost the same as a visit. If you haven't met your deductible, you could owe the full allowed amount for the message.",
        },
        {
            "q": "Does a refill request count as a billable message?",
            "a": "At health systems such as UCSF, no. Refill requests, scheduling and quick questions are listed as free. Asking to change a medication or its dose is different, because that takes a medical decision.",
        },
    ],
    "body": """
<p class="lead">Yes, a clinic can bill you for a MyChart or other portal message, but only some of them. The message has to ask for medical advice, and the doctor has to spend at least five minutes on it over seven days. Refill requests, scheduling and quick questions are normally free.</p>

<p>If a charge for &ldquo;online digital evaluation,&rdquo; &ldquo;e-visit&rdquo; or &ldquo;medical advice message&rdquo; just showed up, look for one of these billing codes on it.</p>

<table>
    <thead>
        <tr><th>Code</th><th>Total clinician time over 7 days</th></tr>
    </thead>
    <tbody>
        <tr><td>99421</td><td>5 to 10 minutes</td></tr>
        <tr><td>99422</td><td>11 to 20 minutes</td></tr>
        <tr><td>99423</td><td>21 minutes or more</td></tr>
    </tbody>
</table>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#rules">The five conditions for billing a message</a></li>
        <li><a href="#sort">Free or billable? A quick sort</a></li>
        <li><a href="#cost">What you might owe</a></li>
        <li><a href="#before">How to write messages that stay free</a></li>
        <li><a href="#question">How to question a message charge</a></li>
        <li><a href="#help">Don&rsquo;t count on financial assistance for this one</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="rules">The five conditions for billing a message</h2>

<p>The American Academy of Family Physicians tells its members that <a href="https://www.aafp.org/pubs/fpm/blogs/gettingpaid/entry/online-digital-em-services.html" target="_blank" rel="noopener">all of these must be true</a> before they report one of the codes:</p>

<ol>
    <li>You started the exchange. A message the office sends you first doesn&rsquo;t count.</li>
    <li>You&rsquo;re an established patient.</li>
    <li>It took the medical judgment of a doctor or another qualified clinician.</li>
    <li>It wasn&rsquo;t about the same problem as a visit in the previous seven days.</li>
    <li>It didn&rsquo;t lead to an in-person or telehealth visit within the next seven days.</li>
</ol>

<p>Rules four and five are the ones patients can check with a calendar. If you saw the doctor on Monday and asked a follow-up question about it on Thursday, that answer is normally part of Monday&rsquo;s visit.</p>

<h2 id="sort">Free or billable? A quick sort</h2>

<p>Every health system writes its own policy. These examples come from <a href="https://www.ucsfhealth.org/mychart/medical-advice-messages" target="_blank" rel="noopener">UCSF Health&rsquo;s</a> published list:</p>

<table>
    <thead>
        <tr><th>Usually free</th><th>May be billed</th></tr>
    </thead>
    <tbody>
        <tr><td>Asking for a refill</td><td>Asking to adjust a medication</td></tr>
        <tr><td>Asking for an appointment</td><td>Describing a new symptom that needs assessment</td></tr>
        <tr><td>A message that ends with &ldquo;please come in for a visit&rdquo;</td><td>A flare-up or change in a long-term condition</td></tr>
        <tr><td>Follow-up on a recent surgery, with some exceptions</td><td>A check-in about a chronic disease</td></tr>
        <tr><td>An update that needs no answer</td><td>Asking the doctor to complete a form</td></tr>
    </tbody>
</table>

<p>Clinics are paying more attention to this because of volume. Patient messages <a href="https://www.ajmc.com/view/patient-portal-messages-outpace-office-visits" target="_blank" rel="noopener">rose 153% between 2020 and 2025</a>, according to a study in JAMA reported in June 2026.</p>

<div class="key-takeaway">
    <h3>Is the message listed next to a visit?</h3>
    <p>If your statement shows a message charge and an office visit within a few days of each other, it&rsquo;s worth a closer look. <a href="/scan">Upload the bill free</a> to see each charge beside its Medicare rate and flag possible overlaps.</p>
</div>

<h2 id="cost">What you might owe</h2>

<ul>
    <li><strong>Original Medicare.</strong> Part B covers e-visits. After the Part B deductible you pay <a href="https://www.medicare.gov/coverage/e-visits" target="_blank" rel="noopener">20% of the approved amount</a>, and supplemental insurance may cover that. Cleveland Clinic says most Medicare patients owe nothing and some pay <a href="https://my.clevelandclinic.org/online-services/mychart/messaging" target="_blank" rel="noopener">$3 to $8</a>.</li>
    <li><strong>Medicare Advantage.</strong> Your plan sets the copay. UCSF lists <a href="https://www.ucsfhealth.org/mychart/medical-advice-messages" target="_blank" rel="noopener">$20</a> for its Medicare Advantage patients.</li>
    <li><strong>Private insurance.</strong> It may be $0, a normal copay, or the full allowed amount if your deductible isn&rsquo;t met. UCSF puts that full amount at about $75 on average. Cleveland Clinic says the most a patient could owe there is $50.</li>
</ul>

<p>Those are two health systems&rsquo; figures, not national prices. Your clinic&rsquo;s portal help page may list its own.</p>

<h2 id="before">How to write messages that stay free</h2>

<p>The goal isn&rsquo;t to avoid asking for care you need. It&rsquo;s to know before you click send.</p>

<ul>
    <li><strong>Keep admin separate.</strong> Send refills and scheduling on their own, without adding a new symptom at the end.</li>
    <li><strong>Ask follow-up questions soon after a visit.</strong> Within seven days, and about the same problem, they&rsquo;re normally included.</li>
    <li><strong>Use a visit for a new problem.</strong> If your visit copay is the same as the message copay, a video visit gets you a conversation for the same price.</li>
    <li><strong>Say it up front.</strong> Add this line: &ldquo;If answering this would be billed, please tell me before you reply, and I&rsquo;ll decide whether to book a visit.&rdquo;</li>
</ul>

<p>Don&rsquo;t hold back a message about a serious symptom because of cost. Portal messages can sit for days, so call the office, or 911 in an emergency.</p>

<div class="key-takeaway">
    <h3>Weighing a message against a video visit?</h3>
    <p>Our guide to <a href="/guides/telehealth-billing-insurance/">telehealth billing and insurance</a> covers how video and phone visits are charged, and the <a href="/calculator">rate calculator</a> shows what Medicare pays for a code.</p>
</div>

<h2 id="question">How to question a message charge</h2>

<p>Start with the calendar, then the clock. Pull up the message thread and note the date of your first message, the dates of any visits that month, and who answered.</p>

<div class="bill-example">
    <p><strong>Example (made-up dates and numbers)</strong></p>
    <ul>
        <li>March 3: office visit for knee pain</li>
        <li>March 7: you message, &ldquo;The knee brace is rubbing, should I stop wearing it?&rdquo;</li>
        <li>March 8: the doctor replies</li>
        <li>March 20: a $62 charge for 99421, applied to your deductible</li>
    </ul>
    <p>The message came four days after the visit and was about the same knee. That conflicts with the seven-day rule, so you&rsquo;d ask to have the $62 removed.</p>
</div>

<p>Call or message the billing office:</p>

<blockquote>
    <p>&ldquo;I was billed [code] for a portal message on [date]. I had a visit for the same problem on [date], which is within seven days. My understanding is that the follow-up is part of that visit. Please have a coder review it and remove the charge, or tell me how many minutes were documented and what medical decision was made.&rdquo;</p>
</blockquote>

<p>If the dates don&rsquo;t help you, ask about the time. A one-line answer may still have involved five minutes of chart review, so the question is what the record says, not how long the reply was. Ask too when you agreed to be billed. Practice guidance from the American Academy of Neurology says patients <a href="https://www.aan.com/siteassets/home-page/tools-and-resources/practicing-neurologist--administrators/telehealth/patient-portal-tip-sheet-final.pdf" target="_blank" rel="noopener">must consent</a> to online visits.</p>

<p>If your insurer denied the charge as not covered, check what your <a href="/guides/explanation-of-benefits-eob/">Explanation of Benefits</a> lists as your responsibility. Then ask the insurer and the clinic, in that order, whether you can be billed. Our <a href="/guides/medical-bill-dispute-phone-scripts/">phone scripts</a> cover both calls.</p>

<div class="key-takeaway">
    <h3>Small charge, same habits</h3>
    <p>Get the code, check the dates, ask in writing. If the same statement includes hospital or lab charges, <a href="/scan">scan the whole bill</a> rather than only the message line.</p>
</div>

<h2 id="help">Don&rsquo;t count on financial assistance for this one</h2>

<p>Message charges are usually billed as a doctor&rsquo;s service, not a hospital service, and hospital assistance programs may not cover them. Overlake Medical Center in Washington, for example, says message charges are <a href="https://www.overlakehospital.org/message-billing" target="_blank" rel="noopener">not typically eligible</a> for its charity care program. Ask anyway if you already qualify for assistance there, because policies differ.</p>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Will I be warned before a message is billed?</h3>
        <p>Practices differ. Some portals show a notice before you send a medical advice message, and others explain it only on a web page. Neurology practice guidance says patients must consent to receive online visits, so it is fair to ask when and how you agreed.</p>
    </div>
    <div class="faq-item">
        <h3>Can a nurse's reply be billed as 99421?</h3>
        <p>These codes are for the medical decision-making of a physician or another qualified professional, such as a nurse practitioner or physician assistant. If only a staff member answered you, ask the billing office who performed the billed service.</p>
    </div>
    <div class="faq-item">
        <h3>Is a message billed to insurance cheaper than an office visit?</h3>
        <p>Often, but not always. With a flat copay it may cost the same as a visit. If you haven't met your deductible, you could owe the full allowed amount for the message.</p>
    </div>
    <div class="faq-item">
        <h3>Does a refill request count as a billable message?</h3>
        <p>At health systems such as UCSF, no. Refill requests, scheduling and quick questions are listed as free. Asking to change a medication or its dose is different, because that takes a medical decision.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.aafp.org/pubs/fpm/blogs/gettingpaid/entry/online-digital-em-services.html" target="_blank" rel="noopener">American Academy of Family Physicians &mdash; Online digital E/M services</a></li>
    <li><a href="https://www.aan.com/siteassets/home-page/tools-and-resources/practicing-neurologist--administrators/telehealth/patient-portal-tip-sheet-final.pdf" target="_blank" rel="noopener">American Academy of Neurology &mdash; Patient portal billing tip sheet (2025)</a></li>
    <li><a href="https://www.medicare.gov/coverage/e-visits" target="_blank" rel="noopener">Medicare.gov &mdash; E-visits</a></li>
    <li><a href="https://www.ucsfhealth.org/mychart/medical-advice-messages" target="_blank" rel="noopener">UCSF Health &mdash; Medical advice through MyChart messages</a></li>
    <li><a href="https://my.clevelandclinic.org/online-services/mychart/messaging" target="_blank" rel="noopener">Cleveland Clinic &mdash; MyChart messaging</a></li>
    <li><a href="https://www.overlakehospital.org/message-billing" target="_blank" rel="noopener">Overlake Medical Center &mdash; Message billing</a></li>
    <li><a href="https://www.ajmc.com/view/patient-portal-messages-outpace-office-visits" target="_blank" rel="noopener">AJMC &mdash; Patient portal messages outpace office visits (June 2026)</a></li>
</ul>
""",
})
