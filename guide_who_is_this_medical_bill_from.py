"""Guide: Who Is This Medical Bill From?"""

from guides import register

register("who-is-this-medical-bill-from", {
    "title": "Who Is This Medical Bill From? Look Up the Company Name",
    "meta_description": "MyDocBill, APS, PatientPay, Cedar, MedData, CEP America: look up the name on your medical bill, what that company does, and how to confirm it is yours.",
    "published": "2026-12-15",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Understanding Your Bill",
    "faqs": [
        {
            "q": "Is MyDocBill a real website?",
            "a": "Yes. MyDocBill is the patient payment portal of Zotec Partners, which bills for medical practices. Zotec's patient page tells people to have a statement handy for the account number, or to call the toll-free number on the statement. A message that mentions MyDocBill still needs checking, because anyone can type a real company's name.",
        },
        {
            "q": "What does 'early-out' mean on a hospital account?",
            "a": "It means an outside company is contacting patients about unpaid balances before the account goes to bad debt or collections. ElevatePFS describes its early-out service that way. The hospital usually still controls the account, so its billing office can tell you whether the company is working for it.",
        },
        {
            "q": "Why is the name on my card statement different from the hospital?",
            "a": "The payment may have been processed under the doctor group's legal name or the billing company's name. Vituity, for example, says its patients may be billed under names such as CEP America. Compare the amount and date with your receipt before you dispute the card charge.",
        },
        {
            "q": "What if nobody can tell me what the bill is for?",
            "a": "Don't pay it yet. Ask the sender in writing for the patient name, date of service, facility and an itemized list of charges. If your insurer and the hospital have no record of the visit, treat it as a possible identity mix-up and look at our guide on bills for care you never got.",
        },
    ],
    "body": """
<p class="lead">A medical bill from a strange name is usually from one of three kinds of company: a doctor group that worked at the hospital, a billing company that group hired, or a website that only takes the payment. Find the name in the table below to see which one you have, then use the five-step check to confirm the bill is yours.</p>

<h2 id="lookup">Look up the name on your bill</h2>

<p>Each entry comes from the company&rsquo;s own website, or from a medical provider that uses it, as read on December 15, 2026. Being listed here means the company exists. It does not mean the letter you are holding came from it.</p>

<table>
    <caption>Names that appear on medical bills</caption>
    <thead>
        <tr><th>Name you see</th><th>What it is</th><th>Who likely treated you</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>MyDocBill</strong> or <strong>Zotec Partners</strong></td><td>Billing company and its <a href="https://zotecpartners.com/patient-login/" target="_blank" rel="noopener">payment portal</a>. Bills can come by text or email after insurance processes the claim.</td><td>A physician group that hired Zotec</td></tr>
        <tr><td><strong>APS Medical Billing</strong></td><td><a href="https://apsmedbill.com" target="_blank" rel="noopener">Billing company</a> for pathology, lab and radiology practices</td><td>A pathologist or radiologist you likely never met</td></tr>
        <tr><td><strong>MSN</strong></td><td><a href="https://utahimaging.com/?page_id=21" target="_blank" rel="noopener">Radiology billing company</a>, as one Utah group describes it</td><td>A radiology group</td></tr>
        <tr><td><strong>PhysicianBillPay</strong>, <strong>DuvaSawko</strong> or <strong>Ventra Health</strong></td><td>Billing company. Its <a href="https://ventrahealth.com/bill-pay/" target="_blank" rel="noopener">bill-pay page</a> covers emergency, hospital medicine, anesthesia and radiology bills.</td><td>An ER doctor, hospitalist, anesthesiologist or radiologist</td></tr>
        <tr><td><strong>CEP America</strong>, <strong>Galen Inpatient Physicians</strong> or <strong>Vituity</strong></td><td>Doctor group. Vituity says the others are <a href="https://www.vituity.com/patients/billing/new-bill/" target="_blank" rel="noopener">legal names it bills under</a>.</td><td>A Vituity clinician at a hospital</td></tr>
        <tr><td><strong>Envision</strong></td><td>Doctor group for <a href="https://www.envisionhealth.com/billing" target="_blank" rel="noopener">anesthesia, emergency and hospital medicine</a></td><td>An Envision-affiliated clinician</td></tr>
        <tr><td><strong>TeamHealth</strong></td><td>Doctor group. Its <a href="https://thbillpay.teamhealth.com/Information/FAQ" target="_blank" rel="noopener">FAQ</a> says the second bill covers the emergency physician&rsquo;s services.</td><td>Most often an ER doctor</td></tr>
        <tr><td><strong>Sound Physicians</strong></td><td>Doctor group for <a href="https://www.soundphysicians.com/patient-resources/" target="_blank" rel="noopener">hospital, emergency and anesthesia care</a></td><td>A hospitalist, ER doctor or anesthesia clinician</td></tr>
        <tr><td><strong>Pediatrix</strong></td><td>Doctor group for <a href="https://www.pediatrix.com/pay-my-bill" target="_blank" rel="noopener">newborn, pregnancy and children&rsquo;s specialty care</a></td><td>Often a NICU or newborn doctor</td></tr>
        <tr><td><strong>Cedar</strong></td><td><a href="https://www.cedar.com/solutions/cedar-pay" target="_blank" rel="noopener">Payment software</a> that hospitals and clinician groups use to send bills by text, email and paper</td><td>Cedar treats no one. Look for the provider&rsquo;s name.</td></tr>
        <tr><td><strong>PatientPay</strong></td><td>Payment software. It lets patients <a href="https://www.patientpay.com/faqs" target="_blank" rel="noopener">pay through a text link</a> without logging in.</td><td>Look for the practice&rsquo;s name</td></tr>
        <tr><td><strong>Flywire</strong></td><td><a href="https://www.flywire.com/industries/healthcare" target="_blank" rel="noopener">Patient payment platform</a> for U.S. hospitals and health systems</td><td>A hospital or its clinics</td></tr>
        <tr><td><strong>VisitPay</strong> or <strong>R1</strong></td><td>R1 does billing work for providers and <a href="https://mskcc.org/news-releases/visitpay-r1-company-and-mskcc-collaborate-improve-patient-financial-experience-throughout-care-continuum" target="_blank" rel="noopener">bought VisitPay</a>, a payment platform, in 2021</td><td>A hospital or health system</td></tr>
        <tr><td><strong>ElevatePFS</strong>, formerly <strong>MedData</strong></td><td>Contacts patients for hospitals about unpaid balances and <a href="https://elevatepfs.com/patients/" target="_blank" rel="noopener">help applying for aid</a>. The <a href="https://hitconsultant.net/2025/08/05/frazier-healthcare-partners-sells-elevate-patient-financial-solutions-to-audax-and-parthenon/" target="_blank" rel="noopener">old name was MedData</a>.</td><td>The hospital you visited</td></tr>
        <tr><td><strong>Radiologybill</strong></td><td><a href="https://radbills.com/" target="_blank" rel="noopener">Debt collection and receivables company</a> for radiology practices</td><td>A radiology group</td></tr>
    </tbody>
</table>

<p>If it is an ER doctor group, read our <a href="/guides/er-doctor-bill-staffing-company/">guide to ER staffing company bills</a>. For imaging, see <a href="/guides/multiple-bills-one-hospital-visit/">why one visit brings several bills</a>.</p>

<div class="key-takeaway">
    <h3>Found the name? Now check the charges</h3>
    <p>The sender can be real and the bill still wrong. <a href="/scan">Upload it free</a> to compare each charge with the Medicare rate and spot the same service billed twice.</p>
</div>

<h2 id="read-the-page">Three spots on the page that name the real provider</h2>

<p>The logo at the top is often the billing company&rsquo;s. Look lower.</p>

<ul>
    <li><strong>&ldquo;Services provided by&rdquo; or &ldquo;rendering provider.&rdquo;</strong> This is the doctor or clinic that says it treated you.</li>
    <li><strong>&ldquo;Make checks payable to.&rdquo;</strong> This is usually the group&rsquo;s legal name, which may differ from its brand name.</li>
    <li><strong>&ldquo;Place of service&rdquo; or &ldquo;facility.&rdquo;</strong> This is where it happened. Match it to your calendar.</li>
</ul>

<p>If all three are missing, the sender has not told you enough to pay. Ask for an itemized statement first.</p>

<h2 id="five-steps">The five-step check</h2>

<ol>
    <li><strong>Match the date.</strong> Were you, or a family member on your plan, treated that day?</li>
    <li><strong>Find the claim.</strong> Search your insurer&rsquo;s claims page for that date. The provider name there should match one of the names on the bill. CMS suggests asking the insurer for the explanation of benefits (EOB) and checking that the <a href="https://www.cms.gov/initiatives/your-patient-rights/medical-bill-rights/get-help/medical-bill-guides-resources/check-your-medical-bill-errors" target="_blank" rel="noopener">&ldquo;your share&rdquo; amount is the same as what&rsquo;s on your bill</a>.</li>
    <li><strong>Call the hospital or clinic,</strong> not the number on the mystery bill. Say: &ldquo;Does [name] bill for you or for a doctor group that works there?&rdquo;</li>
    <li><strong>Go to the payment site yourself.</strong> Type the address from the company&rsquo;s official page or your paper statement.</li>
    <li><strong>Get it itemized.</strong> You want a date, a description and a code for every charge.</li>
</ol>

<div class="key-takeaway">
    <h3>Need the hospital&rsquo;s real details for step 3?</h3>
    <p>Look the hospital up in our <a href="/hospitals/">hospital directory</a> so you aren&rsquo;t relying on contact details printed on a bill you don&rsquo;t trust yet.</p>
</div>

<h2 id="search-ads">A search engine can send you to the wrong payment page</h2>

<p>Searching &ldquo;pay [hospital] bill&rdquo; may bring up a payment service that has no tie to the hospital. In August 2026 the FTC announced that the bill-payment company Doxo will pay <a href="https://www.ftc.gov/news-events/news/press-releases/2026/08/bill-payment-firm-doxo-pay-21-million-settle-ftc-allegations-it-deceived-consumers-charged-them-add" target="_blank" rel="noopener">$2.1 million to settle allegations</a> that it used misleading search ads to pose as people&rsquo;s billers and added delivery fees that were not clearly disclosed. <a href="https://abc7news.com/19729984/" target="_blank" rel="noopener">ABC7 San Francisco reported</a> that, according to the FTC, Doxo had no relationship with most of those billers. Doxo told the station its service simplifies bill paying and that it will keep working with the agency.</p>

<p>The practical lesson covers any payment site: start from the hospital&rsquo;s or doctor group&rsquo;s own page, and look at the total before you press pay. If a fee appears that isn&rsquo;t on your bill, back out and call the provider.</p>

<h2 id="not-listed">Name not on the list?</h2>

<table>
    <thead><tr><th>What the paper says</th><th>What it likely is</th><th>Your next move</th></tr></thead>
    <tbody>
        <tr><td>&ldquo;This is an attempt to collect a debt&rdquo;</td><td>A debt collector</td><td>Ask for validation in writing. The CFPB says you have <a href="https://www.consumerfinance.gov/ask-cfpb/what-information-does-a-debt-collector-have-to-give-me-about-a-debt-theyre-trying-to-collect-from-me-en-331/" target="_blank" rel="noopener">30 days to dispute in writing</a> after you get the collector&rsquo;s notice.</td></tr>
        <tr><td>&ldquo;Physicians,&rdquo; &ldquo;Associates&rdquo; or &ldquo;Medical Group&rdquo;</td><td>A doctor group</td><td>Ask the hospital which specialty it covers</td></tr>
        <tr><td>&ldquo;On behalf of [hospital]&rdquo;</td><td>An outside office working hospital accounts</td><td>Ask the hospital to confirm, and ask about its financial assistance</td></tr>
        <tr><td>A city, county or fire department</td><td>Often an ambulance bill</td><td>See our <a href="/guides/ambulance-bill/">ambulance bill guide</a></td></tr>
        <tr><td>Only a link and an amount</td><td>Not enough to tell</td><td>Don&rsquo;t pay. Read <a href="/guides/medical-bill-text-message-real-or-fake/">how to check a billing text</a></td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <h3>No record of the visit anywhere?</h3>
    <p>If neither your insurer nor the hospital can find it, someone may have used your details by mistake or on purpose. Start with <a href="/guides/medical-identity-theft-bills/">bills for care you never got</a>.</p>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Is MyDocBill a real website?</h3>
        <p>Yes. MyDocBill is the patient payment portal of Zotec Partners, which bills for medical practices. Zotec's patient page tells people to have a statement handy for the account number, or to call the toll-free number on the statement. A message that mentions MyDocBill still needs checking, because anyone can type a real company's name.</p>
    </div>
    <div class="faq-item">
        <h3>What does 'early-out' mean on a hospital account?</h3>
        <p>It means an outside company is contacting patients about unpaid balances before the account goes to bad debt or collections. ElevatePFS describes its early-out service that way. The hospital usually still controls the account, so its billing office can tell you whether the company is working for it.</p>
    </div>
    <div class="faq-item">
        <h3>Why is the name on my card statement different from the hospital?</h3>
        <p>The payment may have been processed under the doctor group's legal name or the billing company's name. Vituity, for example, says its patients may be billed under names such as CEP America. Compare the amount and date with your receipt before you dispute the card charge.</p>
    </div>
    <div class="faq-item">
        <h3>What if nobody can tell me what the bill is for?</h3>
        <p>Don't pay it yet. Ask the sender in writing for the patient name, date of service, facility and an itemized list of charges. If your insurer and the hospital have no record of the visit, treat it as a possible identity mix-up and look at our guide on bills for care you never got.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://zotecpartners.com/resources/mydocbill-enhances-the-patient-experience-with-billing-transparency-and-convenience/" target="_blank" rel="noopener">Zotec Partners &mdash; How MyDocBill works</a></li>
    <li><a href="https://apsmedbill.com" target="_blank" rel="noopener">APS Medical Billing &mdash; Company site</a></li>
    <li><a href="https://ventrahealth.com/bill-pay/" target="_blank" rel="noopener">Ventra Health &mdash; Patient Bill Pay</a></li>
    <li><a href="https://www.vituity.com/patients/billing/new-bill/" target="_blank" rel="noopener">Vituity &mdash; Patient Billing</a></li>
    <li><a href="https://www.soundphysicians.com/patient-resources/" target="_blank" rel="noopener">Sound Physicians &mdash; Patient resources</a></li>
    <li><a href="https://elevatepfs.com/services/self-pay-early-out/" target="_blank" rel="noopener">ElevatePFS &mdash; Self-Pay / Early Out</a></li>
    <li><a href="https://www.cms.gov/initiatives/your-patient-rights/medical-bill-rights/get-help/medical-bill-guides-resources/check-your-medical-bill-errors" target="_blank" rel="noopener">CMS &mdash; Check your medical bill for errors</a></li>
    <li><a href="https://www.ftc.gov/news-events/news/press-releases/2026/08/bill-payment-firm-doxo-pay-21-million-settle-ftc-allegations-it-deceived-consumers-charged-them-add" target="_blank" rel="noopener">FTC &mdash; Bill Payment Firm Doxo to Pay $2.1 Million to Settle FTC Allegations</a></li>
</ul>
""",
})
