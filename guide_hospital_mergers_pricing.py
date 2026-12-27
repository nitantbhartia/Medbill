"""Guide: Hospital Mergers Are Making Your Bills Higher."""

from guides import register, _embed

register("hospital-mergers-higher-prices", {
    "title": "Hospital Mergers Are Making Your Bills Higher",
    "meta_description": 'Research links hospital mergers to higher prices for private insurance. See what KFF and RAND report, how to spot consolidation, and what you can do.',
    "published": "2026-02-20",
    "author": "BillKarma Team",
    "category": "Billing Basics",
    "faqs": [
        {
            "q": 'Do hospital mergers raise prices?',
            "a": 'Often, yes. A KFF brief reports a research review in which estimated price increases from hospital mergers ranged from 3 to 65 percent. The range is wide because mergers, local markets and study methods differ. A higher negotiated price can raise what you pay through your deductible and coinsurance.',
        },
        {
            "q": 'How can I tell if the hospitals in my area have merged?',
            "a": 'Look at who owns each hospital. Check the hospital website, the name on your bills, and local news. Your state health department or attorney general may also post merger reviews.',
        },
        {
            "q": 'Can the government stop a hospital merger?',
            "a": 'Sometimes. The Federal Trade Commission can challenge a merger it believes will harm competition. In 2024, Novant Health dropped its plan to buy two North Carolina hospitals after an appeals court blocked the deal while the FTC challenge went on.',
        },
        {
            "q": 'Can I still lower my bill in a consolidated market?',
            "a": 'You can ask. Get an itemized bill, check it for errors, apply for financial assistance, and ask what discount or payment plan the hospital offers. A lower bill is not guaranteed.',
        },
    ],
    "body": f"""
<p class="lead">When hospitals merge, patients can end up with fewer choices and higher prices. A <a href="https://www.kff.org/health-costs/issue-brief/ten-things-to-know-about-consolidation-in-health-care-provider-markets/" target="_blank" rel="noopener">KFF brief</a> reports a research review in which estimated price increases from hospital mergers ranged from <strong>3 to 65 percent</strong>.</p>

<h2 id="mechanism">1. How mergers can raise prices</h2>

<p>Hospitals and insurers negotiate prices. A hospital system that an insurer cannot easily leave out of its network has more power in that negotiation. A merger can give a system more of that power.</p>

<h2 id="research">2. What the research shows</h2>

<ul>
    <li><strong>How common:</strong> KFF counted <a href="https://www.kff.org/health-costs/issue-brief/what-we-know-about-provider-consolidation/" target="_blank" rel="noopener">778 hospital mergers from 2010 to 2017</a>.</li>
    <li><strong>How concentrated:</strong> One estimate cited by <a href="https://www.kff.org/health-costs/issue-brief/ten-things-to-know-about-consolidation-in-health-care-provider-markets/" target="_blank" rel="noopener">KFF</a> found the share of metro areas with highly concentrated hospital markets rose from 71% to 77% between 2017 and 2021.</li>
    <li><strong>Distant mergers:</strong> Studies of mergers between systems in different regions have estimated price increases of <a href="https://www.kff.org/health-costs/issue-brief/ten-things-to-know-about-consolidation-in-health-care-provider-markets/" target="_blank" rel="noopener">6% to 17%</a>.</li>
    <li><strong>Market power and price:</strong> A <a href="https://www.rand.org/pubs/research_reports/RRA1144-2.html" target="_blank" rel="noopener">RAND study</a> found that private insurers and employers paid about 254% of Medicare rates in 2022, and that market power explains more of the price differences between hospitals than the mix of Medicare and Medicaid patients.</li>
</ul>

{_embed(mode="cost", title="Look up what Medicare pays for your procedure", subtitle="Enter any CPT code from your bill to see the 2026 Medicare facility rate.")}

<h2 id="ftc">3. Merger challenges</h2>

<p>The Federal Trade Commission can challenge hospital mergers. In 2024 it challenged Novant Health&rsquo;s plan to buy two North Carolina hospitals from Community Health Systems. An appeals court blocked the deal while the case went on, and <a href="https://www.ftc.gov/news-events/news/press-releases/2024/07/statement-regarding-termination-novant-healths-acquisition-hospitals-community-health-systems" target="_blank" rel="noopener">Novant then dropped it</a>. Many mergers go ahead without a challenge.</p>

<h2 id="spot-consolidation">4. Signs your local hospitals have consolidated</h2>

<ul>
    <li>Several hospitals near you use the same system name.</li>
    <li>A community hospital bill comes from a larger system.</li>
    <li>Services your local hospital used to offer have moved to another of the system&rsquo;s sites.</li>
</ul>

<h2 id="what-to-do">5. What you can do</h2>

<p><strong>Before a planned procedure:</strong></p>
<ol>
    <li>Ask your insurer for the price at each in-network site. Include surgery centers and imaging centers that are not owned by a hospital.</li>
    <li>Ask your doctor whether the procedure can safely be done somewhere else.</li>
    <li>Compare the hospitals near you in the <a href="/hospitals/">BillKarma hospital directory</a>.</li>
</ol>

<p><strong>After you get a bill:</strong></p>
<ol>
    <li>Ask for the itemized bill and check that you received each item on it.</li>
    <li>Compare charges with Medicare rates for the same codes. Medicare rates are a reference point, not a price the hospital has to accept.</li>
    <li>Ask about financial assistance. Tax-exempt hospitals must have a written policy.</li>
    <li>Ask for a discount or a payment plan and get the answer in writing.</li>
</ol>

<div class="key-takeaway">
    <strong>Already have a bill?</strong> <a href="/scan">Upload it to BillKarma</a> to check the line items.
</div>

<h2 id="faq">Frequently asked questions</h2>

<div class="faq-section">
    <div class="faq-item">
        <h3>Do hospital mergers raise prices?</h3>
        <p>Often, yes. A KFF brief reports a research review in which estimated price increases from hospital mergers ranged from 3 to 65 percent. The range is wide because mergers, local markets and study methods differ. A higher negotiated price can raise what you pay through your deductible and coinsurance.</p>
    </div>
    <div class="faq-item">
        <h3>How can I tell if the hospitals in my area have merged?</h3>
        <p>Look at who owns each hospital. Check the hospital website, the name on your bills, and local news. Your state health department or attorney general may also post merger reviews.</p>
    </div>
    <div class="faq-item">
        <h3>Can the government stop a hospital merger?</h3>
        <p>Sometimes. The Federal Trade Commission can challenge a merger it believes will harm competition. In 2024, Novant Health dropped its plan to buy two North Carolina hospitals after an appeals court blocked the deal while the FTC challenge went on.</p>
    </div>
    <div class="faq-item">
        <h3>Can I still lower my bill in a consolidated market?</h3>
        <p>You can ask. Get an itemized bill, check it for errors, apply for financial assistance, and ask what discount or payment plan the hospital offers. A lower bill is not guaranteed.</p>
    </div>
</div>

<h2 id="sources">Sources</h2>

<ul class="sources-list">
    <li><a href="https://www.kff.org/health-costs/issue-brief/ten-things-to-know-about-consolidation-in-health-care-provider-markets/" target="_blank" rel="noopener">KFF: Ten things to know about consolidation in health care provider markets</a></li>
    <li><a href="https://www.kff.org/health-costs/issue-brief/what-we-know-about-provider-consolidation/" target="_blank" rel="noopener">KFF: What we know about provider consolidation</a></li>
    <li><a href="https://www.rand.org/pubs/research_reports/RRA1144-2.html" target="_blank" rel="noopener">RAND: Prices paid to hospitals by private health plans (2022 data)</a></li>
    <li><a href="https://www.ftc.gov/news-events/news/press-releases/2024/07/statement-regarding-termination-novant-healths-acquisition-hospitals-community-health-systems" target="_blank" rel="noopener">FTC: Statement on the end of the Novant Health hospital acquisition (2024)</a></li>
</ul>
""",
})
