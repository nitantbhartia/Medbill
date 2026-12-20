from guides import register, _embed

register("surprise-ambulance-bill", {
    "title": "Got a Surprise Ambulance Bill? Here's What To Do",
    "meta_description": "Ground ambulances are excluded from the No Surprises Act, but you can still negotiate. Learn typical costs, state protections, and how to reduce a surprise ambulance bill.",
    "published": "2026-04-06",
    "reviewed_on": "2026-12-15",
    "category": "Patient Rights",
    "faqs": [
        {
            "question": "Why is my ground ambulance bill so high even though I have insurance?",
            "answer": "Many ground ambulance services are operated by private companies that are out-of-network with most insurers. Because ground ambulances are exempt from the No Surprises Act, they can bill you the difference between their full rate and what your insurer paid — a practice called balance billing. The average ground ambulance ride costs $1,200–$2,500 before insurance, and out-of-network balance bills frequently exceed $1,000.",
        },
        {
            "question": "Is air ambulance covered by the No Surprises Act?",
            "answer": "Yes. Air ambulance services (helicopter and fixed-wing transport) are covered by the No Surprises Act. Air ambulance providers cannot balance bill you beyond your in-network cost-sharing amount. If you received an air ambulance balance bill after January 1, 2022, file a complaint with CMS at nsa-idr.cms.gov.",
        },
        {
            "question": "What states have ground ambulance balance billing protections?",
            "answer": "As of 2026, states with ground ambulance balance billing protections include California, New York, Texas, Washington, and Colorado (private ambulance companies only). Illinois protections start January 1, 2027. These laws cover state-regulated health plans, so many employer plans are left out. Check your state insurance department's website for current rules.",
        },
    ],
    "body": f"""<article>
<h1>Got a Surprise Ambulance Bill? Here's What To Do</h1>

<div class="answer-box">
  <strong>Quick Answer:</strong> Ground ambulances are specifically excluded from the No Surprises Act, which means private ambulance companies can legally balance bill you. Air ambulances are covered. For a ground ambulance bill, your best options are negotiating directly with the provider, applying for financial hardship programs, and checking whether your state has its own ground ambulance protections.
</div>

<h2>Why Ambulance Bills Are So Confusing</h2>
<p>You didn't choose the ambulance. In an emergency, a 911 dispatcher or ER staff sent it. You may not even know which company transported you or whether they're in-network. Then a bill for $1,500 or more arrives weeks later — sometimes after insurance already paid — and it's not clear what you actually owe.</p>
<p>Ambulance billing is one of the most patient-hostile corners of medical billing because of two converging factors: the captive nature of emergency transport (you can't shop around) and the federal law carve-out that leaves ground ambulances outside patient billing protections.</p>

<h2>The No Surprises Act: What It Covers and What It Doesn't</h2>
<p>The No Surprises Act (effective January 1, 2022) protects patients from surprise bills for emergency care and out-of-network providers at in-network facilities. But Congress explicitly exempted ground ambulances during the legislative process, citing concerns about rural service disruption.</p>
<ul>
  <li><strong>Ground ambulance (by road): NOT covered by NSA.</strong> Private and municipal ground ambulance companies can bill you the full balance above what your insurer pays.</li>
  <li><strong>Air ambulance (helicopter or fixed-wing): COVERED by NSA.</strong> Air ambulance providers cannot balance bill beyond your in-network cost-sharing. If you received an air ambulance balance bill after January 2022, you have a legal remedy.</li>
</ul>
<p>Congress did create a Ground Ambulance and Patient Billing Advisory Committee to study the issue, but as of 2026 no comprehensive federal protection has been enacted for ground ambulance services.</p>

<h2>What Ground Ambulance Bills Typically Cost</h2>
<p>Ground ambulance charges vary significantly by provider type (municipal, private, fire department) and by geography, but typical ranges are:</p>
<ul>
  <li><strong>Base rate:</strong> $800–$1,800 just for the response and transport, before any mileage fees.</li>
  <li><strong>Mileage:</strong> $15–$40 per mile. A 10-mile transport adds $150–$400 to the bill.</li>
  <li><strong>Advanced Life Support (ALS) vs. Basic Life Support (BLS):</strong> ALS transport (when paramedics provide advanced interventions) typically runs $1,400–$2,500+. BLS transport (basic monitoring) runs $800–$1,500.</li>
  <li><strong>Total billed amount:</strong> $1,200–$2,500+ for a typical urban or suburban ground transport. In rural areas or for long-distance transfers, bills can exceed $4,000.</li>
</ul>
<p>Your insurer will pay a portion — often based on the Medicare rate for ambulance services or a contracted rate if the ambulance company is in-network. The remainder may be billed to you as a balance.</p>

{_embed(mode="cost", title="Check What Medicare Pays for Ambulance Transport", subtitle="A0428 (BLS) and A0427 (ALS) are the key HCPCS codes")}

<h2>Check If You're Actually Protected by State Law</h2>
<p>While federal law leaves you exposed, many states have enacted their own ground ambulance protections. Before negotiating or paying, check your state's rules:</p>
<ul>
  <li><strong>New York:</strong> For emergency ambulance care, the ambulance service <a href="https://newyork.public.law/laws/n.y._insurance_law_section_3216" target="_blank" rel="noopener">must take the insurer&rsquo;s payment as payment in full</a>. It can bill you only for your copay, coinsurance or deductible.</li>
  <li><strong>California:</strong> Since 2024, state-regulated plan members <a href="https://california.public.law/codes/health_and_safety_code_section_1371.56" target="_blank" rel="noopener">owe no more than their in-network cost share</a> for an out-of-network ground ambulance.</li>
  <li><strong>Texas:</strong> State-regulated plan members <a href="https://statutes.capitol.texas.gov/Docs/IN/htm/IN.1271.htm" target="_blank" rel="noopener">can be billed only their plan&rsquo;s cost share</a> (section 1271.159). This law expires September 1, 2027.</li>
  <li><strong>Washington:</strong> Out-of-network ground ambulances <a href="https://app.leg.wa.gov/rcw/default.aspx?cite=48.49.200" target="_blank" rel="noopener">may not balance bill</a> for covered services.</li>
  <li><strong>Colorado:</strong> The ban covers <a href="https://doi.colorado.gov/insurance-products/health-insurance/health-insurance-initiatives/out-of-network-health-care" target="_blank" rel="noopener">private ground ambulance companies</a>, not fire departments or government services.</li>
  <li><strong>Illinois:</strong> A <a href="https://www.ilga.gov/documents/legislation/ilcs/documents/021500050K356z.3a.htm" target="_blank" rel="noopener">ground ambulance ban</a> starts January 1, 2027.</li>
</ul>
<p>Contact your state insurance commissioner's office to ask specifically: "Does my state have ground ambulance balance billing protections?" This is a yes/no question they can answer quickly. If the answer is yes, file a complaint immediately — you may owe nothing beyond your standard cost-sharing.</p>

<h2>If Your Air Ambulance Was Out-of-Network: File an NSA Complaint</h2>
<p>Air ambulance balance bills have a clear federal remedy. If you received a balance bill for helicopter or fixed-wing transport after January 1, 2022:</p>
<ol>
  <li>File a complaint at <strong>nsa-idr.cms.gov</strong> or call 1-800-985-3059.</li>
  <li>Your cost-sharing is capped at your in-network amount.</li>
  <li>The provider and insurer must resolve the payment dispute through the IDR process without involving you.</li>
</ol>

<h2>How to Negotiate a Ground Ambulance Bill</h2>
<p>Since federal law doesn't protect you here, negotiation is your primary tool. The good news: ambulance companies — especially municipal and nonprofit providers — have financial hardship programs and regularly accept reduced payments.</p>

<h3>Step 1: Verify the bill is accurate</h3>
<p>Ambulance bills contain the same types of errors as hospital bills. Request an itemized statement and check:</p>
<ul>
  <li>Was the correct level of service billed? ALS vs. BLS is often upcoded. If no advanced interventions were used during your transport, you should be billed for BLS.</li>
  <li>Is the mileage correct? Check your transport distance using Google Maps as a rough guide.</li>
  <li>Was insurance applied correctly? Verify your insurer received and processed the claim.</li>
</ul>

<h3>Step 2: Ask about financial hardship programs</h3>
<p>Many ambulance services — particularly fire department EMS and hospital-based services — have income-based financial assistance programs. Call the billing department and ask directly: "Do you have a financial hardship application?" Some providers will reduce or eliminate the balance for patients below certain income thresholds.</p>

<h3>Step 3: Negotiate a reduced settlement</h3>
<p>For balance bills above $500, it is worth calling the billing department and making a direct offer:</p>
<ul>
  <li>Reference the Medicare rate for ambulance services as a baseline (around $300–$600 for a typical BLS transport under the ambulance fee schedule).</li>
  <li>Offer to pay the Medicare rate or a percentage of the balance as a lump-sum settlement.</li>
  <li>Explain any financial hardship directly. Many ambulance billing departments have discretion to accept reduced payments without a formal hardship program.</li>
  <li>Get any agreement in writing before paying.</li>
</ul>

<h3>Step 4: Request a payment plan</h3>
<p>If you cannot pay the full balance, ask for an interest-free payment plan. Most ambulance billing departments will set up a monthly arrangement — even $25–$50/month keeps the account out of collections while you work through other options.</p>

<h2>If the Bill Goes to Collections</h2>
<p>If an ambulance balance bill goes to collections before you've had a chance to address it:</p>
<ul>
  <li>Send a debt validation letter requesting an itemized statement and proof of the original charge.</li>
  <li>Contact the original ambulance provider to ask about hardship programs — many providers will still work with you even after sending to collections.</li>
  <li>Negotiate with the collection agency. Ambulance debt is treated like any other medical debt: collectors purchase it at a discount and have room to negotiate.</li>
  <li>Under the credit bureaus' own rules, paid medical collections are removed (since July 2022) and unpaid collections under $500 aren't reported (since April 2023).</li>
</ul>

<h2>What to Do Right Now</h2>
<ol>
  <li>Get the itemized bill and verify accuracy.</li>
  <li>Check if your state has ground ambulance balance billing protections.</li>
  <li>If the transport was by air, file an NSA complaint immediately.</li>
  <li>Contact the ambulance billing department and ask about financial hardship programs.</li>
  <li>If no hardship program applies, negotiate a lump-sum settlement using the Medicare rate as your anchor.</li>
  <li>Get any agreed reduction in writing before paying.</li>
</ol>

<h2 id="sources">Sources</h2>
<ul class="sources-list">
    <li><a href="https://california.public.law/codes/health_and_safety_code_section_1371.56" target="_blank" rel="noopener">California Health and Safety Code 1371.56</a></li>
    <li><a href="https://newyork.public.law/laws/n.y._insurance_law_section_3216" target="_blank" rel="noopener">New York Insurance Law 3216</a></li>
    <li><a href="https://statutes.capitol.texas.gov/Docs/IN/htm/IN.1271.htm" target="_blank" rel="noopener">Texas Insurance Code Chapter 1271</a></li>
    <li><a href="https://app.leg.wa.gov/rcw/default.aspx?cite=48.49.200" target="_blank" rel="noopener">Washington RCW 48.49.200</a></li>
    <li><a href="https://doi.colorado.gov/insurance-products/health-insurance/health-insurance-initiatives/out-of-network-health-care" target="_blank" rel="noopener">Colorado Division of Insurance &mdash; Out-of-network health care</a></li>
    <li><a href="https://www.ilga.gov/documents/legislation/ilcs/documents/021500050K356z.3a.htm" target="_blank" rel="noopener">Illinois Insurance Code 356z.3a</a></li>
</ul>
</article>""",
})
