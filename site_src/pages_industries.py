from site_src.layout import (
    DEMO_SANDBOX_NOTE,
    DEMO_URL,
    FRA_DEMO_ACCESS_NOTE,
    FRA_DEMO_URL,
    GAS_DEMO_ACCESS_NOTE,
    VAT_NOTE_HTML,
    render_page,
    render_scoping_form,
)
from site_src.pages_core import FRA_PORTAL_MOCKUP, GAS_PORTAL_MOCKUP
from site_src.pricing_config import render_pricing_section_body

# Configurable Solo Tier Order, Enquiry & Demo Links (Gas Safety #solo section ONLY)
SOLO_ORDER_MAILTO = (
    "mailto:sales@scutarilabs.com"
    "?subject=Order%3A%20Compliance%20Engine%20Solo%20(%C2%A3695%20ex-VAT)"
    "&body=Hi%20ScutariLabs%20Sales%2C%0A%0AI%27d%20like%20to%20get%20started%20with%20Compliance%20Engine%20Solo%20(%C2%A3695%20one-off%2C%20ex-VAT).%0A%0ABusiness%20name%3A%20%0AGas%20Safe%20ID%3A%20%0AExisting%20website%20%2F%20domain%3A%20%0APhone%20(optional)%3A%20%0A"
)
SOLO_TURNKEY_ORDER_MAILTO = (
    "mailto:sales@scutarilabs.com"
    "?subject=Order%3A%20Compliance%20Engine%20Solo%20Turnkey%20(%C2%A31%2C295%20ex-VAT)"
    "&body=Hi%20ScutariLabs%20Sales%2C%0A%0AI%27d%20like%20to%20get%20started%20with%20Compliance%20Engine%20Solo%20Turnkey%20(%C2%A31%2C295%20one-off%2C%20ex-VAT).%0A%0ABusiness%20name%3A%20%0AGas%20Safe%20ID%3A%20%0APreferred%20.co.uk%20domain%3A%20%0APhone%20(optional)%3A%20%0A"
)
SOLO_DEMO_URL = f"{DEMO_URL}/?preset=solo"
SOLO_ENQUIRY_MAILTO = (
    "mailto:sales@scutarilabs.com"
    "?subject=Solo%20Setup%20Enquiry%20(%C2%A3695%20%2F%20%C2%A31%2C295)"
    "&body=Hi%20ScutariLabs%20Sales%2C%0A%0AI%27d%20like%20to%20ask%20about%20Compliance%20Engine%20Solo%20%2F%20Solo%20Turnkey%20for%20a%201-van%20Gas%20Safe%20operation.%0A"
)


def build_industries_hub():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Industries &amp; Compliance Workflows</span>
        <h1>UK Gas Safety first. Plus Fire Risk Assessments and estate suites.</h1>
        <p class="lead">
          ScutariLabs focuses primarily on <strong>UK Gas &amp; Heating contractors</strong> and secondarily on <strong>Fire Risk Assessment (FRA) firms</strong> — with live demos for both — plus unified estate workflows for <strong>Housing Associations</strong> and <strong>Block Managing Agents</strong>.
        </p>
        <div class="cta-row">
          <a href="/demo" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
        </div>
        <div class="jump-pills" aria-label="Jump to industry vertical">
          <a class="jump-pill" href="/industries/gas-heating">Gas Safety &amp; Heating</a>
          <a class="jump-pill" href="/industries/fire-risk-assessments">Fire Risk Assessments (FRA)</a>
          <a class="jump-pill" href="/industries/housing-associations">Housing Associations</a>
          <a class="jump-pill" href="/industries/block-management">BTR &amp; Block Management</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Active Flagship Workstreams · Live Demos Available</span>
        <h2>Built for Gas Safe registered contractors and UK fire risk assessors.</h2>
      </div>
      <div class="grid-2">
        <div class="card card-featured">
          <span class="badge badge-green"><span class="badge-dot"></span>Primary Workstream · Live Demo</span>
          <h3 class="mt-12">Gas Safety &amp; Non-Domestic Plant Rooms</h3>
          <p class="mt-12">Built for Gas Safe registered contractors. Stop chasing engineers on WhatsApp — manage domestic CP12s, boiler services, IGEM/G/11 GIUSP notices, 8-week boiler room audits, commercial CP17/CP42 records, and simple AM/PM dispatch.</p>
          <p class="text-muted mt-12">Field Core from £299/mo ex-VAT (90-day pilot, then 30-day rolling · 2 months free &amp; £0 setup on Annual Prepay).</p>
          <div class="cta-row mt-16">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Try the demo &rarr;</a>
            <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas Safety Page</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>

        <div class="card">
          <span class="badge badge-blue">Secondary Workstream · Live Demo</span>
          <h3 class="mt-12">Fire Risk Assessments (FRA) &amp; Fire Safety</h3>
          <p class="mt-12">Complete full written Type 1–4 FRAs structured around BS 9792:2025 (housing; superseded PAS 79-2:2020), PAS 79-1:2020 (non-housing), and BSA s.156, plus communal fire door inspections, before-and-after remedial close-out, and Residential PEEPs/BEEPs.</p>
          <p class="text-muted mt-12">Commercial tiers from £299/mo ex-VAT or Multi-Module Estate Suites.</p>
          <div class="cta-row mt-16">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Try the FRA demo &rarr;</a>
            <a href="/industries/fire-risk-assessments" class="btn btn-secondary btn-sm">FRA Page</a>
          </div>
          {FRA_DEMO_ACCESS_NOTE}
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Wider Estate Verticals · Multi-Module Suites</span>
        <h2>Additional compliance modules for Housing Associations and Block Managers.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-amber">Awaab&#39;s Law Phase 2</span>
          <h3 class="mt-12">Housing Associations &amp; Social Landlords</h3>
          <p class="mt-12">Unify Gas Safety, full written BS 9792:2025 housing FRAs, Awaab&#39;s Law Phase 2 SLA clocks, BSA s.88 Golden Thread exports, and optional ACOP L8 Water / EICR / Asbestos registers.</p>
          <p class="text-muted mt-12">Estate Suites from £10,950 setup + £1,450/month.</p>
          <div class="card-footer"><a href="/industries/housing-associations">Explore Housing Associations &rarr;</a></div>
        </div>

        <div class="card">
          <span class="badge badge-blue">BSR 28-Day BAC &amp; PEEPs</span>
          <h3 class="mt-12">BTR, PBSA &amp; Block Managing Agents</h3>
          <p class="mt-12">Unify s.156 written FRAs (BS 9792:2025 housing &amp; PAS 79-1:2020 non-housing), 28-day BSR BAC packs, Residential PEEPs, communal gas &amp; plant rooms, ACOP L8 Water Hygiene, and unlimited freeholder/RMC portals.</p>
          <p class="text-muted mt-12">Estate Suites from £10,950 setup + £1,450/month.</p>
          <div class="card-footer"><a href="/industries/block-management">Explore Block Management &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  {render_scoping_form("/industries")}
"""
    return render_page(
        title="Industries | Gas Safety, FRA & UK Estates | ScutariLabs Studio",
        description="UK statutory compliance built for Gas Safe registered contractors and Fire Risk Assessment firms, plus Housing Association and Block Management suites.",
        canonical_path="/industries",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_gas_heating():
    gas_pricing_html = render_pricing_section_body(
        show_full_features=True,
        cta_href="#scope",
        section_instance_id="gas-pricing",
    )
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Primary Workstream · Built for Gas Safe Registered Contractors</span>
          <h1>Stop chasing CP12s on WhatsApp. Run gas compliance cleanly from one portal.</h1>
          <p class="lead">
            Built for Gas Safe registered domestic and commercial heating contractors, landlords, and local authority gas teams. Manage CP12s, boiler servicing, IGEM/G/11 GIUSP notices, 8-week boiler room audits, and simple AM/PM dispatch — even in basement plant rooms with zero signal.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Statutory Workflow Matrix</span>
        <h2>Domestic and non-domestic UK gas workflows out of the box.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Workflow</th><th>Guidance Alignment</th><th>Field Capture &amp; Signed Output</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Domestic CP12 Landlord Records</td><td>GSIUR 1998 Reg. 36</td><td>Appliance checks, flue/combustion readings, signatures, Ed25519 PDF &amp; renewal alerts.</td></tr>
            <tr><td class="td-strong">GIUSP Unsafe Situations</td><td>IGEM/G/11 (ID &amp; AR)</td><td>Fault classification, isolation photo, customer counter-sign &amp; instant office alert.</td></tr>
            <tr><td class="td-strong">8-Week Non-Domestic Plant Audits</td><td>IGEM/UP/10 &amp; plant SOPs</td><td>Cascade boilers, gas interlocks, ventilation checks &amp; timestamped plant photos.</td></tr>
            <tr><td class="td-strong">Commercial CP17 &amp; CP42</td><td>Non-domestic heating &amp; catering</td><td>Multi-burner testing, interlock proving, canopy extraction &amp; signed PDF export.</td></tr>
            <tr><td class="td-strong">No-Access Audit Packs</td><td>Reasonable-steps evidence</td><td>Timestamped door photo, calling-card record &amp; chronological contact log.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-4 mt-32">
        <div class="card"><h3>Works in Basements</h3><p>Capture combustion readings, photos, and signatures in zero-signal boiler rooms with automatic sync.</p></div>
        <div class="card"><h3>No Forced Tier Jumps</h3><p>Add extra engineer (+£35/£29/£25) or office (+£25/£25/£20) seats anytime at flat monthly rates.</p></div>
        <div class="card"><h3>Branded Client Portals</h3><p>Share signed links on Field Core, or give landlords and councils unlimited white-label portal access on Commercial Ops+.</p></div>
        <div class="card"><h3>Tamper-Evident Records</h3><p>Every CP12 and GIUSP notice is permanently time-stamped and tamper-evident the moment it&#39;s submitted.</p></div>
      </div>

      <div class="card mt-32" id="partner-trades">
        <div class="pricing-card-head">
          <span class="eyebrow" style="margin-bottom: 0;">Multi-Trade Job &amp; Partner Coordination</span>
          <span class="badge badge-blue">Zero Extra Seat Fees</span>
        </div>
        <h3 class="mt-12">Coordinate external compliance and supporting trades on the same job timeline.</h3>
        <p class="mt-12">
          Send a scoped 7-day magic upload link in 1 tap via WhatsApp or email &mdash; external subcontractors upload from any mobile browser with zero app installs, zero logins, and zero extra seat fees.
        </p>
        <div class="grid-2 mt-24">
          <div class="card card-subtle">
            <h4>Compliance &amp; General Supporting Trades</h4>
            <p class="mt-12">Coordinate both regulated compliance partners (<strong>Electricians / EICRs, FRA Assessors, EPC, PAT, Legionella</strong>) and general supporting trades (<strong>Carpenters boxing in pipework, Builders making good walls/flues, Multi-Traders, Plasterers, Roofers</strong>) on one unified job timeline.</p>
          </div>
          <div class="card card-subtle">
            <h4>PDF Certificates, Invoices &amp; Camera Photos</h4>
            <p class="mt-12">Partners upload PDF certificates or subcontractor invoices <strong>and/or</strong> confirmation and completion photos directly from their phone camera &mdash; turning the Compliance Engine into a coordinated multi-trade job manager.</p>
          </div>
          <div class="card card-subtle">
            <h4>Contractor Approval Gate &amp; Clean Attribution</h4>
            <p class="mt-12">Nothing auto-publishes to landlords. Review and approve uploads first &mdash; keeping internal subcontractor invoices private while optionally sharing completion photos and publishing Ed25519-sealed compliance certs with clean partner attribution under your white-label brand.</p>
          </div>
          <div class="card card-subtle">
            <h4>Built for Every Fleet Stage</h4>
            <p class="mt-12"><strong>Field Core</strong> includes up to <strong>6 active partner trades</strong>; <strong>Commercial Ops</strong> unlocks <strong>Unlimited partners + Subcontractor Compliance Wallet</strong> (tracking NICEIC/NAPIT/IFSM accreditations and Public Liability Insurance expiry with automatic upload-link blocking if insurance lapses); <strong>Enterprise Fleet</strong> adds <strong>Custom Approval Rules</strong> across branches and CAFM/API workflows.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="gas-pricing">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Commercial Pricing · GBP ex-VAT</span>
        <h2>Three clear tiers built for domestic, commercial &amp; multi-branch gas fleets.</h2>
        <p>Start with a 90-day pilot moving to 30-day rolling terms, or choose Annual Prepay for 2 months free and £0 setup.</p>
      </div>
{gas_pricing_html}
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Gas Safety FAQs</span><h2>Four common operational questions.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>What does white-glove onboarding &amp; CSV migration include?</summary><div class="faq-body">We import your existing landlord and property asset registers, migrate CP12 renewal dates, configure your branding, and onboard your dispatchers and engineers within our 4-week (up to 28 working days) guided rollout. The one-off setup fee (£500 / £1,000 / £2,000) is 100% waived on Annual Prepay.</div></details>
        <details class="faq-item"><summary>Does capture work in basement boiler houses without mobile signal?</summary><div class="faq-body">Yes. Drafts, readings, and photos cache locally on the engineer&#39;s device and synchronise deterministically once connectivity returns.</div></details>
        <details class="faq-item"><summary>Can landlords and letting agents download certificates directly?</summary><div class="faq-body">Yes. Field Core includes per-job cryptographically signed verification links for landlords and clients, while Commercial Ops and Enterprise Fleet include a branded white-label landlord &amp; managing-agent portfolio portal with unlimited read-only access.</div></details>
        <details class="faq-item"><summary>Does ScutariLabs claim Gas Safe Register endorsement?</summary><div class="faq-body">No. ScutariLabs is built for Gas Safe registered contractors and structures workflows around GSIUR 1998 and IGEM/G/11 guidance; legal certification responsibility remains solely with the Gas Safe registered business and engineer.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/gas-heating")}

  <section class="solo-section" id="solo" aria-labelledby="solo-heading">
    <div class="container">
      <hr class="solo-divider">
      <div class="solo-surface">
        <div class="solo-section-head">
          <span class="eyebrow solo-eyebrow">Single-Engineer Edition</span>
          <h2 id="solo-heading">Running a 1-van operation?</h2>
          <p>
            Not managing a multi-van fleet yet? Launch on the same sovereign Compliance Engine infrastructure for a one-off flat fee&mdash;no per-seat SaaS bloat. When you hire your second van, upgrade straight to Field Core with zero data migration and 100% of your £500 onboarding fee waived.
          </p>
        </div>

        <div class="grid-2 solo-grid">
          <article class="card solo-card">
            <div class="solo-card-head">
              <h3>Compliance Engine Solo</h3>
              <span class="badge">1 Engineer</span>
            </div>
            <p class="solo-target">For 1-van Gas Safe engineers who already have a website.</p>

            <div class="solo-price-block">
              <div class="price-row">
                <span class="price-amount">£695</span>
                <span class="price-unit">one-off, ex-VAT</span>
              </div>
              <p class="solo-subline">Optional £19/mo Managed Care (or £0/mo self-hosted on your own Cloudflare/Supabase free tier)</p>
            </div>

            <ul class="check-list">
              <li>Branded client portal on your subdomain (<code>portal.yourbusiness.co.uk</code>) with your logo, colours &amp; Gas Safe ID</li>
              <li>Self-serve <strong>AM/PM slot booking</strong> &amp; 1-tap engineer approval from the van</li>
              <li>Full domestic visit workflow: <strong>CP12s, Annual Boiler Services, Bundles &amp; Breakdown Jobs</strong> (including <em>En Route</em> and <em>Awaiting Parts</em> updates)</li>
              <li>2-tap PDF certificate &amp; invoice upload (keep using Gas App UK / GasPro for cert generation) + your Stripe/SumUp Pay Now link</li>
              <li><strong>Homeowner &amp; Single-Landlord Vault</strong> (up to 25 active landlords) with automated <strong>11-month renewal reminders</strong></li>
              <li><strong>Up to 2 Active Partner Trades</strong> &mdash; invite your trusted electrician, FRA assessor, carpenter, or builder via zero-login WhatsApp links to upload PDF certs or job-completion photos (with your approval before anything reaches the landlord)</li>
              <li>Strictly 1 engineer seat (<code>max_engineers = 1</code>, <code>office_seats = 0</code>)</li>
            </ul>

            <div class="card-footer">
              <a href="{SOLO_ORDER_MAILTO}" class="btn btn-secondary btn-block">Get Compliance Engine Solo &mdash; £695</a>
            </div>
          </article>

          <article class="card solo-card solo-card-turnkey">
            <div class="solo-card-head">
              <h3>Compliance Engine Solo Turnkey</h3>
              <span class="badge badge-blue">Most Complete</span>
            </div>
            <p class="solo-target">For 1-van engineers who want a complete, client-owned website, domain, email &amp; portal.</p>

            <div class="solo-price-block">
              <div class="price-row">
                <span class="price-amount">£1,295</span>
                <span class="price-unit">one-off, ex-VAT</span>
              </div>
              <p class="solo-subline">Optional £29/mo Managed Care (covers DNS/SSL monitoring &amp; 1 minor site update/mo)</p>
            </div>

            <ul class="check-list">
              <li class="check-list-lead">Everything in Compliance Engine Solo, plus:</li>
              <li><strong>4-page static trade website</strong> (Home, Services &amp; CP12s, Areas Covered, Book/Portal + Privacy/Terms) deployed on your own free Cloudflare Pages account</li>
              <li><strong><code>.co.uk</code> domain registration &amp; Cloudflare DNS setup</strong> (100% owned in your name)</li>
              <li><strong>Professional business email</strong> (<code>info@</code> or <code>bookings@</code>) configured on Zoho Mail Free (EU) or client-billed Google Workspace</li>
              <li>Full <strong>SPF, DKIM &amp; DMARC</strong> email authentication + isolated <code>alerts.</code> renewal subdomain for inbox deliverability</li>
              <li>1-page handover guide for Zoho Mail app &amp; daily Compliance Engine workflow</li>
            </ul>

            <div class="card-footer">
              <a href="{SOLO_TURNKEY_ORDER_MAILTO}" class="btn btn-primary btn-block">Get Solo Turnkey &mdash; £1,295</a>
            </div>
          </article>
        </div>

        <div class="solo-fallback-row">
          <span>Have a question before ordering? <a href="{SOLO_ENQUIRY_MAILTO}">Email us about Solo Setup</a></span>
          <span>All Solo prices are in GBP (£) and exclude UK VAT (20%).</span>
        </div>

        <div class="solo-upgrade-banner" role="note">
          <strong>Built to scale into a fleet:</strong> Both Solo packages run on the exact same isolated UK tenant architecture as Field Core. When you expand to 2+ vans, we flip your tenant flags with zero data loss and <strong>waive 100% of the £500 Field Core setup fee</strong> (or credit £500 toward Commercial Ops).
        </div>

        <div class="faq-list solo-accordions">
          <details class="faq-item">
            <summary>What&#39;s Included vs. Scope Boundaries (Solo Turnkey)</summary>
            <div class="faq-body">
              <p><strong>Fixed-scope rules:</strong> Solo Turnkey covers 4 fixed pages built on ScutariLabs&#39; fast trade template (plus Privacy &amp; Terms), 1 consolidated revision round within 5 working days, 1 primary mailbox plus up to 2 aliases, and client-owned <code>.co.uk</code> domain renewal (~£8&ndash;£12/yr billed direct to Cloudflare).</p>
              <ul class="solo-details-list">
                <li><strong>Optional out-of-scope add-ons:</strong> Extra pages (£95/page), custom logo design (£195), legacy email migration (£175), bespoke changes (£85/hr).</li>
                <li><strong>Intentionally excluded:</strong> Boiler manuals, Bluetooth FGA hardware sync, and Xero/Sage accounting sync &mdash; keep using your preferred cert app alongside Compliance Engine.</li>
              </ul>
            </div>
          </details>

          <details class="faq-item">
            <summary>How Active Partner Trade Slots Work (Solo &amp; Upgrades)</summary>
            <div class="faq-body">
              Compliance Engine Solo and Solo Turnkey include <strong>up to 2 active partner trade slots</strong> for your trusted electrician, FRA assessor, carpenter, or builder. Archiving a partner frees up one of the 2 active slots while keeping all historical certificates and completion photos intact. Upgrading to <strong>Field Core</strong> expands the limit to <strong>6 active partners</strong>, or <strong>Unlimited</strong> on <strong>Commercial Ops</strong> (with the Subcontractor Compliance Wallet) and <strong>Enterprise Fleet</strong> (with Custom Approval Rules).
            </div>
          </details>

          <details class="faq-item">
            <summary>How Ownership &amp; Zero-Subscription Hosting Works</summary>
            <div class="faq-body">
              You own your <code>.co.uk</code> domain, Cloudflare account, and business mailbox directly in your own name. There is no agency lock-in and no mandatory monthly software tax &mdash; self-host on your own Cloudflare/Supabase free tier at £0/mo, or opt into Managed Care (£19/mo for Solo, £29/mo for Solo Turnkey) whenever you prefer hands-off upkeep.
            </div>
          </details>

          <details class="faq-item">
            <summary>Preview the Solo Engineer Experience</summary>
            <div class="faq-body">
              Explore the single-engineer booking flow, domestic CP12/service job states, and homeowner/landlord vault in the dedicated Solo sandbox preset:
              <div class="solo-demo-row">
                <a href="{SOLO_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">Launch Live Solo Engineer Demo &rarr;</a>
                <p class="demo-note">Interactive Solo sandbox &mdash; sample data only.</p>
              </div>
            </div>
          </details>
        </div>
      </div>
    </div>
  </section>
"""
    return render_page(
        title="Gas Safety & Commercial Plant Portal | ScutariLabs Studio",
        description="Built for Gas Safe registered contractors: offline CP12, IGEM/G/11 GIUSP, 8-week plant audits, and AM/PM dispatch with tamper-evident records.",
        canonical_path="/industries/gas-heating",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_fra():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Secondary Workstream · Fire Risk Assessments (FRA)</span>
          <h1>Clear written FRAs, fire door checks &amp; photo-verified remedial close-out.</h1>
          <p class="lead">
            Built for UK Fire Risk Assessment practices, landlords, local authorities, and block managers. Capture full written Type 1–4 FRAs structured around <strong>BS 9792:2025</strong> for housing premises (which superseded PAS 79-2:2020), <strong>PAS 79-1:2020</strong> for non-housing premises, and Building Safety Act s.156 — offline and without hours of report reformatting.
          </p>
          <div class="cta-row">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
          </div>
          {FRA_DEMO_ACCESS_NOTE}
        </div>
        {FRA_PORTAL_MOCKUP}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Fire Safety Workflow Matrix</span>
        <h2>End-to-end written FRA and remedial governance.</h2>
        <p>Templates are structured around published UK fire-safety codes of practice; ScutariLabs does not claim formal BSI compliance or accreditation.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Workflow</th><th>Published Guidance Reference</th><th>Engine Capability</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Housing Written Type 1–4 FRAs</td><td>BSA s.156 &amp; BS 9792:2025</td><td>Structured offline capture for residential blocks, HMOs &amp; common parts (BS 9792:2025 superseded PAS 79-2:2020).</td></tr>
            <tr><td class="td-strong">Non-Housing Written FRAs</td><td>RRO 2005 / BSA s.156 &amp; PAS 79-1:2020</td><td>Structured offline capture for commercial, industrial &amp; non-housing premises with signed written reports.</td></tr>
            <tr><td class="td-strong">Fire Door &amp; Compartmentation Audits</td><td>Fire Safety (England) Regs 2022</td><td>Asset-tagged communal &amp; flat-entrance door checks with gap, seal &amp; closer evidence.</td></tr>
            <tr><td class="td-strong">Photographic Remedial Close-Out</td><td>BSR &amp; insurer audit trails</td><td>Priority SLAs (High/Medium/Low) with zero-login partner guest upload links for before/after photos and contractor approval before closure.</td></tr>
            <tr><td class="td-strong">Residential PEEPs &amp; BEEPs</td><td>Residential PEEPs Regs 2025</td><td>PCFRA tracking, Art. 9 resident consent logs, and Fire &amp; Rescue Authority share records.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-4 mt-32">
        <div class="card"><h3>Offline in Stairwells</h3><p>Complete full written Type 1–4 surveys and attach hazard photos in concrete cores with zero signal.</p></div>
        <div class="card"><h3>Tamper-Evident Proof</h3><p>Assessor reports and remedial close-outs are permanently time-stamped and tamper-evident.</p></div>
        <div class="card"><h3>Partner &amp; Client Portals</h3><p>Coordinate external EICR, FRA, and supporting remedial trades via zero-login guest upload links with zero extra seat fees, while giving clients live action visibility.</p></div>
        <div class="card"><h3>4-Week Handover</h3><p>Configured around your practice&#39;s housing and non-housing templates within 4 weeks (up to 28 working days).</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Commercial Paths (GBP)</span>
        <h2>Deploy for an FRA consultancy or unify across a full estate.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">FRA Consultancies · Commercial Tiers</span>
          <h3 class="mt-12">£299 / £549 / £1,199 per month · ex-VAT</h3>
          <p class="mt-12">Field Core (up to 6 staff + 2 office), Commercial Ops (up to 15 + 4 office, white-label client portal), and Enterprise Fleet (up to 35 + 8 office). Save up to £4,398 in Year 1 with 2 months free &amp; £0 setup on Annual Prepay.</p>
          <div class="card-footer"><a href="/pricing#commercial-tiers">View Commercial Tiers &rarr;</a></div>
        </div>
        <div class="card card-featured">
          <span class="badge badge-green">Multi-Module Estate Suites</span>
          <h3 class="mt-12">From £10,950 Setup + £1,450/month</h3>
          <p class="mt-12">Unify written s.156 FRAs with Gas Safety, Awaab&#39;s Law Phase 2, 28-day BSR BAC packs, and unlimited free external assessor uploads.</p>
          <div class="card-footer"><a href="/pricing#estate-suites">View Estate Suites &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">FRA FAQs</span><h2>Four common fire safety questions.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>Can templates support BS 9792:2025 (housing) and PAS 79-1:2020 (non-housing) report structures?</summary><div class="faq-body">Yes. During Weeks 1–3 of your 4-week rollout (up to 28 working days), we align sections, risk matrices, and branded PDF output to your practice&#39;s BS 9792:2025 housing templates and PAS 79-1:2020 non-housing templates. ScutariLabs provides workflow software only and does not claim formal BSI certification or accreditation.</div></details>
        <details class="faq-item"><summary>How do external assessors and remedial trades upload reports or photos?</summary><div class="faq-body">Send a scoped 7-day WhatsApp or email magic link with zero extra seat fees and no app install &mdash; partners upload PDF reports and completion photos from a mobile browser, and nothing publishes to clients until you approve it. Field Core includes up to 6 active partner trades; Commercial Ops (with Subcontractor Compliance Wallet), Enterprise Fleet (with Custom Approval Rules), and Estate Suites support unlimited partners.</div></details>
        <details class="faq-item"><summary>Can remedial contractors upload before-and-after closure photos?</summary><div class="faq-body">Yes. Actions require photographic close-out and reviewer sign-off before status shifts to closed, sealing the evidence chain with Ed25519.</div></details>
        <details class="faq-item"><summary>How is Residential PEEPs personal data protected?</summary><div class="faq-body">PEEPs profiles enforce UK GDPR Article 9 consent timestamps and strict RBAC so general contractors never see resident mobility or health records.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/fire-risk-assessments")}
"""
    return render_page(
        title="Fire Risk Assessments (FRA) & BS 9792:2025 Portal | ScutariLabs",
        description="Structured BSA s.156 written Type 1–4 Fire Risk Assessments (BS 9792:2025 housing & PAS 79-1:2020 non-housing), fire door audits, and remedial close-out.",
        canonical_path="/industries/fire-risk-assessments",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_housing():
    mockup = """
      <div class="browser-frame" role="region" aria-label="Sample Housing Compliance and Awaab's Law preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">compliance.yourhousing.org.uk/awaabs-law/case-4418</div>
          <span class="badge badge-amber">Sample data</span>
          <span class="badge badge-amber"><span class="badge-dot"></span>24h Clock Active</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val mock-kpi-alert">14h 22m</div><div class="mock-kpi-lbl">24h Emergency Left (Sample)</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">Day 3 / 10</div><div class="mock-kpi-lbl">Investigation Clock (Sample)</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val mock-kpi-ok">99.8%</div><div class="mock-kpi-lbl">Gas &amp; FRA RAG (Sample)</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Case #4418 · Excess Cold &amp; Heating Failure · 28 Birchwood</div><div class="mock-sub">Vulnerability flag scoped to Housing Compliance role only</div></div>
            <span class="badge badge-amber">Emergency</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">3-Working-Day Written Tenant Summary</div><div class="mock-sub">Timestamped delivery proof sealed with Ed25519</div></div>
            <span class="badge badge-blue">Due 23 Dec</span>
          </div>
          <div class="seal-bar"><span><strong>Sample data · BSA s.88 Golden Thread ZIP</strong> · Gas + FRA + Awaab&#39;s Trail</span><span class="mono">Ed25519 Sealed</span></div>
        </div>
      </div>"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Estate Vertical · Housing Associations</span>
          <h1>Gas Safety, written housing FRAs &amp; Awaab&#39;s Law Phase 2 clocks in one isolated suite.</h1>
          <p class="lead">
            Enforce Awaab&#39;s Law Phase 2 statutory timelines (in force <strong>30 November 2026</strong> — excess cold/heating, fire, and priority hazards) alongside Gas Safety, s.156 written housing FRAs (BS 9792:2025), BSA s.88 Golden Thread exports, and optional ACOP L8 / EICR / Asbestos registers.
          </p>
          <div class="cta-row">
            <a href="/demo" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
          </div>
          {DEMO_SANDBOX_NOTE}
        </div>
        {mockup}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Awaab&#39;s Law Phase 2 · In Force 30 November 2026</span>
        <h2>Bank-holiday-aware statutory clocks with signed evidence trails.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Milestone</th><th>Statutory Clock</th><th>Automated Output</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Emergency Hazards</td><td>24 hours (calendar)</td><td>Priority dispatch escalation &amp; timestamped make-safe record.</td></tr>
            <tr><td class="td-strong">Hazard Investigation</td><td>10 working days</td><td>Bank-holiday-aware countdown &amp; signed surveyor inspection report.</td></tr>
            <tr><td class="td-strong">Written Tenant Summary</td><td>3 working days</td><td>Plain-English summary template with Ed25519 delivery proof.</td></tr>
            <tr><td class="td-strong">Relevant Safety Works</td><td>5 working days</td><td>Linked DLO or zero-licence contractor completion pack.</td></tr>
            <tr><td class="td-strong">Preventative / Decant</td><td>12 weeks ceiling</td><td>Chronological Ombudsman &amp; RSH bundle + no-access reasonable-endeavours log.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-3 mt-32">
        <div class="card"><h3>Gas Safety &amp; Plant</h3><p>Domestic CP12s, GIUSP ID/AR notices, and 8-week communal boiler room audits.</p></div>
        <div class="card"><h3>s.156 Written FRAs</h3><p>BS 9792:2025 housing assessments, fire door inspections, and photographic remedial close-out.</p></div>
        <div class="card"><h3>L8, EICR &amp; Asbestos</h3><p>Optional ACOP L8 water hygiene, EICR, and CAR 2012 asbestos register tracking.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Housing Pricing (GBP)</span>
        <h2>Start with a Gas/FRA DLO tier or deploy a unified Estate Suite.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Tier</th><th>Scope</th><th>Setup</th><th>Monthly (ex-VAT)</th><th>Annual / 3-Year</th></tr></thead>
          <tbody>
            <tr><td class="td-strong">Field Core / Commercial Ops / Enterprise Fleet</td><td>Up to 6 / 15 / 35 engineers + 2 / 4 / 8 office seats</td><td class="td-strong">£500–£2,000 (£0 on Annual)</td><td>£299–£1,199/month</td><td>£2,990–£11,990/yr (Annual Prepay)</td></tr>
            <tr><td class="td-strong">Estate Standard</td><td>Up to 1,000 units · 2–3 unified modules</td><td class="td-strong">£10,950 (40/40/20)</td><td>£1,450/month</td><td class="td-strong">£63,150 (3-Yr)</td></tr>
            <tr class="tr-highlight"><td class="td-strong">Estate Portfolio</td><td>1,001–5,000 units · Full stack + HMS sync on request</td><td class="td-strong">£14,500 (40/40/20)</td><td>£1,895/month</td><td class="td-strong">£82,720 (3-Yr)</td></tr>
            <tr><td class="td-strong">Enterprise Custom</td><td>5,000+ units · Entra ID SSO &amp; UK AWS/Azure option</td><td>Scoped</td><td>Scoped</td><td>Scoped</td></tr>
          </tbody>
        </table>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Housing FAQs</span><h2>Four questions from housing compliance leads.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>Do external contractors pay licence fees to upload certificates?</summary><div class="faq-body">No. Estate Standard and Estate Portfolio include unlimited free subcontractor upload portals via scoped magic links.</div></details>
        <details class="faq-item"><summary>How are tenant vulnerability flags protected under UK GDPR?</summary><div class="faq-body">Vulnerability flags stay restricted to authorised housing officers while field contractors view only technical job instructions.</div></details>
        <details class="faq-item"><summary>Can we integrate with our Housing Management System (HMS)?</summary><div class="faq-body">Yes. Estate Portfolio supports two-way HMS/CAFM/ERP webhook and API sync configured during onboarding or on request.</div></details>
        <details class="faq-item"><summary>How long does deployment take?</summary><div class="faq-body">Standard rollouts complete within 4 weeks (up to 28 working days), including CSV asset intake, offline QA, and staff onboarding.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/housing-associations")}
"""
    return render_page(
        title="Housing Associations & Awaab's Law Phase 2 | ScutariLabs Studio",
        description="Unified Gas Safety, BS 9792:2025 housing FRAs, Awaab's Law Phase 2 SLA clocks, and BSA s.88 Golden Thread exports for UK Housing Associations.",
        canonical_path="/industries/housing-associations",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_block_management():
    mockup = """
      <div class="browser-frame" role="region" aria-label="Sample BTR and Block Management Golden Thread preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">blocks.youragent.co.uk/bsr/golden-thread</div>
          <span class="badge badge-amber">Sample data</span>
          <span class="badge badge-green"><span class="badge-dot"></span>28-Day BAC Ready</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val mock-kpi-ok">Ready</div><div class="mock-kpi-lbl">28-Day BAC Pack (Sample)</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">38 Active</div><div class="mock-kpi-lbl">PEEPs Logged (Sample)</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">100%</div><div class="mock-kpi-lbl">s.156 FRAs In-Date (Sample)</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Meridian Tower (HRB) · BSR Safety Case &amp; BAC Pack</div><div class="mock-sub">BS 9792:2025 FRA, fire doors &amp; Mandatory Occurrence register synced</div></div>
            <span class="badge badge-green">ZIP Ready</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">Communal Boiler Plant &amp; ACOP L8 Water Hygiene</div><div class="mock-sub">8-week plant audit &amp; sentinel temperatures signed offline</div></div>
            <span class="badge badge-blue">Verified</span>
          </div>
          <div class="seal-bar"><span><strong>Sample data · Freeholder / RMC Portals:</strong> Unlimited Free Access</span><span class="mono">Ed25519 Verified</span></div>
        </div>
      </div>"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Estate Vertical · BTR, PBSA &amp; Block Management</span>
          <h1>s.156 FRAs, 28-day BSR BAC packs &amp; Residential PEEPs in one clean archive.</h1>
          <p class="lead">
            Unify written Fire Risk Assessments (BS 9792:2025 for housing &amp; PAS 79-1:2020 for non-housing areas), 28-day Building Assessment Certificate packs, Residential PEEPs (in force <strong>6 April 2026</strong>), communal gas &amp; plant rooms, and ACOP L8 water hygiene — with unlimited freeholder and RMC portals.
          </p>
          <div class="cta-row">
            <a href="/demo" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
          </div>
          {DEMO_SANDBOX_NOTE}
        </div>
        {mockup}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Block Compliance Matrix</span>
        <h2>Five residential block duties unified on an isolated UK database.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Statutory Stream</th><th>UK Guidance</th><th>Platform Output</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">s.156 Full Written FRAs</td><td>Fire Safety Order 2005 / BS 9792:2025 &amp; PAS 79-1:2020</td><td>Written Type 1–4 FRAs, fire door checks &amp; photographic remedial close-out.</td></tr>
            <tr><td class="td-strong">28-Day BSR BAC Packs</td><td>Building Safety Act 2022</td><td>Continuous safety-case readiness &amp; one-click Ed25519 submission ZIP.</td></tr>
            <tr><td class="td-strong">Residential PEEPs &amp; BEEPs</td><td>Residential PEEPs Regs 2025</td><td>PCFRA tracking, Art. 9 resident consent logs &amp; FRA sharing records.</td></tr>
            <tr><td class="td-strong">Communal Gas &amp; Plant</td><td>IGEM/UP/10 &amp; CP17</td><td>8-week plant audits, boiler certificates &amp; offline basement capture.</td></tr>
            <tr><td class="td-strong">ACOP L8 Water Hygiene</td><td>HSE ACOP L8 / HSG274</td><td>Tank inspections, sentinel temperatures &amp; zero-licence contractor uploads.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-4 mt-32">
        <div class="card"><h3>Freeholder &amp; RMC Portals</h3><p>Partition live read-only dashboards strictly by fund, SPV, or RMC at £0 licence fee.</p></div>
        <div class="card"><h3>Free Contractor Uploads</h3><p>Fire assessors and M&amp;E teams upload signed PDFs directly via magic links.</p></div>
        <div class="card"><h3>Offline Risers &amp; Plant</h3><p>Site managers log weekly fire alarm, dry riser, and plant checks offline.</p></div>
        <div class="card"><h3>Clean Asset Handovers</h3><p>Export any building&#39;s complete Ed25519 Golden Thread ZIP in one click.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Portfolio Pricing (GBP)</span>
        <h2>Flat estate bands with unlimited freeholder and contractor access.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Tier</th><th>Portfolio Scale</th><th>Setup (40/40/20)</th><th>Monthly</th><th>3-Year Total</th></tr></thead>
          <tbody>
            <tr><td class="td-strong">Estate Standard</td><td>Up to 1,000 units or 10 blocks</td><td class="td-strong">£10,950</td><td>£1,450/month</td><td class="td-strong">£63,150</td></tr>
            <tr class="tr-highlight"><td class="td-strong">Estate Portfolio</td><td>1,001–5,000 units or 11–25 blocks</td><td class="td-strong">£14,500</td><td>£1,895/month</td><td class="td-strong">£82,720</td></tr>
            <tr><td class="td-strong">Enterprise Custom</td><td>5,000+ units or 25+ blocks</td><td>Scoped</td><td>Scoped</td><td>Scoped</td></tr>
          </tbody>
        </table>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Block Management FAQs</span><h2>Four questions from managing agent directors.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>How are Residential PEEPs protected under UK GDPR?</summary><div class="faq-body">PCFRAs and PEEPs enforce explicit Article 9 consent logging, least-privilege RBAC, and audited Fire &amp; Rescue Authority share logs.</div></details>
        <details class="faq-item"><summary>Can different institutional freeholders view only their own blocks?</summary><div class="faq-body">Yes. Read-only stakeholder portals partition strictly by client fund, SPV, or RMC with zero cross-portfolio visibility.</div></details>
        <details class="faq-item"><summary>What happens when we hand over a managed building?</summary><div class="faq-body">Export that building&#39;s complete Golden Thread ZIP — including every signed PDF and Ed25519 manifest — in one click.</div></details>
        <details class="faq-item"><summary>How long does onboarding take?</summary><div class="faq-body">Full rollout completes within 4 weeks (up to 28 working days), including CSV block/asset import and team training.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/block-management")}
"""
    return render_page(
        title="BTR, PBSA & Block Management | ScutariLabs Studio",
        description="Unified BS 9792:2025 housing FRAs, 28-day BSR BAC packs, Residential PEEPs, communal plant rooms, and ACOP L8 water hygiene for UK block managers.",
        canonical_path="/industries/block-management",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )
