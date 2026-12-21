from site_src.layout import DEMO_URL, VAT_NOTE_HTML, render_page, render_scoping_form
from site_src.pages_core import COMPETITOR_3YR_TABLE, COMPETITOR_MONTHLY_TABLE, GAS_PORTAL_MOCKUP


def build_industries_hub():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">UK Statutory Compliance Blueprints</span>
        <h1>One tamper-evident engine configured for five regulated UK sectors.</h1>
        <p class="lead">
          Start immediately with our live Gas &amp; Plant Room reference build on £0-setup Banded SaaS, or deploy a unified Multi-Module Estate Suite for Housing Associations, Martyn&#39;s Law estates, BTR/PBSA blocks, and Care Groups.
        </p>
        <div class="jump-pills" aria-label="Jump to industry vertical">
          <a class="jump-pill" href="#gas-heating">Gas &amp; Heating (Live Build)</a>
          <a class="jump-pill" href="#track-b">Housing Associations</a>
          <a class="jump-pill" href="#track-b">Martyn&#39;s Law Estates</a>
          <a class="jump-pill" href="#track-b">BTR &amp; Block Management</a>
          <a class="jump-pill" href="#track-b">Care &amp; Healthcare</a>
          <a class="jump-pill" href="#consultancies">FRA &amp; Water Consultancies</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="gas-heating">
    <div class="container">
      <div class="card card-featured">
        <div class="grid-2" style="align-items: center;">
          <div>
            <span class="badge badge-green"><span class="badge-dot"></span>Flagship Live Reference Build #01</span>
            <h2 class="mt-12">Gas &amp; Commercial Heating Contractors</h2>
            <p class="mt-12">
              Live, ungated production reference portal for 10–20 engineer domestic &amp; commercial gas teams. Covers CP12 landlord safety records, IGEM/G/11 GIUSP ID/AR warning notices, 8-week non-domestic plant room audits, CP17/CP42 certificates, AM/PM dispatch, and Ed25519 signed PDFs.
            </p>
            <div class="pill-list mt-16">
              <span class="badge badge-blue">£0 Setup</span>
              <span class="badge">£399 / £499 / £649 per month</span>
              <span class="badge badge-green">5 Free Office Seats</span>
            </div>
            <div class="cta-row mt-24">
              <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Launch Live Gas Demo &rarr;</a>
              <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Explore Gas &amp; Heating Blueprint</a>
            </div>
          </div>
          {GAS_PORTAL_MOCKUP}
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="track-b">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Track B · Multi-Module Estate Suites</span>
        <h2>Four UK statutory duty-holder blueprints.</h2>
        <p>Every Track B estate suite runs on an isolated single-tenant database with unlimited free subcontractor certificate uploads, unlimited free stakeholder portals, and UK GDPR DPA/DPIA packs.</p>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="mb-16"><span class="badge badge-amber">In Force 30 November 2026</span></div>
          <h3>Housing Associations &amp; Social Landlords</h3>
          <p class="mt-12">Enforce Awaab&#39;s Law Phase 2 statutory countdowns (24-hour emergency, 10-working-day investigation, 3-day written tenant summary, 5-day safety works, 12-week preventative) unified with Big Six compliance and BSA s.88 Golden Thread exports.</p>
          <div class="pill-list mt-16">
            <span class="badge">Awaab&#39;s Law Phase 2</span>
            <span class="badge">Big Six</span>
            <span class="badge">BSA s.88 Golden Thread</span>
          </div>
          <p class="text-muted mt-16"><strong>Option 1:</strong> Estate Standard £9,500 + £1,195/mo · Estate Portfolio £14,500 + £1,895/mo</p>
          <div class="card-footer"><a href="/industries/housing-associations" class="btn btn-primary btn-sm">View Housing Blueprint &rarr;</a></div>
        </div>

        <div class="card">
          <div class="mb-16"><span class="badge badge-blue">SIA s.12 Guidance Live · Spring 2027</span></div>
          <h3>Martyn&#39;s Law Multi-Site Estates</h3>
          <p class="mt-12">Multi-venue Enhanced Tier (800+) and Standard Tier (200–799) governance under one named Senior Individual register — with Security of Information RBAC, reasonably practicable decision logs, and 72-hour SIA inspection packs.</p>
          <div class="pill-list mt-16">
            <span class="badge">Enhanced 800+</span>
            <span class="badge">Standard 200–799</span>
            <span class="badge">Security of Information</span>
          </div>
          <p class="text-muted mt-16"><strong>Option 1:</strong> Estate Standard (up to 10 venues) £9,500 + £1,195/mo · Estate Portfolio (11–25) £14,500 + £1,895/mo</p>
          <div class="card-footer"><a href="/industries/martyns-law" class="btn btn-primary btn-sm">View Martyn&#39;s Law Blueprint &rarr;</a></div>
        </div>

        <div class="card">
          <div class="mb-16"><span class="badge badge-blue">BSR 28-Day BAC &amp; PEEPs In Force</span></div>
          <h3>BTR, PBSA &amp; Block Managing Agents</h3>
          <p class="mt-12">Assemble 28-day Building Assessment Certificate (BAC) direction packs on demand, track Residential PEEPs &amp; BEEPs (in force 6 April 2026) with explicit resident consent logs, manage s.156 written FRAs, and grant unlimited freeholder/RMC portals.</p>
          <div class="pill-list mt-16">
            <span class="badge">28-Day BAC</span>
            <span class="badge">Residential PEEPs</span>
            <span class="badge">s.156 FRAs</span>
          </div>
          <p class="text-muted mt-16"><strong>Option 1:</strong> Estate Standard £9,500 + £1,195/mo · Estate Portfolio £14,500 + £1,895/mo</p>
          <div class="card-footer"><a href="/industries/block-management" class="btn btn-primary btn-sm">View Block Management Blueprint &rarr;</a></div>
        </div>

        <div class="card">
          <div class="mb-16"><span class="badge badge-green">CQC Safe Environments &amp; HTM 04-01</span></div>
          <h3>Care Home Groups &amp; Private Healthcare</h3>
          <p class="mt-12">Stop backfilled water logs with tamper-evident HTM 04-01 / SHTM 04-01 flushing and TMV D08 scald-risk quarantine alerts, sleeping-risk FRAs, resident PEEPs, CP42 commercial kitchens, and LOLER hoist registers.</p>
          <div class="pill-list mt-16">
            <span class="badge">HTM 04-01 / TMV D08</span>
            <span class="badge">Sleeping-Risk FRA</span>
            <span class="badge">CQC Estates Pack</span>
          </div>
          <p class="text-muted mt-16"><strong>Option 1:</strong> Estate Standard (up to 10 homes) £9,500 + £1,195/mo · Estate Portfolio (11–25) £14,500 + £1,895/mo</p>
          <div class="card-footer"><a href="/industries/care-healthcare" class="btn btn-primary btn-sm">View Care &amp; Healthcare Blueprint &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Cross-Vertical Statutory Matrix</span>
        <h2>How the five core modules map across UK estates and contractors.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Sector</th>
              <th>Gas &amp; Plant</th>
              <th>FRA / PEEPs</th>
              <th>Water (L8 / HTM 04-01)</th>
              <th>Awaab&#39;s Law &amp; Big Six</th>
              <th>Martyn&#39;s Law</th>
            </tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Gas &amp; Commercial Heating</td><td>Core Live Module</td><td>Optional</td><td>Optional</td><td>DLO Sync</td><td>—</td></tr>
            <tr><td class="td-strong">Housing Associations</td><td>CP12 &amp; Plant</td><td>s.156 / PAS 79</td><td>ACOP L8</td><td>Phase 2 Clocks</td><td>Community Venues</td></tr>
            <tr><td class="td-strong">Martyn&#39;s Law Estates</td><td>Plant &amp; CP42</td><td>s.156 / Crowd FRA</td><td>ACOP L8</td><td>—</td><td>Enhanced / Standard</td></tr>
            <tr><td class="td-strong">BTR / PBSA Block Managers</td><td>Communal Plant</td><td>s.156 + PEEPs</td><td>ACOP L8</td><td>28-Day BAC Pack</td><td>Large Mixed-Use</td></tr>
            <tr><td class="td-strong">Care &amp; Healthcare Estates</td><td>CP42 &amp; Boilers</td><td>Sleeping-Risk FRA</td><td>HTM 04-01 / TMV</td><td>LOLER &amp; PUWER</td><td>Large Campuses</td></tr>
          </tbody>
        </table>
      </div>

      <div class="callout callout-blue mt-32" id="consultancies">
        <h3>Running a 10–20 Assessor FRA or ACOP L8 Water Hygiene Consultancy?</h3>
        <p class="mt-12">You do not need an Estate Suite. Deploy a single-workflow branded compliance portal on <strong>£0-setup Banded Compliance SaaS (£399 / £499 / £649 per month)</strong> with offline mobile capture, Ed25519 signed PDFs, 5 free internal office seats, and unlimited free read-only client portals.</p>
        <div class="cta-row mt-16">
          <a href="/pricing#banded-saas" class="btn btn-primary btn-sm">See Banded SaaS Pricing &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-sm">Scope Consultancy Rollout</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Low-Risk Adoption Path</span>
        <h2>Land with Gas, expand across the estate.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="step-num">PHASE 1 · 2 WEEKS</span>
          <h3>Deploy Your First Live Workflow</h3>
          <p>Prove offline field capture, AM/PM dispatch, and Ed25519 signing on a single high-frequency team (such as Gas/Plant DLO or Water Hygiene) with zero ERP disruption.</p>
        </div>
        <div class="card">
          <span class="step-num">PHASE 2 · UNIFIED ESTATE</span>
          <h3>Activate Full Track B Statutory Modules</h3>
          <p>Turn on Awaab&#39;s Law clocks, s.156 FRAs, Residential PEEPs, or Martyn&#39;s Law registers on the exact same isolated database and invite subcontractors at £0 licence cost.</p>
        </div>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries")}
"""
    return render_page(
        title="UK Statutory Compliance Blueprints | Industries | ScutariLabs",
        description="Explore ScutariLabs UK statutory compliance blueprints: live Gas & Plant reference build plus Track B suites for Housing Associations, Martyn's Law, BTR/PBSA blocks, and Care Groups.",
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
          <span class="eyebrow">Flagship Live Reference Build · Gas &amp; Commercial Heating</span>
          <h1>Offline CP12, GIUSP &amp; plant room compliance — without per-seat admin fees.</h1>
          <p class="lead">
            Built for 10–20 engineer UK domestic &amp; commercial gas contractors. Capture CP12s, IGEM/G/11 ID/AR warning notices, 8-week non-domestic plant audits, and CP17/CP42 certificates with Ed25519 cryptographic proof — £0 upfront setup.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Gas Portal Demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book 2-Week Rollout Call</a>
          </div>
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">60-Second Guided Walkthrough</span>
        <h2>Four workflows you can verify live right now.</h2>
      </div>
      <div class="grid-4">
        <div class="card"><span class="step-num">01</span><h4>CP12 Safety Record</h4><p>Log combustion ratios, flue flow/spillage, and landlord/tenant signatures with offline resilience.</p></div>
        <div class="card"><span class="step-num">02</span><h4>GIUSP ID / AR Notice</h4><p>Issue IGEM/G/11 Immediately Dangerous or At Risk notices with valve-cap photos and escalation alerts.</p></div>
        <div class="card"><span class="step-num">03</span><h4>AM/PM Dispatch Board</h4><p>Allocate engineer slots, track 8-week plant checks, and log timestamped no-access evidence.</p></div>
        <div class="card"><span class="step-num">04</span><h4>Ed25519 Signed PDF</h4><p>Export a white-label PDF sealed with SHA-256 + Ed25519 proof for letting agents and landlords.</p></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Statutory Workflow Matrix</span>
        <h2>Domestic &amp; non-domestic UK gas workflows out of the box.</h2>
        <p>Workflows are structured around the Gas Safety (Installation and Use) Regulations 1998 and IGEM/G/11. Legal responsibility remains with the Gas Safe registered business and competent engineer.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Workflow</th>
              <th>UK Guidance Alignment</th>
              <th>Captured Field Evidence</th>
              <th>Automated Output</th>
            </tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Domestic Landlord Gas Safety (CP12)</td><td>GSIUR 1998 Reg. 36</td><td>Appliance checks, flue/ventilation, FGA readings, tenant &amp; engineer signatures</td><td>White-label Ed25519 signed PDF + 10/11-month renewal trigger</td></tr>
            <tr><td class="td-strong">Unsafe Situations (GIUSP)</td><td>IGEM/G/11 (ID &amp; AR)</td><td>Fault classification, isolation/cap-off photo, warning label confirmation, customer counter-sign</td><td>Instant office escalation alert + signed warning notice PDF</td></tr>
            <tr><td class="td-strong">8-Week Non-Domestic Plant Room Audits</td><td>IGEM/UP/10 &amp; commercial plant SOPs</td><td>Cascade boilers, gas interlocks, ventilation louvres, pressure gauges, plant photos</td><td>Time-stamped plant audit trail + overdue RAG indicator</td></tr>
            <tr><td class="td-strong">Commercial Heating &amp; Catering (CP17 / CP42)</td><td>Non-domestic heating &amp; commercial kitchen gas safety</td><td>Multi-burner appliances, interlock proving, canopy extraction &amp; purge records</td><td>Signed commercial certificate + landlord portal access</td></tr>
            <tr><td class="td-strong">No-Access Audit Packs</td><td>Landlord "all reasonable steps" defence</td><td>GPS/time-stamped door photo, calling card proof, SMS/letter attempt log</td><td>Chronological PDF evidence bundle for housing &amp; managing agents</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2 mt-32">
        <div class="card"><h3>Zero Signal Plant Rooms</h3><p>Engineers never lose half-finished combustion readings in concrete basements — local offline queues sync cleanly back at the van.</p></div>
        <div class="card"><h3>5 Free Office &amp; Dispatch Seats</h3><p>Add schedulers, compliance checkers, and directors without paying £44–£59/user/month per office login.</p></div>
        <div class="card"><h3>Unlimited Free Landlord Portals</h3><p>Give letting agents, housing associations, and commercial facilities managers instant read-only certificate downloads.</p></div>
        <div class="card"><h3>Tamper-Evident Insurer Defence</h3><p>Every CP12 and GIUSP ID notice carries an Ed25519 signature proving when and by whom it was locked.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Option 1 Banded SaaS · £0 Setup</span>
        <h2>Predictable banded pricing vs UK commercial field software.</h2>
        <p>12-month term, 30-day rolling after. Includes white-label domain, isolated DB, CSV import, 5 free office seats (£25/mo extra), and unlimited free landlord portals.</p>
      </div>
      <div class="grid-3 mb-24">
        <div class="card">
          <span class="badge">Up to 10 Engineers</span>
          <h3 class="mt-12">Core Team</h3>
          <div class="mt-12"><span class="price-amount">£399</span><span class="price-unit">/mo</span></div>
          <div class="price-meta">£0 setup · Yr 1: £4,788 · 3-Yr: £14,364</div>
          <p class="mt-12">Full CP12, GIUSP ID/AR, and non-domestic plant workflow with Ed25519 PDFs and 5 free office seats.</p>
        </div>
        <div class="card card-featured">
          <span class="badge badge-blue">Most Popular · 11–15 Engineers</span>
          <h3 class="mt-12">Growth Team</h3>
          <div class="mt-12"><span class="price-amount">£499</span><span class="price-unit">/mo</span></div>
          <div class="price-meta">£0 setup · Yr 1: £5,988 · 3-Yr: £17,964</div>
          <p class="mt-12">Core Team + AM/PM Dispatch Board, no-access packs, and automated certificate renewal alerts.</p>
        </div>
        <div class="card">
          <span class="badge">16–20 Engineers</span>
          <h3 class="mt-12">Scale Operations</h3>
          <div class="mt-12"><span class="price-amount">£649</span><span class="price-unit">/mo</span></div>
          <div class="price-meta">£0 setup · Yr 1: £7,788 · 3-Yr: £23,364</div>
          <p class="mt-12">Growth Team + Xero/Sage &amp; webhook sync, Priority UK SLA, and quarterly statutory template tuning.</p>
        </div>
      </div>

      <h3 class="mb-16">Monthly Savings vs Commercial Peers (Ex. VAT)</h3>
      {COMPETITOR_MONTHLY_TABLE}
      <h3 class="mt-32 mb-16">3-Year Savings vs Commercial Peers (Ex. VAT)</h3>
      {COMPETITOR_3YR_TABLE}
      {VAT_NOTE_HTML}

      <div class="callout callout-blue mt-24">
        <h4>Housing DLO or Multi-Trade Estate Team?</h4>
        <p>Start with £0-setup Gas &amp; Plant Banded SaaS today, then expand on the same isolated database into <a href="/industries/housing-associations">Awaab&#39;s Law Phase 2 &amp; Big Six Estate Suites</a> without migrating a single asset record.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">Gas Buyer FAQs</span>
        <h2>Six questions from UK gas operations directors.</h2>
      </div>
      <div class="faq-list">
        <details class="faq-item"><summary>Can we migrate our existing properties and CP12 renewal dates from Tradify, Joblogic, or Commusoft?</summary><div class="faq-body">Yes. CSV asset, property, landlord, and renewal-date import is included at £0 setup during your 2-week rollout.</div></details>
        <details class="faq-item"><summary>Does the portal work in basement plant rooms with zero mobile signal?</summary><div class="faq-body">Yes. Forms, appliance readings, and photos cache locally on the engineer&#39;s device and synchronise cleanly once connectivity returns.</div></details>
        <details class="faq-item"><summary>How do landlords and letting agents receive signed CP12 certificates?</summary><div class="faq-body">You can email branded Ed25519-signed PDFs directly and provide unlimited free read-only landlord/agent portal logins so they can pull certificates on demand.</div></details>
        <details class="faq-item"><summary>Are we claiming official Gas Safe Register accreditation?</summary><div class="faq-body">No. ScutariLabs structures templates around GSIUR 1998 and IGEM/G/11 guidance; legal gas safety certification responsibility always rests with the Gas Safe registered business and engineer.</div></details>
        <details class="faq-item"><summary>Does Scale Operations sync invoices to Xero or Sage?</summary><div class="faq-body">Yes. Scale Operations (£649/mo) includes Xero/Sage and custom webhook synchronisation alongside Priority UK support and quarterly template tuning.</div></details>
        <details class="faq-item"><summary>What if we grow past 20 field engineers?</summary><div class="faq-body">We seamlessly extend your isolated single-tenant instance onto a bespoke band or Estate Suite without downtime or data migration.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/gas-heating", default_org="Regulated Gas / Heating / Plant Contractor")}
"""
    return render_page(
        title="Gas Safety & Commercial Plant Portal | Live Demo | ScutariLabs",
        description="Offline CP12, GIUSP ID/AR, 8-week non-domestic plant room audits, and AM/PM dispatch on £0-setup Banded SaaS (£399–£649/mo) with 5 free office seats.",
        canonical_path="/industries/gas-heating",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_housing():
    mockup = """
      <div class="browser-frame" aria-label="Awaab's Law Phase 2 case card preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">compliance.yourhousing.org.uk/awaabs-law/case-4418</div>
          <span class="badge badge-amber"><span class="badge-dot"></span>24h Clock Active</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-alert);">14h 22m</div><div class="mock-kpi-lbl">24h Emergency Remaining</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">Day 3 / 10</div><div class="mock-kpi-lbl">Working-Day Investigation</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-verified);">99.8%</div><div class="mock-kpi-lbl">Big Six Portfolio RAG</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Case #4418 · Severe Damp &amp; Mould · 28 Birchwood Close</div><div class="mock-sub">Tenant vulnerability flag restricted to Housing Compliance role</div></div>
            <span class="badge badge-amber">Emergency</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">Written Tenant Summary (3-Working-Day Statutory Deadline)</div><div class="mock-sub">Auto-queued for dispatch · Ed25519 delivery proof logged</div></div>
            <span class="badge badge-blue">Due 23 Dec</span>
          </div>
          <div class="seal-bar"><span><strong>BSA s.88 Golden Thread ZIP Ready</strong> · Big Six + Awaab&#39;s Trail</span><span class="mono">Ed25519 Sealed</span></div>
        </div>
      </div>"""

    zip_tree = """housing_golden_thread_export_block_A_2026-12.zip
├── ed25519_verification_manifest.json
├── tenant_public_key.pub
├── 01_awaabs_law_phase2/
│   ├── case_4418_chronology_signed.pdf
│   ├── written_tenant_summary_3wd_proof.pdf
│   └── no_access_reasonable_endeavours_log.pdf
├── 02_big_six_statutory/
│   ├── gas_cp12_plant_register_signed.pdf
│   ├── fire_s156_pas79_fra_signed.pdf
│   ├── electrical_eicr_register.pdf
│   ├── water_acop_l8_sentinel_logs.pdf
│   ├── lifts_loler_thorough_exam.pdf
│   └── asbestos_car2012_register.pdf
└── 03_subcontractor_uploads_verified/"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Housing Associations &amp; Social Landlords</span>
          <h1>Awaab&#39;s Law Phase 2 statutory clocks, Big Six &amp; Golden Thread in one isolated suite.</h1>
          <p class="lead">
            Awaab&#39;s Law Phase 2 has been in force across England since <strong>30 November 2026</strong>. Enforce 24-hour emergency and working-day investigation clocks, prove "all reasonable endeavours" on no-access cases, and unify Big Six compliance with Ed25519 audit proof.
          </p>
          <div class="cta-row">
            <a href="#scope" class="btn btn-primary btn-lg">Scope Housing Estate Suite &rarr;</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Inspect Live Gas Engine Demo</a>
          </div>
        </div>
        {mockup}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Awaab&#39;s Law Phase 2 · In Force 30 November 2026</span>
        <h2>Bank-holiday-aware statutory clocks with automatic escalation.</h2>
        <p>Workflows are structured around published UK statutory guidance for social landlords in England (with Phase 3 readiness for 2027). Legal compliance remains the duty of the registered provider.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Statutory Milestone</th>
              <th>Clock Type</th>
              <th>Compliance Engine Automation</th>
              <th>Evidential Proof Produced</th>
            </tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Emergency Hazards</td><td><strong>24 hours</strong> (calendar clock)</td><td>Immediate priority dispatch alert + 6h / 12h / 18h escalation warnings</td><td>Timestamped make-safe completion &amp; photo record</td></tr>
            <tr><td class="td-strong">Significant Hazard Investigation</td><td><strong>10 working days</strong></td><td>England &amp; Wales bank-holiday-aware countdown from tenant report</td><td>Signed surveyor inspection report &amp; moisture/hazard logs</td></tr>
            <tr><td class="td-strong">Written Summary to Tenant</td><td><strong>3 working days</strong> from investigation</td><td>Auto-generated plain-English summary template with delivery tracking</td><td>Timestamped email/portal/postal proof sealed with Ed25519</td></tr>
            <tr><td class="td-strong">Relevant Safety Works</td><td><strong>5 working days</strong> from investigation</td><td>Linked works order dispatch to DLO or zero-licence subcontractor</td><td>Completion sign-off &amp; before/after evidence photos</td></tr>
            <tr><td class="td-strong">Preventative Works / Decant</td><td><strong>12 weeks</strong> ceiling</td><td>Milestone tracker + alternative accommodation decant audit trail</td><td>Full Housing Ombudsman &amp; RSH inspection chronology</td></tr>
          </tbody>
        </table>
      </div>
      <div class="grid-2 mt-24">
        <div class="callout callout-amber">
          <h4>No-Access "All Reasonable Endeavours" Evidence</h4>
          <p>Log every call, SMS, letter, and timestamped door-knock photograph chronologically so the association can evidence reasonable endeavours to the Housing Ombudsman or RSH.</p>
        </div>
        <div class="callout callout-blue">
          <h4>Phase 3 Readiness (Expected 2027)</h4>
          <p>The modular hazard taxonomy is designed so additional HHSRS hazard categories under Phase 3 activate via configuration without rebuilding your database.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Unified "Big Six" Compliance</span>
        <h2>Every statutory stream on one single-tenant database.</h2>
      </div>
      <div class="grid-3">
        <div class="card"><h3>1. Gas &amp; Communal Plant</h3><p>CP12s, GIUSP ID/AR notices, and 8-week non-domestic plant room audits (live engine).</p></div>
        <div class="card"><h3>2. Fire Safety (s.156 / PAS 79)</h3><p>Full written FRAs, fire door checks, remedial SLAs, and Residential PEEPs / BEEPs.</p></div>
        <div class="card"><h3>3. Electrical (EICR)</h3><p>5-year domestic &amp; communal EICR tracking with C1/C2 urgent remediation escalation.</p></div>
        <div class="card"><h3>4. Water Hygiene (ACOP L8)</h3><p>Communal tank inspections, sentinel temperature logs, and HSG274 flushing proof.</p></div>
        <div class="card"><h3>5. Lifts (LOLER)</h3><p>6-monthly passenger lift thorough examinations and defect closure tracking.</p></div>
        <div class="card"><h3>6. Asbestos (CAR 2012)</h3><p>Communal asbestos registers, annual re-inspection dates, and contractor pre-work sign-off.</p></div>
      </div>
      <div class="callout callout-green mt-24">
        <h4>Zero-Licence Subcontractor Upload Portal Included</h4>
        <p>External gas, electrical, fire, lift, and asbestos contractors upload signed certificates directly via scoped magic links at <strong>£0 per-user licence fee</strong> — eliminating manual inbox chasing.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="grid-2" style="align-items: center;">
        <div>
          <span class="eyebrow">Building Safety Act s.88 Golden Thread</span>
          <h2>One-click cryptographic audit ZIP bundles.</h2>
          <p class="mt-12">Export any block, scheme, or tenancy into a structured Golden Thread ZIP containing every signed statutory PDF, Awaab&#39;s Law chronology, and an offline-verifiable Ed25519 manifest.</p>
          <div class="cta-row mt-24">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">See Live Engine Reference Build &rarr;</a>
            <a href="/security" class="btn btn-secondary btn-sm">Inspect Security &amp; DPIA Pack</a>
          </div>
        </div>
        <pre class="code-block">{zip_tree}</pre>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Option 1 Housing Pricing (GBP)</span>
        <h2>Start with a £0-setup DLO pilot or deploy a full Estate Suite.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Option</th><th>Scope</th><th>Setup Fee</th><th>Monthly Fee</th><th>3-Year Total</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Phase 1 DLO Gas Pilot (Banded SaaS)</td><td>Up to 20 DLO gas engineers + 5 free office seats</td><td class="td-strong">£0</td><td>£399–£649/mo</td><td>£14,364–£23,364</td></tr>
            <tr><td class="td-strong">Estate Standard</td><td>Up to 1,000 units · 2–3 modules + unlimited subcontractors</td><td class="td-strong">£9,500 (40/40/20)</td><td>£1,195/mo</td><td class="td-strong">£52,520</td></tr>
            <tr class="tr-highlight"><td class="td-strong">Estate Portfolio (Recommended)</td><td>1,001–5,000 units · Full 5-module stack + HMS/CAFM sync</td><td class="td-strong">£14,500 (40/40/20)</td><td>£1,895/mo</td><td class="td-strong">£82,720</td></tr>
            <tr><td class="td-strong">Enterprise Custom</td><td>5,000+ units · Entra ID SSO &amp; optional UK AWS/Azure tenancy</td><td>Scoped</td><td>Custom SLA</td><td>Scoped</td></tr>
          </tbody>
        </table>
      </div>
      <div class="callout callout-green mt-24">
        <p><strong>Verified Housing Market Benchmark:</strong> Estate Portfolio (£82,720 over 3 years) saves <strong>17%–21%</strong> compared to True Compliance (£33,285–£35,000/yr = £99,855–£105,000 over 3 years) and delivers all five statutory modules for less than single-discipline fire tools like RiskBase360 (~£1/flat/month = £90,000 over 3 years for 2,500 flats).</p>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Housing Procurement FAQs</span><h2>Five questions from housing compliance &amp; IT leads.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>Does ScutariLabs integrate with our Housing Management System (HMS)?</summary><div class="faq-body">Estate Portfolio includes two-way HMS/CAFM/ERP webhook and API sync so tenancy records, repairs, and compliance status stay aligned.</div></details>
        <details class="faq-item"><summary>How are tenant vulnerability flags protected under UK GDPR?</summary><div class="faq-body">Vulnerability flags and special-category health data are isolated via role-based access control so repair subcontractors only view job-site technical instructions.</div></details>
        <details class="faq-item"><summary>Can we run a low-risk Phase 1 pilot with our in-house gas DLO first?</summary><div class="faq-body">Yes. Launch your DLO on £0-setup Banded SaaS first, then activate Awaab&#39;s Law and Big Six modules on the same isolated database.</div></details>
        <details class="faq-item"><summary>Do external Big Six contractors pay per-seat fees to upload certificates?</summary><div class="faq-body">No. Unlimited free subcontractor upload portals are included across Estate Standard and Estate Portfolio.</div></details>
        <details class="faq-item"><summary>Is ScutariLabs accredited by the Regulator of Social Housing (RSH) or BSR?</summary><div class="faq-body">No. We never claim regulator accreditation. Our workflows are structured around published UK statutory guidance to support your association&#39;s legal accountability.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/housing-associations", default_org="Housing Association / Social Landlord")}
"""
    return render_page(
        title="Housing Associations & Awaab's Law Phase 2 | ScutariLabs",
        description="Awaab's Law Phase 2 statutory clocks (in force 30 Nov 2026), Big Six compliance, and BSA s.88 Golden Thread exports for UK Housing Associations.",
        canonical_path="/industries/housing-associations",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_martyns_law():
    mockup = """
      <div class="browser-frame" aria-label="Martyn's Law Multi-Site Estate Dashboard preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">estates.yourgroup.co.uk/martyns-law/portfolio</div>
          <span class="badge badge-blue"><span class="badge-dot"></span>Senior Individual View</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val">14 Venues</div><div class="mock-kpi-lbl">6 Enhanced · 8 Standard</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-verified);">100%</div><div class="mock-kpi-lbl">72h SIA Packs Ready</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">RBAC Locked</div><div class="mock-kpi-lbl">Security of Information</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Grand Hall Arena (Cap. 2,400 · Enhanced Tier)</div><div class="mock-sub">Written compliance document &amp; CCTV/access measures reviewed Dec 2026</div></div>
            <span class="badge badge-green">SIA Ready</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">Riverside Conference Centre (Cap. 450 · Standard Tier)</div><div class="mock-sub">Evacuation, invacuation, lockdown &amp; comms drills verified</div></div>
            <span class="badge badge-blue">Standard</span>
          </div>
          <div class="seal-bar"><span><strong>Restricted Access:</strong> Named Senior Individual &amp; Security Lead only</span><span class="mono">Ed25519 Signed</span></div>
        </div>
      </div>"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Martyn&#39;s Law · Multi-Site Enhanced &amp; Standard Estates</span>
          <h1>Multi-site Martyn&#39;s Law governance ahead of Spring 2027 commencement.</h1>
          <p class="lead">
            With Home Office Section 27 statutory guidance live and <strong>SIA Section 12 regulatory guidance published on 15 December 2026</strong>, multi-venue operators need centralised Enhanced (800+) and Standard (200–799) governance — without leaking sensitive site security plans across general folders.
          </p>
          <div class="cta-row">
            <a href="#scope" class="btn btn-primary btn-lg">Scope Multi-Site Estate Suite &rarr;</a>
            <a href="/security" class="btn btn-secondary btn-lg">Inspect Security of Information Controls</a>
          </div>
        </div>
        {mockup}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Terrorism (Protection of Premises) Act 2025</span>
        <h2>Standard (200–799) &amp; Enhanced (800+) obligations mapped to one register.</h2>
        <p>Structured around published Home Office Section 27 and SIA Section 12 guidance. ScutariLabs does not claim official Home Office or SIA endorsement.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Statutory Obligation</th><th>Standard Tier (200–799)</th><th>Enhanced Tier (800+ &amp; Qualifying Events)</th><th>Compliance Engine Feature</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">1. Premises &amp; Event Scope Register</td><td>Capacity threshold &amp; SIA notification status</td><td>Enhanced premises &amp; 800+ qualifying event schedules</td><td>Central multi-site capacity &amp; tier register</td></tr>
            <tr><td class="td-strong">2. Responsible Person &amp; Senior Individual</td><td>Designated Responsible Person recorded</td><td>Mandatory named <strong>Senior Individual</strong> accountability</td><td>Signed role assignment &amp; board sign-off log</td></tr>
            <tr><td class="td-strong">3. Public Protection Procedures</td><td>Evacuation, invacuation, lockdown &amp; comms</td><td>Full multi-zone procedures &amp; staff drill records</td><td>Offline venue drill logs &amp; Ed25519 sign-off</td></tr>
            <tr><td class="td-strong">4. Public Protection Measures</td><td>Not required by statute</td><td>Monitoring, access control, physical security &amp; information security</td><td>Reasonably practicable decision &amp; cost-proportion log</td></tr>
            <tr><td class="td-strong">5. Written Compliance Document</td><td>Good-practice procedural summary</td><td>Mandatory written assessment &amp; SIA submission readiness</td><td>One-click 72-hour SIA inspection ZIP archive</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2 mt-32">
        <div class="card"><h3>Security of Information Isolation</h3><p>Sensitive counter-terrorism plans, access vulnerabilities, and monitoring blind spots are isolated behind strict RBAC — never stored in open shared drives alongside routine contractor files.</p></div>
        <div class="card"><h3>72-Hour SIA Inspection Readiness</h3><p>Compile an Ed25519-sealed venue pack showing Senior Individual oversight, staff drills, and reasonably practicable measures inside minutes of an SIA inspection notice.</p></div>
        <div class="card"><h3>Reasonably Practicable Decision Logs</h3><p>Record why specific physical or operational measures were adopted, staged, or judged disproportionate for each heritage, retail, or hospitality site.</p></div>
        <div class="card"><h3>Offline Venue &amp; Event Capture</h3><p>Security managers complete pre-event sweeps, radio checks, and lockdown drills offline in basements, arenas, and temporary event footprints.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Unified Venue Compliance</span>
        <h2>Unify Martyn&#39;s Law with Fire, Gas &amp; Water on one estate platform.</h2>
        <p>Most multi-site venues already manage s.156 Fire Risk Assessments, commercial kitchen CP42 gas safety, and ACOP L8 water hygiene. Running Martyn&#39;s Law on the exact same isolated database removes yet another £25k/yr single-purpose silo.</p>
      </div>
      <div class="callout callout-blue">
        <h4>See the Live Engine Before You Scope</h4>
        <p>Inspect how offline capture, dispatch, and Ed25519 document sealing work in practice via our live <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer">Gas &amp; Plant Room Reference Build &rarr;</a></p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Option 1 Multi-Site Pricing (GBP)</span>
        <h2>Built for multi-venue estates — with a candid note for single venues.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Estate Tier</th><th>Venue Scale</th><th>Implementation (40/40/20)</th><th>Monthly Fee</th><th>3-Year Total</th></tr></thead>
          <tbody>
            <tr><td class="td-strong">Estate Standard</td><td>Up to 10 venues/sites (2–3 unified modules)</td><td class="td-strong">£9,500 (£3,800/£3,800/£1,900)</td><td class="td-strong">£1,195/mo</td><td class="td-strong">£52,520</td></tr>
            <tr class="tr-highlight"><td class="td-strong">Estate Portfolio (Recommended)</td><td>11–25 venues/sites (Full 5-module stack)</td><td class="td-strong">£14,500 (£5,800/£5,800/£2,900)</td><td class="td-strong">£1,895/mo</td><td class="td-strong">£82,720</td></tr>
            <tr><td class="td-strong">Enterprise Custom</td><td>25+ venues (Entra ID SSO &amp; multi-entity)</td><td>Scoped</td><td>Custom SLA</td><td>Scoped</td></tr>
          </tbody>
        </table>
      </div>
      {VAT_NOTE_HTML}

      <div class="callout callout-amber mt-24">
        <h4>Candid Advice for Standalone Single Venues</h4>
        <p>If you operate a single independent community hall, pub, church, or standalone Standard Tier venue (200–799 capacity), <strong>you do not need a £9,500 multi-site compliance suite</strong>. We strongly recommend starting with the free official <strong>ProtectUK</strong> and Home Office Section 27 resources instead. ScutariLabs is engineered specifically for multi-site groups managing complex Enhanced and mixed-tier estates.</p>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Martyn&#39;s Law FAQs</span><h2>Five questions from estate directors &amp; heads of security.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>Is ScutariLabs endorsed or accredited by the Home Office or the SIA?</summary><div class="faq-body">No. ScutariLabs Ltd is an independent UK software provider. Our workflows align with published Home Office Section 27 and SIA Section 12 guidance (published 15 December 2026) and do not constitute official endorsement or legal advice.</div></details>
        <details class="faq-item"><summary>When is Martyn&#39;s Law expected to commence?</summary><div class="faq-body">Following the Terrorism (Protection of Premises) Act 2025 and the publication of SIA Section 12 guidance in December 2026, formal commencement is expected in Spring 2027. Deploying your register now ensures multi-site governance is audit-ready ahead of enforcement.</div></details>
        <details class="faq-item"><summary>How do you protect Security of Information for Enhanced Tier sites?</summary><div class="faq-body">Each client runs on an isolated single-tenant database with strict role-based isolation so counter-terrorism procedures and vulnerability records are only visible to the named Senior Individual and authorised security leads.</div></details>
        <details class="faq-item"><summary>Can we manage both Enhanced (800+) and Standard (200–799) venues in one portfolio?</summary><div class="faq-body">Yes. Each venue carries its own tier classification so Standard Tier sites only complete proportional public protection procedures while Enhanced sites maintain full measures and written compliance documents.</div></details>
        <details class="faq-item"><summary>Can we combine Martyn&#39;s Law with Fire Risk Assessments and Water Hygiene?</summary><div class="faq-body">Yes — Estate Standard includes 2–3 unified modules and Estate Portfolio includes all 5 UK statutory modules on the same isolated database.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/martyns-law", default_org="Multi-Site Venue / Hospitality / Martyn's Law Estate")}
"""
    return render_page(
        title="Martyn's Law Multi-Site Estate Compliance | ScutariLabs",
        description="Multi-site Martyn's Law compliance platform for Enhanced (800+) and Standard (200–799) UK estates aligned to Home Office s.27 and SIA s.12 guidance.",
        canonical_path="/industries/martyns-law",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_block_management():
    mockup = """
      <div class="browser-frame" aria-label="BTR and Block Management Building Safety preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">blocks.youragent.co.uk/bsr/golden-thread</div>
          <span class="badge badge-green"><span class="badge-dot"></span>28-Day BAC Ready</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-verified);">Ready</div><div class="mock-kpi-lbl">28-Day BAC Direction Pack</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">38 Active</div><div class="mock-kpi-lbl">Residential PEEPs (Consent Logged)</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val">100%</div><div class="mock-kpi-lbl">s.156 Written FRAs In-Date</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Meridian Tower (22 Storeys · HRB) · Safety Case Report</div><div class="mock-sub">Dec 2026 BSR BAC criteria mapped · Mandatory Occurrence log clean</div></div>
            <span class="badge badge-green">ZIP Ready</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">Annual BEEP &amp; Fire &amp; Rescue Authority Pack</div><div class="mock-sub">Residential PEEPs Regulations 2025 · Art. 9 consent verified</div></div>
            <span class="badge badge-blue">Shared</span>
          </div>
          <div class="seal-bar"><span><strong>Freeholder / RMC Read-Only Portal:</strong> Unlimited Free Access</span><span class="mono">Ed25519 Verified</span></div>
        </div>
      </div>"""

    zip_tree = """bsr_bac_direction_pack_meridian_tower_2026.zip
├── ed25519_verification_manifest.json
├── 01_safety_case_and_bac_criteria_dec2026/
├── 02_section156_written_fras_and_remedials/
├── 03_residential_peeps_and_annual_beeps_consent_log/
├── 04_mandatory_occurrence_reporting_register/
└── 05_communal_plant_cp17_and_acop_l8_water/"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">BTR, PBSA &amp; Block Managing Agents</span>
          <h1>28-day BSR Golden Thread packs, Residential PEEPs &amp; s.156 FRAs — without per-flat pricing.</h1>
          <p class="lead">
            Deliver instant Building Assessment Certificate (BAC) direction packs aligned to updated December 2026 BSR criteria, manage Residential PEEPs &amp; BEEPs (in force <strong>6 April 2026</strong>), and give institutional freeholders and RMCs unlimited free read-only portals.
          </p>
          <div class="cta-row">
            <a href="#scope" class="btn btn-primary btn-lg">Scope Block Portfolio Suite &rarr;</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Inspect Live Plant Room Demo</a>
          </div>
        </div>
        {mockup}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">High-Rise &amp; Multi-Occupied Statutory Matrix</span>
        <h2>Five core residential block regimes unified on one platform.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Statutory Regime</th><th>UK Regulatory Context</th><th>Engine Workflow</th><th>Audit Output</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">1. 28-Day BAC Direction Clock</td><td>Building Safety Act 2022 &amp; Dec 2026 BSR BAC criteria</td><td>Continuous safety case completeness tracker with 28-calendar-day countdown</td><td>One-click BSR submission ZIP</td></tr>
            <tr><td class="td-strong">2. Residential PEEPs &amp; BEEPs</td><td>Residential PEEPs Regulations 2025 (in force 6 April 2026)</td><td>PCFRA tracking, explicit resident Art. 9 consent logs, annual BEEP reviews</td><td>Controlled Fire &amp; Rescue Authority share log</td></tr>
            <tr><td class="td-strong">3. s.156 Full Written FRAs</td><td>Fire Safety Order 2005 (s.156 amendments)</td><td>Full written FRA repository, fire door &amp; compartmentation action closure</td><td>Ed25519 signed FRA &amp; remedial audit trail</td></tr>
            <tr><td class="td-strong">4. Mandatory Occurrence Reporting</td><td>BSR structural &amp; fire safety reporting duties</td><td>Structured incident capture, 24h/10-day reporting logs &amp; root-cause evidence</td><td>Timestamped occurrence register</td></tr>
            <tr><td class="td-strong">5. Communal Plant &amp; ACOP L8 Water</td><td>IGEM/UP/10, CP17 &amp; HSE ACOP L8 / HSG274</td><td>8-week plant audits, tank checks &amp; monthly sentinel temperatures</td><td>Zero-licence contractor upload + RAG board</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2 mt-32">
        <div class="card"><h3>Unlimited Freeholder &amp; RMC Portals</h3><p>Give every institutional BTR fund, freeholder, and Resident Management Company live read-only RAG access partitioned strictly by fund or building — at £0 extra licence cost.</p></div>
        <div class="card"><h3>Zero-Licence Subcontractor Ingestion</h3><p>Fire assessors, M&amp;E contractors, and water hygiene engineers upload signed PDFs directly via scoped magic links with automatic expiry tracking.</p></div>
        <div class="card"><h3>Offline Plant &amp; Riser Capture</h3><p>Building managers complete weekly fire alarm tests, dry riser checks, and plant room sweeps offline in basement levels.</p></div>
        <div class="card"><h3>Clean Asset Handovers</h3><p>When a building changes managing agent or trades between funds, export its complete Ed25519-sealed Golden Thread ZIP in one click.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="grid-2" style="align-items: center;">
        <div>
          <span class="eyebrow">One-Click BSR &amp; Insurer Archive</span>
          <h2>Pass 28-day BSR directions and annual insurer renewals without panic.</h2>
          <p class="mt-12">Every exported archive pairs structured statutory directories with an offline-verifiable Ed25519 manifest so underwriters and BSR inspectors can verify unaltered capture dates.</p>
          <div class="cta-row mt-24">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Inspect Live Gas/Plant Engine &rarr;</a>
            <a href="/security" class="btn btn-secondary btn-sm">Art. 9 PEEPs Security Controls</a>
          </div>
        </div>
        <pre class="code-block">{zip_tree}</pre>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head"><span class="eyebrow">Option 1 Portfolio Pricing (GBP)</span><h2>Flat estate bands — never pay £1/flat/month per single module.</h2></div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Estate Tier</th><th>Portfolio Scale</th><th>Implementation (40/40/20)</th><th>Monthly Fee</th><th>3-Year Total</th></tr></thead>
          <tbody>
            <tr><td class="td-strong">Estate Standard</td><td>Up to 1,000 units or 10 blocks</td><td class="td-strong">£9,500 (£3,800/£3,800/£1,900)</td><td class="td-strong">£1,195/mo</td><td class="td-strong">£52,520</td></tr>
            <tr class="tr-highlight"><td class="td-strong">Estate Portfolio (Recommended)</td><td>1,001–5,000 units or 11–25 blocks</td><td class="td-strong">£14,500 (£5,800/£5,800/£2,900)</td><td class="td-strong">£1,895/mo</td><td class="td-strong">£82,720</td></tr>
            <tr><td class="td-strong">Enterprise Custom</td><td>5,000+ units or 25+ blocks</td><td>Scoped</td><td>Custom SLA</td><td>Scoped</td></tr>
          </tbody>
        </table>
      </div>
      <div class="callout callout-green mt-24">
        <p><strong>Per-Flat Savings Benchmark:</strong> Single-discipline fire platforms priced at ~£1/flat/month (such as RiskBase360) cost <strong>£90,000 over 3 years</strong> for 2,500 flats for fire alone. ScutariLabs <strong>Estate Portfolio (£82,720 over 3 years)</strong> delivers Fire, Residential PEEPs, Communal Gas/Plant, ACOP L8 Water, and Golden Thread packs for less.</p>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section-subtle">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Block Management FAQs</span><h2>Five questions from BTR, PBSA &amp; managing agent directors.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>How does ScutariLabs handle special-category data in Residential PEEPs?</summary><div class="faq-body">PCFRAs and Residential PEEPs are stored with explicit UK GDPR Art. 9 resident consent timestamps, purpose-limited RBAC, and controlled Fire &amp; Rescue Authority export logs.</div></details>
        <details class="faq-item"><summary>Can we give separate read-only portals to different BTR institutional freeholders?</summary><div class="faq-body">Yes. Portfolio dashboards partition strictly by client fund, SPV, or RMC at £0 extra licence cost.</div></details>
        <details class="faq-item"><summary>Does the platform sync with property management systems like Qube, MRI, or Fixflo?</summary><div class="faq-body">Estate Standard includes webhook/Xero/Sage sync and Estate Portfolio includes two-way API/ERP/CAFM integration.</div></details>
        <details class="faq-item"><summary>What happens when we onboard or hand over a managed block?</summary><div class="faq-body">Assets import cleanly via CSV, and outgoing blocks export as a self-contained Ed25519-sealed Golden Thread ZIP archive.</div></details>
        <details class="faq-item"><summary>Are you accredited by the Building Safety Regulator (BSR)?</summary><div class="faq-body">No. ScutariLabs aligns workflows with published BSR guidance and Building Safety Act 2022 duties; legal accountability remains with the Principal Accountable Person and Accountable Persons.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/block-management", default_org="BTR / PBSA / Block Managing Agent")}
"""
    return render_page(
        title="BTR, PBSA & Block Management BSR Golden Thread | ScutariLabs",
        description="28-day BSR BAC packs, Residential PEEPs & BEEPs (in force 6 Apr 2026), s.156 written FRAs, and unlimited freeholder portals for UK block managing agents.",
        canonical_path="/industries/block-management",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )


def build_care_healthcare():
    mockup = """
      <div class="browser-frame" aria-label="Care Home and Healthcare Estates Dashboard preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">estates.yourcaregroup.co.uk/cqc/safe-environments</div>
          <span class="badge badge-green"><span class="badge-dot"></span>CQC Pack Ready</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi"><div class="mock-kpi-val">12 Homes</div><div class="mock-kpi-lbl">Multi-Site Estates RAG</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-alert);">1 TMV Alert</div><div class="mock-kpi-lbl">44.6°C Quarantined</div></div>
            <div class="mock-kpi"><div class="mock-kpi-val" style="color: var(--status-verified);">100%</div><div class="mock-kpi-lbl">HTM 04-01 Flushes Signed</div></div>
          </div>
          <div class="mock-row">
            <div><div class="mock-title">Meadowview Care Home · TMV D08 Scald Check (Room 19)</div><div class="mock-sub">44.6°C detected (&gt;44°C limit) · Outlet quarantined &amp; plumber dispatched</div></div>
            <span class="badge badge-amber">Quarantined</span>
          </div>
          <div class="mock-row mock-row-subtle">
            <div><div class="mock-title">Weekly Little-Used Outlet Flush · Wing B (8 Outlets)</div><div class="mock-sub">Maintenance Officer J. Morris · Offline sync 08:42 · Cannot be backfilled</div></div>
            <span class="badge badge-green">Signed</span>
          </div>
          <div class="seal-bar"><span><strong>CQC Safe Environments ZIP Ready</strong> · HTM 04-01, FRA, CP42 &amp; LOLER</span><span class="mono">Ed25519 Sealed</span></div>
        </div>
      </div>"""

    zip_tree = """cqc_safe_environments_pack_meadowview_2026-12.zip
├── ed25519_verification_manifest.json
├── 01_water_htm0401_shtm0401_and_tmv_d08/
├── 02_sleeping_risk_s156_fra_and_fire_drills/
├── 03_resident_peeps_consent_register/
├── 04_commercial_kitchen_cp42_and_boiler_plant/
└── 05_loler_hoists_and_puwer_equipment/"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Care Home Groups &amp; Private Healthcare Estates</span>
          <h1>Stop backfilled water logs and pass CQC Safe Environments inspections with cryptographic proof.</h1>
          <p class="lead">
            Purpose-built estates compliance for 5–25+ home care groups and private clinics. Enforce tamper-evident <strong>HTM 04-01 / emerging UK-wide SHTM 04-01</strong> water flushing and TMV D08 scald checks, sleeping-risk FRAs, resident PEEPs, CP42 kitchens, and LOLER hoist registers — at 49%–68% less than enterprise healthcare QMS suites.
          </p>
          <div class="cta-row">
            <a href="#scope" class="btn btn-primary btn-lg">Scope Care Estates Suite &rarr;</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Inspect Live Engine Demo</a>
          </div>
        </div>
        {mockup}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">CQC Safe Environments &amp; Healthcare Estates Matrix</span>
        <h2>Five critical physical-estate regimes unified across every home.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Estate Compliance Stream</th><th>UK Statutory &amp; Guidance Alignment</th><th>Field Capture &amp; Escalation</th><th>CQC Inspection Output</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">1. Water Safety &amp; TMV D08</td><td>HTM 04-01 / emerging UK-wide SHTM 04-01 &amp; HSE ACOP L8</td><td>Weekly little-used outlet flushing, sentinel temps, automatic TMV &gt;44°C scald quarantine alert</td><td>Unalterable Ed25519 water logbook</td></tr>
            <tr><td class="td-strong">2. Sleeping-Risk FRAs</td><td>Fire Safety Order 2005 (s.156) &amp; HTM 05-02</td><td>Full written FRAs, compartmentation &amp; fire-door checks, night-shift drill records</td><td>Site-by-site fire safety closure pack</td></tr>
            <tr><td class="td-strong">3. Resident PEEPs Register</td><td>Care home evacuation planning &amp; UK GDPR Art. 9</td><td>Mobility/evacuation dependency profiles linked to room numbers with restricted RBAC</td><td>Instant emergency grab-sheet &amp; audit trail</td></tr>
            <tr><td class="td-strong">4. Commercial Kitchen CP42 &amp; Boilers</td><td>GSIUR 1998, CP42 &amp; IGEM/UP/10</td><td>Commercial kitchen gas interlocks, canopy certs &amp; 8-week plant room checks</td><td>Signed PDF certificates via zero-licence upload</td></tr>
            <tr><td class="td-strong">5. LOLER Hoists &amp; PUWER</td><td>LOLER 1998 (6-monthly) &amp; PUWER 1998</td><td>Ceiling track/mobile hoist thorough examinations, sling inspections &amp; defect lockout</td><td>Asset-level compliance register per home</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2 mt-32">
        <div class="card"><h3>Stop Backfilled Paper Water Logs</h3><p>Every flush and temperature check captures immutable server/device timestamps sealed with Ed25519 — eliminating pre-inspection clipboard backfilling.</p></div>
        <div class="card"><h3>Instant TMV Scald-Risk Quarantine</h3><p>Any blended water reading outside TMV D08 safe thresholds triggers an immediate out-of-service quarantine alert to the Home Manager and Estates Director.</p></div>
        <div class="card"><h3>Simple Daily Checklists for Maintenance Staff</h3><p>Hands-on maintenance officers see a clear daily task list on mobile or tablet that works offline in every wing and boiler cupboard.</p></div>
        <div class="card"><h3>Free External Contractor Uploads</h3><p>LOLER inspectors, kitchen CP42 engineers, and fire assessors upload certificates via magic links at £0 licence fee.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="grid-2" style="align-items: center;">
        <div>
          <span class="eyebrow">One-Click CQC Inspection Bundle</span>
          <h2>Walk into unannounced CQC visits with every estate record sealed.</h2>
          <p class="mt-12">Export any individual care home&#39;s complete physical-safety evidence bundle — water, fire, resident PEEPs, gas, and LOLER — in under 30 seconds.</p>
          <div class="cta-row mt-24">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">See Live Gas/Plant Engine &rarr;</a>
            <a href="/security" class="btn btn-secondary btn-sm">UK GDPR Art. 9 Security Controls</a>
          </div>
        </div>
        <pre class="code-block">{zip_tree}</pre>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head"><span class="eyebrow">Option 1 Care Group Pricing (GBP)</span><h2>49%–68% lower 3-year cost than enterprise healthcare QMS platforms.</h2></div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Estate Tier</th><th>Care Group Scale</th><th>Implementation (40/40/20)</th><th>Monthly Fee</th><th>3-Year Total</th></tr></thead>
          <tbody>
            <tr><td class="td-strong">Estate Standard</td><td>Up to 10 care homes / clinics</td><td class="td-strong">£9,500 (£3,800/£3,800/£1,900)</td><td class="td-strong">£1,195/mo</td><td class="td-strong">£52,520</td></tr>
            <tr class="tr-highlight"><td class="td-strong">Estate Portfolio (Recommended)</td><td>11–25 care homes / clinics</td><td class="td-strong">£14,500 (£5,800/£5,800/£2,900)</td><td class="td-strong">£1,895/mo</td><td class="td-strong">£82,720</td></tr>
            <tr><td class="td-strong">Enterprise Custom</td><td>25+ care homes (Entra ID SSO &amp; custom SLA)</td><td>Scoped</td><td>Custom SLA</td><td>Scoped</td></tr>
          </tbody>
        </table>
      </div>
      <div class="callout callout-green mt-24">
        <p><strong>Verified Healthcare QMS Benchmark:</strong> Enterprise healthcare QMS suites such as Radar Healthcare typically cost <strong>~£54,000/yr (£162,000 over 3 years)</strong>. ScutariLabs delivers dedicated physical-estate compliance for <strong>£52,520–£82,720 over 3 years — saving 48.9%–67.6%</strong>.</p>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section-subtle">
    <div class="container-narrow">
      <div class="section-head"><span class="eyebrow">Care Estates FAQs</span><h2>Five questions from care group estates &amp; compliance directors.</h2></div>
      <div class="faq-list">
        <details class="faq-item"><summary>Does ScutariLabs replace our clinical eMAR or care-planning system (e.g. Person Centred Software or Nourish)?</summary><div class="faq-body">No. ScutariLabs complements your clinical care-planning and eMAR systems by owning physical-estate statutory compliance (water safety, TMV scald checks, sleeping-risk FRAs, PEEPs, CP42 kitchens, and LOLER hoists) cleanly in one dedicated system.</div></details>
        <details class="faq-item"><summary>How easy is daily flushing and TMV logging for hands-on care home maintenance staff?</summary><div class="faq-body">Very simple: maintenance officers open a clean daily checklist on a phone or tablet, record outlet temperatures in seconds (even offline), and any out-of-range reading flags automatically.</div></details>
        <details class="faq-item"><summary>Are we ready for the emerging UK-wide SHTM 04-01 water safety alignment?</summary><div class="faq-body">Yes. Flushing frequencies, sentinel temperature bounds, and escalation templates are configurable per site to match HTM 04-01 and emerging UK-wide SHTM 04-01 guidance.</div></details>
        <details class="faq-item"><summary>Can regional directors view compliance RAG scores across all homes simultaneously?</summary><div class="faq-body">Yes. Portfolio RAG dashboards give Operations Directors and Nominated Individuals live visibility across every home without waiting for monthly spreadsheets.</div></details>
        <details class="faq-item"><summary>Does ScutariLabs claim official CQC endorsement?</summary><div class="faq-body">No. Workflows align with published CQC Safe Environments expectations and UK statutory guidance; legal compliance remains with the registered provider and Nominated Individual.</div></details>
      </div>
    </div>
  </section>

  {render_scoping_form("/industries/care-healthcare", default_org="Care Home Group / Private Healthcare Estate")}
"""
    return render_page(
        title="Care Home & Healthcare Estates (CQC / HTM 04-01) | ScutariLabs",
        description="CQC Safe Environments, HTM 04-01 / SHTM 04-01 water safety & TMV D08 scald checks, sleeping-risk FRAs, resident PEEPs, CP42 kitchens, and LOLER hoists for UK care home groups.",
        canonical_path="/industries/care-healthcare",
        body_html=body,
        active_path="/industries",
        has_local_scope=True,
    )
