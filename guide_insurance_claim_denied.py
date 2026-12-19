"""Guide: Insurance Claim Denied — What to Do."""

from guides import register, _embed

register("insurance-claim-denied-what-to-do", {
    "title": "Insurance Claim Denied? Here's Exactly What to Do (2026)",
    "meta_description": "Insurance denied your claim? Learn the most common denial reasons, your ACA appeal rights, and how to write an effective appeal, step by step.",
    "published": "2026-04-05",
    "reviewed_on": "2026-12-15",
    "author": "BillKarma Team",
    "category": "Appeals & Disputes",
    "faqs": [
        {
            "q": "How long do I have to appeal a denied insurance claim?",
            "a": "Under the ACA, you have at least 180 days (6 months) from receiving the denial notice to file an internal appeal with your insurance company. For urgent care situations, you can request an expedited appeal decided within 72 hours. After the internal appeal is exhausted, you have additional time to request external independent review — typically 4 months from the internal appeal decision.",
        },
        {
            "q": "What is an external review and how is it different from an internal appeal?",
            "a": "An internal appeal is reviewed by your insurance company. An external review is decided by an independent organization (IRO — Independent Review Organization) that has no financial relationship with your insurer. The IRO's decision is binding on the insurance company. You have the right to external review if your internal appeal is denied and the denied claim is $100 or more (some states have lower thresholds). External review decisions overturn insurer denials in a significant portion of cases.",
        },
        {
            "q": "What does 'not medically necessary' mean as a denial reason?",
            "a": "'Not medically necessary' means your insurer determined the treatment or service doesn't meet their clinical criteria for medical necessity — usually because it doesn't match criteria from organizations like InterQual or MCG. This is one of the most appealed denial reasons. To overturn it, you need a letter of medical necessity from your doctor explaining why the specific treatment is necessary for your specific condition, supported by clinical guidelines or peer-reviewed research.",
        },
        {
            "q": "Can my employer's health plan deny my claim differently than a marketplace plan?",
            "a": "Yes. Employer-sponsored self-funded health plans are governed by ERISA (Employee Retirement Income Security Act), not the ACA marketplace regulations. ERISA plans must still provide internal appeals, but the external review process and state insurance commissioner oversight differ. For ERISA plans, federal court may ultimately be your recourse if external review doesn't resolve the denial. The Department of Labor (not CMS) oversees ERISA plan compliance.",
        },
        {
            "q": "Is there free help available for appealing denied claims?",
            "a": "Yes. The ACA requires states to establish Consumer Assistance Programs (CAPs) that provide free help navigating appeals and disputes. Not all states have active programs — check healthcare.gov/appeal-insurance-company/get-help for your state. Patient advocacy organizations, disease-specific nonprofits (for cancer, rare diseases, etc.), and hospital social workers can also provide free assistance. Legal aid organizations may help with complex cases.",
        },
    ],
    "body": f"""
<p class="lead">Your insurance company denied your claim. It feels like a dead end&mdash;but it&rsquo;s not. On HealthCare.gov plans in 2024, insurers reversed their decision in about one in three internal appeals, according to <a href="https://www.kff.org/patient-consumer-protections/claims-denials-and-appeals-in-aca-marketplace-plans-in-2024/" target="_blank" rel="noopener">KFF</a>. Insurers count on the fact that most patients won&rsquo;t fight back. Here is exactly what to do, step by step.</p>

<div class="answer-box" style="background:#e8f5e9;border-left:4px solid #2e7d32;padding:1.25rem 1.5rem;margin:1.5rem 0;border-radius:4px;">
    <strong>Direct answer:</strong> You have the legal right to appeal any denied insurance claim. First, file an internal appeal with your insurer within 180 days of the denial. If that fails, request external review by an independent organization&mdash;the insurer must accept this review and is bound by its decision. Your doctor&rsquo;s letter of medical necessity and clinical guidelines are your most powerful appeal tools.
</div>

<nav class="toc">
    <h2>In this guide</h2>
    <ol>
        <li><a href="#denial-reasons">Most common denial reasons</a></li>
        <li><a href="#internal-appeal">Your right to internal appeal under the ACA</a></li>
        <li><a href="#external-review">External independent review</a></li>
        <li><a href="#how-to-appeal">How to write an effective appeal</a></li>
        <li><a href="#erisa-plans">ERISA plans: employer insurance appeals</a></li>
        <li><a href="#free-help">Free help from Consumer Assistance Programs</a></li>
        <li><a href="#state-complaints">State insurance commissioner complaints</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
        <li><a href="#sources">Sources</a></li>
    </ol>
</nav>

<h2 id="denial-reasons">1. Most common denial reasons</h2>

<p>Before you appeal, understand <em>why</em> the claim was denied&mdash;the denial letter is legally required to state the specific reason and the clinical criteria used. Here are the most common denial categories and what they mean for your appeal strategy:</p>

<table>
    <thead>
        <tr><th>Denial Reason</th><th>What It Means</th><th>Best Appeal Strategy</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Not medically necessary</strong></td><td>Insurer says the treatment doesn&rsquo;t meet their clinical criteria</td><td>Letter of medical necessity + peer-reviewed clinical guidelines</td></tr>
        <tr><td><strong>Out-of-network provider</strong></td><td>Provider not in your plan network</td><td>Show no in-network alternative was available, or apply No Surprises Act protections</td></tr>
        <tr><td><strong>Missing prior authorization</strong></td><td>Insurer required pre-approval that wasn&rsquo;t obtained</td><td>Request retro-authorization; argue medical urgency precluded prior auth</td></tr>
        <tr><td><strong>Wrong billing code</strong></td><td>CPT or diagnosis code error in the claim</td><td>Ask provider to correct and resubmit; often resolved without formal appeal</td></tr>
        <tr><td><strong>Coverage exclusion</strong></td><td>Your plan specifically excludes the service</td><td>Check if exclusion applies; external review may find exclusion improperly applied</td></tr>
        <tr><td><strong>Timely filing</strong></td><td>Claim submitted after the filing deadline</td><td>Provide documentation showing timely submission or exceptional circumstances</td></tr>
        <tr><td><strong>Experimental / investigational</strong></td><td>Insurer classifies treatment as unproven</td><td>Cite FDA approval, clinical guidelines, peer-reviewed literature showing established use</td></tr>
    </tbody>
</table>

<p>Before drafting an appeal, call your insurer&rsquo;s member services and ask for the <strong>specific clinical criteria</strong> used to deny the claim (e.g., InterQual Level of Care criteria). You have the right to this information. Knowing exactly which criterion your case didn&rsquo;t meet helps you target your appeal precisely.</p>

<h2 id="internal-appeal">2. Your right to internal appeal under the ACA</h2>

<p>The Affordable Care Act guarantees you the right to appeal any adverse benefit determination. Key rules:</p>

<ul>
    <li><strong>180 days to file:</strong> You have at least 180 days from the date of the denial notice to submit an internal appeal. Many plans give longer&mdash;check your Summary Plan Description.</li>
    <li><strong>Decision timeline:</strong> The insurer must decide your appeal within 60 days for non-urgent claims, 30 days for pre-service (before you receive care), and <strong>72 hours for urgent/concurrent care</strong>.</li>
    <li><strong>New reviewers required:</strong> The internal appeal cannot be reviewed by the same person who made the initial denial decision.</li>
    <li><strong>New information welcome:</strong> Submit additional medical records, doctor letters, and clinical guidelines that were not part of the original claim.</li>
    <li><strong>Written decision required:</strong> The insurer must provide a written decision explaining the specific reasons and clinical basis for upholding or reversing the denial.</li>
    <li><strong>Simultaneous external review:</strong> For urgent care, you can request external review at the same time as your internal appeal (you don&rsquo;t need to wait for internal appeal exhaustion).</li>
</ul>

<div class="key-takeaway">
    <strong>Get everything in writing.</strong> Call your insurer&rsquo;s appeals department, but follow up every call with a written letter or email summarizing what was discussed. Keep copies of all correspondence, your denial letter, your EOB, and anything you submit. You will need this paper trail if the dispute escalates to external review or legal action.
</div>

<h2 id="external-review">3. External independent review</h2>

<p>If your internal appeal is denied (or if 60 days pass without a decision), you can request external review by an Independent Review Organization (IRO):</p>

<ol>
    <li><strong>Who can request:</strong> You (or your authorized representative, such as your doctor or a patient advocate).</li>
    <li><strong>Eligibility:</strong> Most denied claims of $100 or more are eligible. Coverage denials and rescissions (cancellations) are covered. Benefit amount disputes (how much the plan pays) may not qualify.</li>
    <li><strong>Process:</strong> The insurer must provide you with contact information for the IRO. You submit your case materials. The IRO is an accredited, independent organization with no financial relationship to your insurer.</li>
    <li><strong>Timeline:</strong> The IRO must decide within <strong>45 days</strong> for standard requests, <strong>72 hours</strong> for urgent/expedited requests.</li>
    <li><strong>Binding decision:</strong> The IRO&rsquo;s decision is final and binding on the insurer. If the IRO reverses the denial, the insurer must pay the claim. You are not bound by the decision&mdash;you can still pursue legal action if the external review upholds the denial.</li>
    <li><strong>No cost to you:</strong> External review is free for the consumer (the insurer pays the IRO fees).</li>
</ol>

<p><strong>Success rates matter:</strong> External reviews overturn insurer denials at a meaningful rate&mdash;particularly for medical necessity denials where the IRO can weigh clinical evidence without the insurer&rsquo;s financial interest in the outcome.</p>

<h2 id="how-to-appeal">4. How to write an effective appeal</h2>

<p>A strong appeal has four components:</p>

<ol>
    <li>
        <strong>Letter of medical necessity from your doctor.</strong> This is the single most important document. Your doctor should write a detailed letter explaining:
        <ul>
            <li>Your specific diagnosis and its severity</li>
            <li>Why this specific treatment is the most appropriate option</li>
            <li>What alternatives were tried or considered and why they are inadequate</li>
            <li>The expected outcome and risk of not receiving the treatment</li>
            <li>How the treatment meets the insurer&rsquo;s clinical criteria (if you obtained those criteria)</li>
        </ul>
    </li>
    <li>
        <strong>Clinical guidelines and peer-reviewed literature.</strong> Cite guidelines from medical specialty societies (e.g., American College of Cardiology, American Cancer Society, Endocrine Society) and peer-reviewed studies showing the treatment is the standard of care. If the insurer used InterQual criteria, cite the same criteria and show how your case meets them.
    </li>
    <li>
        <strong>Your appeal letter.</strong> Keep it factual and organized. State: (a) what was denied; (b) why the denial is incorrect; (c) what evidence you&rsquo;re providing; (d) the decision you are requesting. Avoid emotional language&mdash;insurers respond to clinical and legal arguments.
    </li>
    <li>
        <strong>Supporting records.</strong> Include relevant medical records, prior treatment history, lab results, imaging reports, and any prior authorization correspondence.
    </li>
</ol>

<p><strong>Peer-to-peer review:</strong> Before or during the internal appeal, your doctor can request a peer-to-peer review&mdash;a direct conversation with the insurer&rsquo;s medical reviewer. Many denials are overturned at this stage when a physician speaks directly to another physician. Ask your doctor to request this immediately upon denial.</p>

<div class="guide-cta-inline">
    <h3>What BillKarma does</h3>
    <p>Upload your denial letter or EOB and BillKarma&rsquo;s free check reads the reason and the codes, and shows what the denial means, your appeal deadline and what to gather. If you want, it can also write an appeal letter you send in your own name. BillKarma is not a law firm and is not acting as your legal representative.</p>
    <a href="/appeals/">Check your denial free</a>
</div>

<h2 id="erisa-plans">5. ERISA plans: employer insurance appeals</h2>

<p>If your health insurance comes through your employer and is self-funded (the employer pays claims directly using an administrator like Cigna or Aetna as a third-party processor), your plan is governed by <strong>ERISA</strong> rather than state insurance law:</p>

<ul>
    <li>ERISA plans must follow federal internal appeal and external review requirements</li>
    <li>State insurance commissioner complaints generally cannot force action on ERISA plan decisions</li>
    <li>The <strong>Department of Labor Employee Benefits Security Administration (EBSA)</strong> handles ERISA complaints at dol.gov/agencies/ebsa</li>
    <li>If external review fails, ERISA allows you to sue the plan in federal court for benefits wrongfully denied</li>
    <li>ERISA litigation uses an &ldquo;arbitrary and capricious&rdquo; standard of review in most cases&mdash;courts defer to the plan unless the denial was unreasonable or contrary to clinical evidence</li>
    <li>An ERISA attorney can often take these cases on contingency for significant claims</li>
</ul>

<h2 id="free-help">6. Free help from Consumer Assistance Programs</h2>

<p>You don&rsquo;t have to navigate this alone. Free resources include:</p>

<ul>
    <li><strong>State Consumer Assistance Programs (CAPs):</strong> ACA-required programs that provide free help with insurance complaints and appeals. Find yours at healthcare.gov/appeal-insurance-company/get-help.</li>
    <li><strong>Patient advocacy organizations:</strong> Disease-specific nonprofits (cancer, rare disease, chronic illness) often have staff who help patients appeal denials for specific treatments.</li>
    <li><strong>Hospital patient advocates and social workers:</strong> If the claim involves a hospital stay, the hospital&rsquo;s financial counselors or social workers can help navigate appeals&mdash;it&rsquo;s in the hospital&rsquo;s interest for your claim to be paid.</li>
    <li><strong>Legal aid societies:</strong> For low-income patients, local legal aid organizations may provide free legal representation in insurance disputes.</li>
    <li><strong>BillKarma:</strong> BillKarma can automatically generate appeal letters based on your specific denial reason, EOB, and medical records.</li>
</ul>

<h2 id="state-complaints">7. State insurance commissioner complaints</h2>

<p>Filing a complaint with your state&rsquo;s insurance commissioner serves two purposes: it creates an official record of the dispute and can trigger an investigation that pressures the insurer to resolve the claim. Find your state commissioner at naic.org/consumer_home.htm.</p>

<p><strong>When a state complaint is most effective:</strong></p>

<ul>
    <li>The insurer failed to follow required timelines for decisions</li>
    <li>The denial letter didn&rsquo;t include the required clinical rationale</li>
    <li>The insurer refused to provide the clinical criteria used to deny the claim</li>
    <li>You received a balance bill that appears to violate state surprise billing laws</li>
</ul>

<p>Remember: state insurance commissioners have jurisdiction over fully insured plans (individual, small group, marketplace). They generally cannot regulate self-funded ERISA employer plans.</p>

<div class="cta-box" style="background:#f3f4f6;border:2px solid #4f46e5;padding:1.5rem;margin:2rem 0;border-radius:6px;text-align:center;">
    <strong style="font-size:1.1rem;">Ready to appeal your denied claim?</strong>
    <p style="margin:.75rem 0;">BillKarma generates customized appeal letters based on your denial reason&mdash;no legal expertise required.</p>
    <a href="/fight-debt" style="background:#4f46e5;color:#fff;padding:.75rem 1.5rem;border-radius:4px;text-decoration:none;font-weight:600;">Generate My Appeal Letter &rarr;</a>
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>How long do I have to appeal a denied insurance claim?</h3>
        <p>At least 180 days from the denial notice to file an internal appeal under the ACA. Urgent care appeals must be decided within 72 hours. External review requests must typically be filed within 4 months of an internal appeal decision.</p>
    </div>

    <div class="faq-item">
        <h3>What is an external review and how is it different from an internal appeal?</h3>
        <p>An internal appeal is reviewed by your insurer. An external review is decided by an independent organization (IRO). The IRO&rsquo;s decision is binding on the insurer, not on you. External review is free and must be completed within 45 days (72 hours for urgent cases).</p>
    </div>

    <div class="faq-item">
        <h3>What does &ldquo;not medically necessary&rdquo; mean as a denial reason?</h3>
        <p>The insurer determined the treatment doesn&rsquo;t meet their clinical criteria. To appeal, get a detailed letter of medical necessity from your doctor that cites clinical guidelines and explains exactly why your case meets the criteria the insurer used.</p>
    </div>

    <div class="faq-item">
        <h3>Can my employer&rsquo;s health plan deny my claim differently than a marketplace plan?</h3>
        <p>Self-funded employer plans follow ERISA, not state law. Federal appeal rights still apply, but state insurance commissioners don&rsquo;t have jurisdiction. The Department of Labor and federal courts are the relevant oversight bodies for ERISA plan disputes.</p>
    </div>

    <div class="faq-item">
        <h3>Is there free help available for appealing denied claims?</h3>
        <p>Yes. State Consumer Assistance Programs, patient advocacy organizations, hospital social workers, legal aid societies, and BillKarma&rsquo;s automated appeal letter generator are all free resources.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.healthcare.gov/appeal-insurance-company-decision/" target="_blank" rel="noopener">HealthCare.gov &mdash; How to appeal an insurance company decision</a></li>
</ul>
""",
})
