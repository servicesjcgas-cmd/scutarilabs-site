from site_src.layout import (
    DEMO_SANDBOX_NOTE,
    DEMO_URL,
    VAT_NOTE_HTML,
    render_page,
    render_scoping_form,
)
from site_src.pages_core import GAS_PORTAL_MOCKUP

FRA_PORTAL_MOCKUP = """
      <div class="browser-frame" aria-label="Fire Risk Assessment Portal preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">portal.yourpractice.co.uk/fra/type-1-4</div>
          <span class="badge badge-green"><span class="badge-dot"></span>s.156 Signed</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val">Type 1–4</div><div class="mock-kpi-lbl">PAS 79-1/2 Structured</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-alert);">4 High</div><div class="mock-kpi-lbl">Remedials Open</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-verified);">100%</div><div class="mock-kpi-lbl">Fire Doors Audited</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Full Written FRA (BSA s.156) · Meridian House</div><div class="mock-sub">Compartmentation &amp; riser photos locked offline · Assessor signed</div></div>
            <span class="badge badge-green">Signed PDF</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">FD30S Communal Fire Door Remedial · Floor 4 Lobby</div><div class="mock-sub">Intumescent strip replaced · Before/after photo close-out</div></div>
            <span class="badge badge-blue">Closed</span>
          </div>
          <div class="seal-bar"><span><strong>Residential PEEPs &amp; BEEPs Linked</strong> · Art. 9 Consent Logged</span><span class="mono">Ed25519 Sealed</span></div>
        </div>
      </div>"""


def build_industries_hub():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Industries &amp; Statutory Focus</span>
        <h1>Two flagship disciplines. Two core estate verticals.</h1>
        <p class="lead">
          ScutariLabs focuses squarely on UK <strong>Gas Safety</strong> and <strong>Fire Risk Assessments (FRA)</strong> — deployed directly for regulated contractors and unified for Housing Associations and Block Managing Agents.
        </p>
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
        <span class="eyebrow">Flagship Workstreams · Banded Compliance SaaS</span>
        <h2>Built for regulated UK field teams and consultancies.</h2>
      </div>
      <div class="grid-2">
        <div class="card card-featured">
          <span class="badge badge-green"><span class="badge-dot"></span>Live Reference Build</span>
          <h3 class="mt-12">Gas Safety &amp; Non-Domestic Plant Rooms</h3>
          <p class="mt-12">Domestic CP12s, IGEM/G/11 (GIUSP) ID/AR warning notices, 8-week non-domestic boiler room audits, commercial CP17/CP42 certificates, and AM/PM dispatch.</p>
          <p class="text-muted mt-12">Banded SaaS from £459/month (£0 setup · 5 free office seats).</p>
          <div class="cta-row mt-16">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Launch Live Gas Demo &rarr;</a>
            <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas Safety Page</a>
          </div>
          {DEMO_SANDBOX_NOTE}
        </div>

        <div class="card">
          <span class="badge badge-blue">BSA s.156 · PAS 79-1/2</span>
          <h3 class="mt-12">Fire Risk Assessments (FRA) &amp; Fire Safety</h3>
          <p class="mt-12">Full written Type 1–4 FRAs, communal fire door &amp; compartmentation inspections, photographic remedial close-out chains, and Residential PEEPs/BEEPs tracking.</p>
          <p class="text-muted mt-12">Banded SaaS from £459/month (£0 setup) or Estate Suites.</p>
          <div class="cta-row mt-16">
            <a href="/industries/fire-risk-assessments" class="btn btn-secondary btn-sm">Explore FRA Blueprint &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Core Estate Verticals · Multi-Module Suites</span>
        <h2>Unified Gas, FRA, Awaab&#39;s Law, and Golden Thread compliance.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-amber">Awaab&#39;s Law Phase 2 Active</span>
          <h3 class="mt-12">Housing Associations &amp; Social Landlords</h3>
          <p class="mt-12">Unify Gas Safety, full written FRAs, Awaab&#39;s Law Phase 2 SLA clocks, BSA s.88 Golden Thread exports, and optional ACOP L8 Water / EICR / Asbestos registers.</p>
          <p class="text-muted mt-12">Estate Suites from £10,950 setup + £1,450/month.</p>
          <div class="card-footer"><a href="/industries/housing-associations">Explore Housing Associations &rarr;</a></div>
        </div>

        <div class="card">
          <span class="badge badge-blue">BSR 28-Day BAC &amp; PEEPs</span>
          <h3 class="mt-12">BTR, PBSA &amp; Block Managing Agents</h3>
          <p class="mt-12">Unify s.156 written FRAs, 28-day BSR BAC packs, Residential PEEPs, communal gas &amp; plant rooms, ACOP L8 Water Hygiene, and unlimited freeholder/RMC portals.</p>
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
        description="UK statutory compliance focused on Gas Safety, Fire Risk Assessments (FRA), Housing Associations, and BTR/PBSA Block Management.",
        canonical_path="/industries",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_gas_heating():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Flagship Workstream · Gas Safety &amp; Plant Rooms</span>
          <h1>Offline CP12, GIUSP &amp; plant room records sealed with Ed25519 proof.</h1>
          <p class="lead">
            Built for UK domestic and commercial gas teams. Run CP12s, IGEM/G/11 unsafe-situation notices, 8-week boiler room audits, and AM/PM dispatch on an isolated single-tenant portal.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Gas Demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Scope 4-Week Rollout</a>
          </div>
          {DEMO_SANDBOX_NOTE}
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
        <div class="card"><h3>Offline Basements</h3><p>Capture combustion readings and photos in zero-signal plant rooms with automatic sync.</p></div>
        <div class="card"><h3>5 Free Office Seats</h3><p>Include dispatchers and compliance leads cleanly (£30/month per extra internal seat).</p></div>
        <div class="card"><h3>Free Client Portals</h3><p>Unlimited read-only portals for letting agents, housing providers, and commercial clients.</p></div>
        <div class="card"><h3>Ed25519 Sealing</h3><p>Every CP12 and GIUSP notice locks with SHA-256 and Ed25519 tamper evidence.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Banded Compliance SaaS · £0 Setup</span>
        <h2>Predictable monthly bands with 4-week guided rollout.</h2>
      </div>
      <div class="grid-3">
        <div class="card">
          <span class="badge">Up to 10 Engineers</span>
          <h3 class="mt-12">Core Team</h3>
          <div class="mt-12"><span class="price-amount">£459</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£0 setup · Yr 1: £5,508 · 3-Yr: £16,524</div>
          <p class="mt-12">CP12, GIUSP, and plant room workflows with Ed25519 PDFs and 5 free office seats.</p>
        </div>
        <div class="card card-featured">
          <span class="badge badge-blue">Most Popular · 11–15 Engineers</span>
          <h3 class="mt-12">Growth Team</h3>
          <div class="mt-12"><span class="price-amount">£619</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£0 setup · Yr 1: £7,428 · 3-Yr: £22,284</div>
          <p class="mt-12">Core Team + AM/PM Dispatch Board, no-access packs, and automated renewal alerts.</p>
        </div>
        <div class="card">
          <span class="badge">16–20 Engineers</span>
          <h3 class="mt-12">Scale Operations</h3>
          <div class="mt-12"><span class="price-amount">£769</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£0 setup · Yr 1: £9,228 · 3-Yr: £27,684</div>
          <p class="mt-12">Growth Team + Xero/Sage webhooks, Priority UK SLA, and quarterly template tuning.</p>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Gas Safety FAQs</span><h2>Four common operational questions.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>How long does CSV import and rollout take?</summary><div class="faq-body">Full rollout completes within 4 weeks (up to 28 working days), covering CSV property/boiler import, custom domain provisioning, offline field QA, and team onboarding.</div></details>
        <details class="faq-item"><summary>Does capture work in basement boiler houses without mobile signal?</summary><div class="faq-body">Yes. Drafts, readings, and photos cache locally on the engineer&#39;s device and synchronise deterministically once connectivity returns.</div></details>
        <details class="faq-item"><summary>Can landlords and letting agents download certificates directly?</summary><div class="faq-body">Yes. Unlimited free read-only client portals let landlords and managing agents view live compliance status and download Ed25519-signed PDFs.</div></details>
        <details class="faq-item"><summary>Does ScutariLabs claim Gas Safe Register endorsement?</summary><div class="faq-body">No. Workflows align with GSIUR 1998 and IGEM/G/11 guidance; legal certification responsibility remains solely with the Gas Safe registered business and engineer.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/gas-heating", default_org="Gas & Commercial Heating Contractor")}
"""
    return render_page(
        title="Gas Safety & Commercial Plant Portal | ScutariLabs Studio",
        description="Offline CP12, IGEM/G/11 GIUSP, 8-week non-domestic plant room audits, and AM/PM dispatch sealed with Ed25519 cryptographic proof.",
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
          <span class="eyebrow">Flagship Workstream · Fire Risk Assessments (FRA)</span>
          <h1>Structured s.156 written FRAs, fire doors &amp; photographic remedial close-out.</h1>
          <p class="lead">
            Built for UK Fire Risk Assessment consultancies and statutory estate duty-holders. Capture Type 1–4 FRAs (PAS 79-1/2), communal fire door audits, and Residential PEEPs offline — sealed with Ed25519 proof.
          </p>
          <div class="cta-row">
            <a href="#scope" class="btn btn-primary btn-lg">Scope FRA Deployment</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Inspect Live Engine Demo &rarr;</a>
          </div>
          {DEMO_SANDBOX_NOTE}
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
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Workflow</th><th>Statutory Alignment</th><th>Engine Capability</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Full Written Type 1–4 FRAs</td><td>BSA s.156 &amp; PAS 79-1/2</td><td>Structured offline capture of hazards, compartmentation photos &amp; signed written reports.</td></tr>
            <tr><td class="td-strong">Fire Door &amp; Compartmentation Audits</td><td>Fire Safety (England) Regs 2022</td><td>Asset-tagged communal &amp; flat-entrance door checks with gap, seal &amp; closer evidence.</td></tr>
            <tr><td class="td-strong">Photographic Remedial Close-Out</td><td>BSR &amp; insurer audit trails</td><td>Priority SLAs (High/Medium/Low) requiring before/after photos before action closure.</td></tr>
            <tr><td class="td-strong">Residential PEEPs &amp; BEEPs</td><td>Residential PEEPs Regs 2025</td><td>PCFRA tracking, Art. 9 resident consent logs, and Fire &amp; Rescue Authority share records.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-4 mt-32">
        <div class="card"><h3>Offline Risers &amp; Cores</h3><p>Complete full written Type 1–4 surveys in stairwells and basements with zero signal.</p></div>
        <div class="card"><h3>Immutable Sign-Off</h3><p>Lock assessor reports and remedial close-outs with SHA-256 + Ed25519 manifests.</p></div>
        <div class="card"><h3>Client Action Portals</h3><p>Give managing agents and freeholders unlimited free read-only action dashboards.</p></div>
        <div class="card"><h3>4-Week Handover</h3><p>Configured, QA-tested, and live within 4 weeks (up to 28 working days).</p></div>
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
          <span class="badge badge-blue">FRA Consultancies · Banded SaaS</span>
          <h3 class="mt-12">£459 / £619 / £769 per month · £0 Setup</h3>
          <p class="mt-12">For 1–20 fire risk assessors. Includes white-label client portals, offline capture, Ed25519 signed PDFs, and 5 free office seats (£30/month extra seat).</p>
          <div class="card-footer"><a href="/pricing#banded-saas">View Banded SaaS Tiers &rarr;</a></div>
        </div>
        <div class="card card-featured">
          <span class="badge badge-green">Estate Duty-Holders · Track B Suites</span>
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
        <details class="faq-item"><summary>Can templates match our existing PAS 79-1/2 report structure?</summary><div class="faq-body">Yes. During Week 1–3 of your 4-week rollout (up to 28 working days), we align sections, risk matrices, and branded PDF output to your practice&#39;s PAS 79 layout.</div></details>
        <details class="faq-item"><summary>How do external fire risk assessors upload reports for estate clients?</summary><div class="faq-body">On Estate Suites, third-party FRA assessors upload signed reports and action lists via scoped magic links at £0 licence fee.</div></details>
        <details class="faq-item"><summary>Can remedial contractors upload before-and-after closure photos?</summary><div class="faq-body">Yes. Actions require photographic close-out and reviewer sign-off before status shifts to closed, locking the full evidence chain with Ed25519.</div></details>
        <details class="faq-item"><summary>How is Residential PEEPs personal data protected?</summary><div class="faq-body">PEEPs profiles enforce UK GDPR Article 9 consent timestamps and strict RBAC so general contractors never see resident mobility or health records.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/fire-risk-assessments", default_org="Fire Risk Assessment (FRA) Consultancy")}
"""
    return render_page(
        title="Fire Risk Assessments (FRA) & s.156 Portal | ScutariLabs Studio",
        description="Structured BSA s.156 written Type 1–4 Fire Risk Assessments (PAS 79-1/2), fire door audits, photographic remedial close-out, and Residential PEEPs.",
        canonical_path="/industries/fire-risk-assessments",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_housing():
    mockup = """
      <div class="browser-frame" aria-label="Housing Compliance and Awaab's Law preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">compliance.yourhousing.org.uk/awaabs-law/case-4418</div>
          <span class="badge badge-amber"><span class="badge-dot"></span>24h Clock Active</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-alert);">14h 22m</div><div class="mock-kpi-lbl">24h Emergency Left</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">Day 3 / 10</div><div class="mock-kpi-lbl">Investigation Clock</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-verified);">99.8%</div><div class="mock-kpi-lbl">Gas &amp; FRA RAG</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Case #4418 · Excess Cold &amp; Heating Failure · 28 Birchwood</div><div class="mock-sub">Vulnerability flag scoped to Housing Compliance role only</div></div>
            <span class="badge badge-amber">Emergency</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">3-Working-Day Written Tenant Summary</div><div class="mock-sub">Timestamped delivery proof sealed with Ed25519</div></div>
            <span class="badge badge-blue">Due 23 Dec</span>
          </div>
          <div class="seal-bar"><span><strong>BSA s.88 Golden Thread ZIP</strong> · Gas + FRA + Awaab&#39;s Trail</span><span class="mono">Ed25519 Sealed</span></div>
        </div>
      </div>"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Core Estate Vertical · Housing Associations</span>
          <h1>Gas Safety, written FRAs &amp; Awaab&#39;s Law Phase 2 clocks in one isolated suite.</h1>
          <p class="lead">
            Enforce Awaab&#39;s Law Phase 2 statutory timelines (in force <strong>30 November 2026</strong> — excess cold/heating, fire, and priority hazards) alongside Gas Safety, s.156 FRAs, BSA s.88 Golden Thread exports, and optional ACOP L8 / EICR / Asbestos registers.
          </p>
          <div class="cta-row">
            <a href="#scope" class="btn btn-primary btn-lg">Scope Housing Estate Suite</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Inspect Live Gas Demo &rarr;</a>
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
        <div class="card"><h3>s.156 Written FRAs</h3><p>PAS 79-1/2 assessments, fire door inspections, and photographic remedial close-out.</p></div>
        <div class="card"><h3>L8, EICR &amp; Asbestos</h3><p>Optional ACOP L8 water hygiene, EICR, and CAR 2012 asbestos register tracking.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Housing Pricing (GBP)</span>
        <h2>Start with a Gas/FRA DLO band or deploy a unified Estate Suite.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Tier</th><th>Scope</th><th>Setup (40/40/20)</th><th>Monthly</th><th>3-Year Total</th></tr></thead>
          <tbody>
            <tr><td class="td-strong">Banded SaaS (DLO Pilot)</td><td>Up to 20 field staff (Gas or FRA) + 5 free office seats</td><td class="td-strong">£0</td><td>£459–£769/month</td><td>£16,524–£27,684</td></tr>
            <tr><td class="td-strong">Estate Standard</td><td>Up to 1,000 units · 2–3 unified modules</td><td class="td-strong">£10,950</td><td>£1,450/month</td><td class="td-strong">£63,150</td></tr>
            <tr class="tr-highlight"><td class="td-strong">Estate Portfolio</td><td>1,001–5,000 units · Full stack + two-way HMS sync</td><td class="td-strong">£14,500</td><td>£1,895/month</td><td class="td-strong">£82,720</td></tr>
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
        <details class="faq-item"><summary>Can we integrate with our Housing Management System (HMS)?</summary><div class="faq-body">Yes. Estate Portfolio includes two-way HMS/CAFM/ERP webhook and API sync.</div></details>
        <details class="faq-item"><summary>How long does deployment take?</summary><div class="faq-body">Standard rollouts complete within 4 weeks (up to 28 working days), including CSV asset intake, offline QA, and staff onboarding.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/housing-associations", default_org="Housing Association / Social Landlord")}
"""
    return render_page(
        title="Housing Associations & Awaab's Law Phase 2 | ScutariLabs Studio",
        description="Unified Gas Safety, s.156 Fire Risk Assessments, Awaab's Law Phase 2 SLA clocks, and BSA s.88 Golden Thread exports for UK Housing Associations.",
        canonical_path="/industries/housing-associations",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_block_management():
    mockup = """
      <div class="browser-frame" aria-label="BTR and Block Management Golden Thread preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">blocks.youragent.co.uk/bsr/golden-thread</div>
          <span class="badge badge-green"><span class="badge-dot"></span>28-Day BAC Ready</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-verified);">Ready</div><div class="mock-kpi-lbl">28-Day BAC Pack</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">38 Active</div><div class="mock-kpi-lbl">PEEPs Consent Logged</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">100%</div><div class="mock-kpi-lbl">s.156 FRAs In-Date</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Meridian Tower (HRB) · BSR Safety Case &amp; BAC Pack</div><div class="mock-sub">s.156 FRA, fire doors &amp; Mandatory Occurrence register synced</div></div>
            <span class="badge badge-green">ZIP Ready</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">Communal Boiler Plant &amp; ACOP L8 Water Hygiene</div><div class="mock-sub">8-week plant audit &amp; sentinel temperatures signed offline</div></div>
            <span class="badge badge-blue">Verified</span>
          </div>
          <div class="seal-bar"><span><strong>Freeholder / RMC Portals:</strong> Unlimited Free Access</span><span class="mono">Ed25519 Verified</span></div>
        </div>
      </div>"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Core Estate Vertical · BTR, PBSA &amp; Block Management</span>
          <h1>s.156 FRAs, 28-day BSR BAC packs &amp; Residential PEEPs in one clean archive.</h1>
          <p class="lead">
            Unify written Fire Risk Assessments, 28-day Building Assessment Certificate packs, Residential PEEPs (in force <strong>6 April 2026</strong>), communal gas &amp; plant rooms, and ACOP L8 water hygiene — with unlimited freeholder and RMC portals.
          </p>
          <div class="cta-row">
            <a href="#scope" class="btn btn-primary btn-lg">Scope Block Portfolio Suite</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Inspect Live Plant Demo &rarr;</a>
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
        <h2>Five residential block duties unified on a single-tenant database.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Statutory Stream</th><th>UK Guidance</th><th>Platform Output</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">s.156 Full Written FRAs</td><td>Fire Safety Order 2005 / PAS 79</td><td>Written Type 1–4 FRAs, fire door checks &amp; photographic remedial close-out.</td></tr>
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

  {render_scoping_form("/industries/block-management", default_org="BTR / PBSA / Block Managing Agent")}
"""
    return render_page(
        title="BTR, PBSA & Block Management | ScutariLabs Studio",
        description="Unified s.156 written FRAs, 28-day BSR BAC packs, Residential PEEPs, communal plant rooms, and ACOP L8 water hygiene for UK block managing agents.",
        canonical_path="/industries/block-management",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )
