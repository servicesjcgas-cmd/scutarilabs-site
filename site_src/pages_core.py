from site_src.layout import (
    DEMO_SANDBOX_NOTE,
    DEMO_URL,
    FORM_ACTION,
    FORM_AJAX,
    SOFTWARE_OFFERS_SCHEMA,
    VAT_NOTE_HTML,
    render_page,
    render_scoping_form,
)

GAS_PORTAL_MOCKUP = """
      <div class="browser-frame" aria-label="Live Gas &amp; Plant Room Portal preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">portal.yourorganisation.co.uk/gas-plant</div>
          <span class="badge badge-green"><span class="badge-dot"></span>Ed25519 Verified</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi">
              <div class="mock-kpi-val">99.4%</div>
              <div class="mock-kpi-lbl">CP12 In-Date</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val">14 / 16</div>
              <div class="mock-kpi-lbl">AM/PM Dispatched</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val" style="color: var(--status-alert);">1 GIUSP</div>
              <div class="mock-kpi-lbl">ID Isolated</div>
            </div>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">CP12 Landlord Record · Flat 14B Oakridge</div>
              <div class="mock-sub">Offline sync 09:14 · Flue &amp; burner pressure passed</div>
            </div>
            <span class="badge badge-green">Signed PDF</span>
          </div>

          <div class="mock-row mock-row-subtle">
            <div>
              <div class="mock-title">GIUSP Notice (IGEM/G/11) · Boiler House North</div>
              <div class="mock-sub">Immediately Dangerous · Valve capped &amp; signed</div>
            </div>
            <span class="badge badge-amber">ID Logged</span>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">8-Week Plant Audit · Cascade Boilers 1–3</div>
              <div class="mock-sub">Ventilation, interlock &amp; CP17 check logged</div>
            </div>
            <span class="badge badge-blue">AM Dispatch</span>
          </div>

          <div class="seal-bar">
            <span><strong>Cryptographic Seal:</strong> Ed25519 + SHA-256</span>
            <span class="mono">sha256:9f4b…c82e</span>
          </div>
        </div>
      </div>"""


def build_home():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">ScutariLabs Studio</span>
          <h1>Compliance. Verified.</h1>
          <p class="lead">
            Offline field capture and cryptographically signed records for UK Gas Safety, Fire Risk Assessments, and statutory estate compliance.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Gas Demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Scope Your Rollout</a>
          </div>
          {DEMO_SANDBOX_NOTE}
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>Offline Field Capture</strong>
          <span>Works in basement plant rooms and concrete risers with deterministic sync.</span>
        </div>
        <div class="trust-item">
          <strong>Ed25519 Signed Proof</strong>
          <span>Every record and PDF is SHA-256 hashed and sealed at capture.</span>
        </div>
        <div class="trust-item">
          <strong>Single-Tenant Isolation</strong>
          <span>Dedicated UK/EEA database, custom domain, and zero outbound telemetry.</span>
        </div>
        <div class="trust-item">
          <strong>UK Registered Ltd</strong>
          <span>ScutariLabs Ltd (No. 17615840), London. Governed under English law.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Live Reference Build</span>
        <h2>Inspect the Gas &amp; Plant Room Portal in 60 seconds.</h2>
        <p>Test a live production workflow before committing to a rollout.</p>
      </div>
      <div class="grid-3">
        <div class="card">
          <span class="step-num">01</span>
          <h3>CP12 &amp; GIUSP Capture</h3>
          <p>Log domestic CP12s, IGEM/G/11 warning notices, and 8-week plant audits offline.</p>
        </div>
        <div class="card">
          <span class="step-num">02</span>
          <h3>AM/PM Dispatch</h3>
          <p>Schedule engineer runs, record no-access attempts, and track statutory renewals.</p>
        </div>
        <div class="card">
          <span class="step-num">03</span>
          <h3>Ed25519 Signed PDF</h3>
          <p>Export branded certificates sealed with verifiable cryptographic manifests.</p>
        </div>
      </div>
      <div class="cta-row mt-24">
        <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Open Live Sandbox &rarr;</a>
        <a href="/demo" class="btn btn-secondary">Read 60-Second Guide</a>
      </div>
      {DEMO_SANDBOX_NOTE}
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Core Focus</span>
        <h2>Built for UK Gas Safety, Fire Risk Assessments, and regulated estates.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Gas Safety &amp; Plant Rooms</h3>
          <p>Domestic CP12s, GIUSP ID/AR notices, 8-week boiler room audits, and commercial CP17/CP42 workflows.</p>
          <div class="card-footer"><a href="/industries/gas-heating">Explore Gas Safety &rarr;</a></div>
        </div>
        <div class="card">
          <h3>Fire Risk Assessments (FRA)</h3>
          <p>BSA s.156 written Type 1–4 FRAs (PAS 79-1/2), fire door checks, remedial close-out, and PEEPs.</p>
          <div class="card-footer"><a href="/industries/fire-risk-assessments">Explore Fire Risk Assessments &rarr;</a></div>
        </div>
        <div class="card">
          <h3>Housing Associations</h3>
          <p>Gas Safety, written FRAs, Awaab&#39;s Law Phase 2 SLA clocks, and BSA s.88 Golden Thread exports.</p>
          <div class="card-footer"><a href="/industries/housing-associations">Explore Housing Associations &rarr;</a></div>
        </div>
        <div class="card">
          <h3>BTR &amp; Block Management</h3>
          <p>Written s.156 FRAs, 28-day BSR BAC packs, Residential PEEPs, communal plant, and ACOP L8 water.</p>
          <div class="card-footer"><a href="/industries/block-management">Explore Block Management &rarr;</a></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Why Teams Standardise on ScutariLabs</span>
        <h2>Operational certainty over generic field tools.</h2>
      </div>
      <div class="grid-4">
        <div class="card">
          <h3>Offline</h3>
          <p>Capture readings, photos, and signatures in dead zones without losing drafts.</p>
        </div>
        <div class="card">
          <h3>Verified</h3>
          <p>Ed25519 cryptographic signing locks submission timestamps against silent backfilling.</p>
        </div>
        <div class="card">
          <h3>Simple</h3>
          <p>Fast mobile web forms with zero app-store friction and clean daily queues.</p>
        </div>
        <div class="card">
          <h3>Owned</h3>
          <p>Isolated single-tenant database, flat-band pricing, and full SQL/PDF exit exports.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Guided Rollout</span>
        <h2>Production handover in 4 weeks (up to 28 working days).</h2>
      </div>
      <div class="grid-3">
        <div class="card">
          <span class="step-num">WEEK 1</span>
          <h3>Scope &amp; Asset Intake</h3>
          <p>Workflow scope, CSV asset import, and custom domain provisioning.</p>
        </div>
        <div class="card">
          <span class="step-num">WEEKS 2–3</span>
          <h3>Configuration &amp; Field QA</h3>
          <p>Portal build, statutory templates, Ed25519 keys, and offline field testing.</p>
        </div>
        <div class="card">
          <span class="step-num">WEEK 4 · TO DAY 28</span>
          <h3>Onboarding &amp; Go-Live</h3>
          <p>Live team training, staging sign-off, and production launch.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Pricing Overview (GBP)</span>
        <h2>Clear commercial structure for contractors and UK estates.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">Banded Compliance SaaS</span>
          <h3 class="mt-12">From £459/month · £0 Setup</h3>
          <p class="mt-12">For Gas Contractors, FRA Consultancies, and in-house DLO teams. Includes 5 free internal office seats and unlimited read-only client portals.</p>
          <div class="card-footer"><a href="/pricing#banded-saas">View Banded SaaS Tiers &rarr;</a></div>
        </div>
        <div class="card card-featured">
          <span class="badge badge-green">Multi-Module Estate Suites</span>
          <h3 class="mt-12">From £10,950 Setup + £1,450/month</h3>
          <p class="mt-12">For Housing Associations and Block Managers unifying Gas, s.156 FRAs, Awaab&#39;s Law Phase 2, and ACOP L8 Water with unlimited subcontractor uploads.</p>
          <div class="card-footer"><a href="/pricing#estate-suites">View Estate Suite Tiers &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  {render_scoping_form("/")}
"""
    return render_page(
        title="ScutariLabs Studio | Compliance. Verified.",
        description="Compliance. Verified. Offline field capture and cryptographically signed records for UK Gas Safety, Fire Risk Assessments, and statutory estate compliance.",
        canonical_path="/",
        body_html=body,
        active_path="/",
        has_local_scope=True,
        extra_schemas=[SOFTWARE_OFFERS_SCHEMA],
    )


def build_engine():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Compliance Engine Architecture</span>
        <h1>Offline field capture and verifiable proof on one isolated platform.</h1>
        <p class="lead">
          Purpose-built for UK Gas Safety, Fire Risk Assessments (FRA), and statutory residential estates — combining offline queues, AM/PM dispatch, Ed25519 signing, and single-tenant PostgreSQL isolation.
        </p>
        <div class="cta-row">
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Gas Demo &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Scope Your Architecture</a>
        </div>
        {DEMO_SANDBOX_NOTE}
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>Offline-First Queue</strong>
          <span>Local browser capture with automatic sync and draft flush on submission.</span>
        </div>
        <div class="trust-item">
          <strong>Ed25519 + SHA-256</strong>
          <span>Cryptographic signing at point of submission with offline-verifiable manifests.</span>
        </div>
        <div class="trust-item">
          <strong>Single-Tenant DB</strong>
          <span>Dedicated London (<code>eu-west-2</code>) / EEA PostgreSQL with daily encrypted backups.</span>
        </div>
        <div class="trust-item">
          <strong>Zero Telemetry</strong>
          <span>No third-party trackers, ad pixels, or external font CDN requests.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">4-Layer Architecture</span>
        <h2>Clean separation between statutory workflows and core infrastructure.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Layer</th>
              <th>Responsibility</th>
              <th>Core Components</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">1. Statutory Blueprint Layer</td>
              <td>Structured UK regulatory capture</td>
              <td>Gas CP12/GIUSP/Plant, s.156/PAS 79 FRAs, Awaab&#39;s Law Phase 2, BSR BAC, PEEPs, ACOP L8</td>
            </tr>
            <tr>
              <td class="td-strong">2. Field &amp; Dispatch Layer</td>
              <td>Offline capture &amp; deadline tracking</td>
              <td>Local draft storage, photo/signature capture, AM/PM board, UK bank-holiday SLA clocks</td>
            </tr>
            <tr>
              <td class="td-strong">3. Cryptographic Proof Layer</td>
              <td>Tamper evidence &amp; audit exports</td>
              <td>Canonical JSON freeze, SHA-256 digests, Ed25519 signatures, one-click ZIP bundles</td>
            </tr>
            <tr>
              <td class="td-strong">4. Isolated Tenancy Layer</td>
              <td>Data sovereignty &amp; integrations</td>
              <td>Dedicated single-tenant PostgreSQL, white-label domain, magic-link portals, Xero/Sage/HMS sync</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="modules">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Statutory Modules</span>
        <h2>Inspect the four core compliance workflows.</h2>
      </div>

      <div data-tabs>
        <div class="tabs-nav" role="tablist" aria-label="Statutory compliance modules">
          <button class="tab-btn" type="button" role="tab" id="tab-gas" aria-controls="panel-gas" aria-selected="true" tabindex="0">1. Gas Safety &amp; Plant</button>
          <button class="tab-btn" type="button" role="tab" id="tab-fra" aria-controls="panel-fra" aria-selected="false" tabindex="-1">2. Fire Risk Assessments (FRA)</button>
          <button class="tab-btn" type="button" role="tab" id="tab-awaab" aria-controls="panel-awaab" aria-selected="false" tabindex="-1">3. Awaab&#39;s Law &amp; Housing</button>
          <button class="tab-btn" type="button" role="tab" id="tab-block" aria-controls="panel-block" aria-selected="false" tabindex="-1">4. BSR Golden Thread &amp; L8 Water</button>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-gas" aria-labelledby="tab-gas">
          <span class="badge badge-green">Live Production Reference Build</span>
          <h3 class="mt-12">Gas Safety &amp; Non-Domestic Plant Rooms</h3>
          <p class="mt-12">Domestic CP12 landlord records, IGEM/G/11 GIUSP ID/AR warning notices, 8-week non-domestic boiler room audits, commercial CP17/CP42 certificates, and timestamped no-access logs.</p>
          <div class="cta-row mt-16">
            <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas Safety Blueprint &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-fra" aria-labelledby="tab-fra" hidden>
          <span class="badge badge-blue">BSA s.156 · PAS 79-1/2</span>
          <h3 class="mt-12">Fire Risk Assessments (FRA) &amp; Fire Safety</h3>
          <p class="mt-12">Full written Type 1–4 FRAs structured around PAS 79-1/2 and BSA s.156, communal fire door and compartmentation checks, photographic remedial close-out chains, and Residential PEEPs/BEEPs tracking.</p>
          <div class="cta-row mt-16">
            <a href="/industries/fire-risk-assessments" class="btn btn-secondary btn-sm">FRA Blueprint &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-awaab" aria-labelledby="tab-awaab" hidden>
          <span class="badge badge-amber">In Force 30 November 2026</span>
          <h3 class="mt-12">Awaab&#39;s Law Phase 2 &amp; Social Housing Compliance</h3>
          <p class="mt-12">Automated 24-hour emergency calendar clocks, 10-working-day investigations, 3-working-day written tenant summaries, 5-working-day safety works, and no-access evidence trails alongside Gas, FRA, EICR, Water, and Asbestos registers.</p>
          <div class="cta-row mt-16">
            <a href="/industries/housing-associations" class="btn btn-secondary btn-sm">Housing Blueprint &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-block" aria-labelledby="tab-block" hidden>
          <span class="badge badge-blue">BSR 28-Day BAC · ACOP L8</span>
          <h3 class="mt-12">BSR Golden Thread, PEEPs &amp; ACOP L8 Water Hygiene</h3>
          <p class="mt-12">One-click 28-day Building Assessment Certificate (BAC) submission packs, Art. 9 consent-logged Residential PEEPs, Mandatory Occurrence Reporting, communal plant audits, and HSG274/ACOP L8 sentinel temperature logs.</p>
          <div class="cta-row mt-16">
            <a href="/industries/block-management" class="btn btn-secondary btn-sm">Block Management Blueprint &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Architecture Boundaries</span>
        <h2>Single-tenant ownership by default.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Enterprise Security &amp; Governance</h3>
          <p>Inspect our Ed25519 manifest format, London (<code>eu-west-2</code>) single-tenant controls, and UK GDPR DPA/DPIA brief.</p>
          <div class="card-footer"><a href="/security">Security &amp; Trust Center &rarr;</a></div>
        </div>
        <div class="card">
          <h3>Predictable Flat-Band Pricing</h3>
          <p>Deploy Banded Compliance SaaS from £459/month (£0 setup) or Multi-Module Estate Suites from £10,950 setup + £1,450/month.</p>
          <div class="card-footer"><a href="/pricing">View GBP Pricing &rarr;</a></div>
        </div>
      </div>
    </div>
  </section>

  {render_scoping_form("/engine")}
"""
    return render_page(
        title="Compliance Engine Architecture | ScutariLabs Studio",
        description="Offline field capture, AM/PM dispatch, Ed25519 cryptographic signing, and isolated single-tenant PostgreSQL for UK Gas Safety, Fire Risk Assessments, and estates.",
        canonical_path="/engine",
        body_html=body,
        active_path="/engine",
        has_local_scope=True,
    )


def build_pricing():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Pricing (UK GBP)</span>
        <h1>Predictable flat-band pricing built for ownership.</h1>
        <p class="lead">
          Two clear paths: <strong>£0-setup Banded Compliance SaaS</strong> for Gas Contractors, FRA Consultancies, and DLOs, or <strong>Multi-Module Estate Suites</strong> for UK duty-holders.
        </p>
        <div class="cta-row">
          <a href="#scope" class="btn btn-primary btn-lg">Book Scoping Call</a>
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Launch Live Gas Demo &rarr;</a>
        </div>
        {DEMO_SANDBOX_NOTE}
      </div>
    </div>
  </section>

  <section class="section" id="banded-saas">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Path 1 · Banded Compliance SaaS</span>
        <h2>Gas Contractors, FRA Consultancies &amp; In-House DLOs.</h2>
        <p>£0 upfront setup · 12-month initial term, 30-day rolling after. Includes 1 core statutory workflow (Gas Safety or Fire Risk Assessments), 5 free internal office seats, and unlimited free read-only external portals.</p>
      </div>

      <div class="grid-3">
        <div class="card">
          <span class="badge">Up to 10 Field Staff</span>
          <h3 class="mt-12">Core Team</h3>
          <div class="mt-12"><span class="price-amount">£459</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£0 setup · Yr 1: £5,508 · 3-Yr: £16,524</div>
          <ul class="check-list">
            <li>1 core workflow (Gas Safety or Fire Risk Assessments)</li>
            <li>White-label domain &amp; isolated single-tenant DB</li>
            <li>Offline mobile capture &amp; Ed25519 signed PDFs</li>
            <li>5 free internal office seats (£30/month extra seat)</li>
            <li>Unlimited free read-only client &amp; auditor portals</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Scope Core Team</a></div>
        </div>

        <div class="card card-featured">
          <span class="badge badge-blue">Most Popular · 11–15 Field Staff</span>
          <h3 class="mt-12">Growth Team</h3>
          <div class="mt-12"><span class="price-amount">£619</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£0 setup · Yr 1: £7,428 · 3-Yr: £22,284</div>
          <ul class="check-list">
            <li>Everything in Core Team, plus:</li>
            <li>AM/PM Dispatch Board &amp; engineer run scheduling</li>
            <li>Automated renewal alerts &amp; no-access packs</li>
            <li>5 free internal office seats (£30/month extra seat)</li>
            <li>Unlimited free read-only client &amp; auditor portals</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-primary btn-block">Scope Growth Team</a></div>
        </div>

        <div class="card">
          <span class="badge">16–20 Field Staff</span>
          <h3 class="mt-12">Scale Operations</h3>
          <div class="mt-12"><span class="price-amount">£769</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£0 setup · Yr 1: £9,228 · 3-Yr: £27,684</div>
          <ul class="check-list">
            <li>Everything in Growth Team, plus:</li>
            <li>Xero / Sage &amp; webhook integration sync</li>
            <li>Priority UK business-hours support SLA</li>
            <li>Quarterly statutory template tuning</li>
            <li>5 free internal office seats (£30/month extra seat)</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Scope Scale Operations</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section-subtle" id="estate-suites">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Path 2 · Multi-Module Estate Suites</span>
        <h2>Housing Associations, BTR/PBSA &amp; Block Managing Agents.</h2>
        <p>Unifying Gas Safety, s.156 Fire Risk Assessments, Awaab&#39;s Law Phase 2, and ACOP L8 Water Hygiene. Setup billed 40% / 40% / 20%; 12-month operating term, 30-day rolling after.</p>
      </div>

      <div class="grid-3">
        <div class="card">
          <span class="badge">Up to 1,000 Units / 10 Blocks</span>
          <h3 class="mt-12">Estate Standard</h3>
          <div class="mt-12"><span class="price-amount">£1,450</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£10,950 setup (£4,380 / £4,380 / £2,190)</div>
          <div class="price-meta">Yr 1: £28,350 · Yr 2+: £17,400/yr · 3-Yr: £63,150</div>
          <ul class="check-list">
            <li>2–3 unified statutory modules on isolated DB</li>
            <li>Unlimited free subcontractor certificate uploads</li>
            <li>Unlimited free board, freeholder &amp; RMC portals</li>
            <li>Webhook / Xero / Sage integration sync</li>
            <li>UK GDPR DPA &amp; DPIA Technical Input Brief</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Scope Estate Standard</a></div>
        </div>

        <div class="card card-featured">
          <span class="badge badge-blue">Recommended · 1,001–5,000 Units / 11–25 Blocks</span>
          <h3 class="mt-12">Estate Portfolio</h3>
          <div class="mt-12"><span class="price-amount">£1,895</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£14,500 setup (£5,800 / £5,800 / £2,900)</div>
          <div class="price-meta">Yr 1: £37,240 · Yr 2+: £22,740/yr · 3-Yr: £82,720</div>
          <ul class="check-list">
            <li>Full statutory stack (Gas, FRA, Awaab&#39;s, BAC/PEEPs, L8)</li>
            <li>Two-way HMS / CAFM / ERP integration sync</li>
            <li>Unlimited free subcontractor &amp; stakeholder portals</li>
            <li>One-click BSR Golden Thread &amp; RSH ZIP exports</li>
            <li>UK GDPR DPA &amp; DPIA Technical Input Brief</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-primary btn-block">Scope Estate Portfolio</a></div>
        </div>

        <div class="card">
          <span class="badge">5,000+ Units or 25+ Sites</span>
          <h3 class="mt-12">Enterprise Custom</h3>
          <div class="mt-12"><span class="price-amount">Scoped</span></div>
          <div class="price-meta">Tailored implementation &amp; SLA</div>
          <ul class="check-list">
            <li>Microsoft Entra ID / SAML SSO</li>
            <li>Multi-entity &amp; fund-level logical isolation</li>
            <li>Optional client-hosted UK AWS or Azure tenancy</li>
            <li>Custom statutory workflow &amp; ERP engineering</li>
            <li>Dedicated enterprise SLA &amp; MSA</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Request Enterprise Scope</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Included in Every Rollout</span>
        <h2>4 weeks (up to 28 working days) from kickoff to go-live.</h2>
      </div>
      <div class="grid-3">
        <div class="card">
          <span class="step-num">WEEK 1</span>
          <h3>Scope, CSV &amp; Domain</h3>
          <p>Workflow alignment, CSV property and asset import, and custom white-label domain setup.</p>
        </div>
        <div class="card">
          <span class="step-num">WEEKS 2–3</span>
          <h3>Portal Build &amp; Offline QA</h3>
          <p>Isolated single-tenant database provisioning, statutory templates, Ed25519 keys, and offline QA.</p>
        </div>
        <div class="card">
          <span class="step-num">WEEK 4 · TO DAY 28</span>
          <h3>Onboarding &amp; Go-Live</h3>
          <p>Live training for office and field staff, staging sign-off, and production handover.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">Commercial FAQs</span>
        <h2>Five key procurement questions.</h2>
      </div>
      <div class="faq-list">
        <details class="faq-item">
          <summary>How long does deployment take?</summary>
          <div class="faq-body">Standard rollouts complete within 4 weeks (up to 28 working days): Week 1 scope, CSV intake, and domain setup; Weeks 2–3 portal configuration and offline field QA; Week 4 (to Working Day 28) onboarding, staging sign-off, and go-live.</div>
        </details>
        <details class="faq-item">
          <summary>How are extra internal office seats and external portals handled?</summary>
          <div class="faq-body">Banded Compliance SaaS includes 5 free internal office seats, with additional internal office seats billed at £30/month each. External read-only portals for landlords, freeholders, RMCs, and auditors are unlimited and free across all tiers.</div>
        </details>
        <details class="faq-item">
          <summary>Do subcontractors pay licence fees on Estate Suites?</summary>
          <div class="faq-body">No. Both Estate Standard and Estate Portfolio include unlimited free subcontractor certificate upload portals via scoped magic links.</div>
        </details>
        <details class="faq-item">
          <summary>What happens if field headcount exceeds our current Banded SaaS tier?</summary>
          <div class="faq-body">Active field headcount above 10 steps automatically into Growth Team (£619/month) and above 15 into Scale Operations (£769/month) on the next billing cycle, with zero data migration or downtime.</div>
        </details>
        <details class="faq-item">
          <summary>What are the contract term and exit data portability guarantees?</summary>
          <div class="faq-body">Initial term is 12 months, rolling onto 30-day notice thereafter. Upon termination, you have a 30-day export window for complete SQL/JSON records, signed PDFs, and Ed25519 manifests, followed by certified permanent destruction.</div>
        </details>
      </div>
    </div>
  </section>

  {render_scoping_form("/pricing")}
"""
    return render_page(
        title="Pricing (UK GBP) | ScutariLabs Studio",
        description="GBP pricing for ScutariLabs Studio Compliance Engine: £0-setup Banded SaaS (£459–£769/month) and Multi-Module Estate Suites (£10,950 / £14,500 setup).",
        canonical_path="/pricing",
        body_html=body,
        active_path="/pricing",
        has_local_scope=True,
        extra_schemas=[SOFTWARE_OFFERS_SCHEMA],
    )


def build_demo():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Live Reference Sandbox</span>
          <h1>Test the Gas &amp; Plant Room Portal — ungated.</h1>
          <p class="lead">
            Inspect offline CP12 capture, IGEM/G/11 GIUSP notices, AM/PM dispatch, and Ed25519 signed PDFs directly in your browser.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Sandbox &rarr;</a>
            <a href="/pricing" class="btn btn-secondary btn-lg">View GBP Pricing</a>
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
        <span class="eyebrow">60-Second Walkthrough</span>
        <h2>Four workflows to verify inside the sandbox.</h2>
      </div>
      <div class="grid-4">
        <div class="card"><span class="step-num">01</span><h3>CP12 Capture</h3><p>Complete combustion checks, flue fields, and signatures with offline draft retention.</p></div>
        <div class="card"><span class="step-num">02</span><h3>GIUSP Notice</h3><p>Log an Immediately Dangerous or At Risk notice and inspect instant office alerting.</p></div>
        <div class="card"><span class="step-num">03</span><h3>AM/PM Dispatch</h3><p>Allocate engineer runs, track 8-week plant audits, and view renewal countdowns.</p></div>
        <div class="card"><span class="step-num">04</span><h3>Ed25519 PDF</h3><p>Generate a signed statutory PDF sealed with its SHA-256 and Ed25519 digest.</p></div>
      </div>
    </div>
  </section>

  {render_scoping_form("/demo", heading="Ready to Scope Your Portal?")}
"""
    return render_page(
        title="Live Gas & Plant Room Demo | ScutariLabs Studio",
        description="Ungated live sandbox of the ScutariLabs Gas & Non-Domestic Plant Room compliance portal: CP12 capture, GIUSP notices, AM/PM dispatch, and Ed25519 signed PDFs.",
        canonical_path="/demo",
        body_html=body,
        active_path="/demo",
        has_local_scope=True,
    )


def build_security():
    manifest_json = """{
  "schema": "scutari.verification.v1",
  "tenant_domain": "portal.yourorganisation.co.uk",
  "record_id": "cp12_2026_12_18_00492",
  "statutory_module": "uk_gas_cp12_giusp",
  "captured_at_utc": "2026-12-18T09:14:22Z",
  "synced_at_utc": "2026-12-18T09:19:07Z",
  "payload_sha256": "9f4b2c1a8d7e6053c2f8a1e4b30d9c8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3c82",
  "pdf_sha256": "4d1e8c7b6a5f4e3d2c1b0a9f8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c3b2a1f0e91",
  "signature_algorithm": "Ed25519",
  "public_key_id": "ed25519:tenant-key-2026-01",
  "signature_b64": "m3p8Q9kR5vW2xZ7nL4jH6fD1sA0cV8bN9mK2pQ5rT7wY1zX4cV6bN8mL0jH2fD=="
}"""

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Security &amp; Trust Center</span>
          <h1>Isolated tenancy, Ed25519 verification, and zero outbound telemetry.</h1>
          <p class="lead">
            Architectural transparency built for UK IT security reviews, DPO Data Protection Impact Assessments (DPIAs), and statutory evidence defence across Gas Safety, Fire Risk Assessments, Housing, and Block Management.
          </p>
          <div class="cta-row">
            <a href="#procurement-pack" class="btn btn-primary btn-lg">Request DPA &amp; DPIA Brief &darr;</a>
            <a href="#ed25519" class="btn btn-secondary btn-lg">Inspect Ed25519 Manifest</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-green"><span class="badge-dot"></span>Procurement Quick-Reference</span>
          <h3 class="mt-12">ScutariLabs Ltd</h3>
          <ul class="check-list">
            <li><strong>Company No.:</strong> 17615840 (England &amp; Wales)</li>
            <li><strong>Registered Office:</strong> 128 City Road, London, EC1V 2NX</li>
            <li><strong>UK GDPR Roles:</strong> Client = Data Controller · ScutariLabs Ltd = Data Processor</li>
            <li><strong>Cryptography:</strong> Ed25519 signing + SHA-256 payload &amp; PDF digests</li>
            <li><strong>Security Desk:</strong> <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="ed25519">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Ed25519 Audit Verification</span>
        <h2>Three-step cryptographic sealing at point of submission.</h2>
      </div>
      <div class="grid-3 mb-24">
        <div class="card"><span class="step-num">01 · FREEZE</span><h3>Canonical Payload Lock</h3><p>Submitted form fields, UTC timestamps, and photo hashes are canonicalised on record lock.</p></div>
        <div class="card"><span class="step-num">02 · SIGN</span><h3>SHA-256 &amp; Ed25519 Seal</h3><p>Both raw payload and generated PDF are SHA-256 hashed and signed with the tenant Ed25519 key.</p></div>
        <div class="card"><span class="step-num">03 · VERIFY</span><h3>Offline Manifest Audit</h3><p>Exported ZIP bundles include the JSON manifest and public key for independent offline verification.</p></div>
      </div>
      <h3 class="mb-16">Sample <span class="mono">ed25519_verification_manifest.json</span></h3>
      <pre class="code-block">{manifest_json}</pre>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Infrastructure &amp; Tenancy Control Matrix</span>
        <h2>Hardened single-tenant controls by default.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Control</th><th>Implementation</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Single-Tenant PostgreSQL</td><td>Dedicated database &amp; storage isolation per client in London (<code>eu-west-2</code>) / EEA.</td></tr>
            <tr><td class="td-strong">Transport &amp; Rest Encryption</td><td>TLS 1.3 with HSTS in transit; AES-256 encryption at rest across storage and daily backups.</td></tr>
            <tr><td class="td-strong">Least-Privilege RBAC</td><td>Scoped roles for Admins, Dispatchers, Field Staff, Read-Only Stakeholders, and Subcontractor Magic Links.</td></tr>
            <tr><td class="td-strong">Offline Draft Auto-Flush</td><td>Local offline drafts flush automatically from browser storage upon confirmed server sync.</td></tr>
            <tr><td class="td-strong">Zero Outbound Telemetry</td><td>Zero third-party analytics, ad pixels, session replay scripts, or external font CDNs.</td></tr>
            <tr><td class="td-strong">Backups &amp; Full Exit Export</td><td>Daily encrypted backups plus complete SQL, PDF, and Ed25519 manifest export at exit.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">High-Sensitivity Data Safeguards</span>
        <h2>Scoped controls for residential and statutory records.</h2>
      </div>
      <div class="grid-2">
        <div class="card"><h3>Awaab&#39;s Law Vulnerability Scoping</h3><p>Household health and vulnerability flags stay restricted to authorised housing officers while contractors receive only technical job instructions.</p></div>
        <div class="card"><h3>Residential PEEPs (Art. 9 Consent)</h3><p>Special-category evacuation profiles enforce explicit resident consent gates and audited Fire &amp; Rescue Authority share logs.</p></div>
        <div class="card"><h3>BSR Golden Thread &amp; s.156 Immutability</h3><p>Signed written FRAs, fire door checks, and 28-day BAC packs carry append-only histories and Ed25519 manifests.</p></div>
        <div class="card"><h3>Freeholder &amp; Fund Isolation</h3><p>Managing agents can partition read-only dashboards strictly by institutional freeholder, fund, or RMC with zero cross-client visibility.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Sub-Processors &amp; Candid Boundaries</span>
        <h2>Minimal sub-processor footprint with clear contractual commitments.</h2>
      </div>
      <div class="table-wrap mb-24">
        <table>
          <thead><tr><th>Sub-Processor</th><th>Role</th><th>Region &amp; Boundary</th></tr></thead>
          <tbody>
            <tr><td class="td-strong">Supabase (AWS)</td><td>Isolated single-tenant PostgreSQL &amp; object storage</td><td>London (<code>eu-west-2</code>) / EEA</td></tr>
            <tr><td class="td-strong">Cloudflare, Inc.</td><td>Edge TLS 1.3, Workers runtime, DNS &amp; DDoS mitigation</td><td>UK / Global Edge (transit only)</td></tr>
            <tr><td class="td-strong">Stripe / Monzo Business</td><td>Commercial invoicing &amp; B2B payment settlement</td><td>UK / EEA (billing metadata only)</td></tr>
          </tbody>
        </table>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Requestable Procurement Pack</h3>
          <ul class="check-list">
            <li>UK GDPR Article 28 Data Processing Agreement (DPA)</li>
            <li>DPIA Technical Input Brief (Awaab&#39;s Law &amp; Art. 9 PEEPs)</li>
            <li>Sub-processor schedule &amp; Ed25519 verification guide</li>
          </ul>
        </div>
        <div class="card">
          <h3>Candid Assurance Boundaries</h3>
          <p class="mt-12">We do not fabricate ISO 27001, SOC 2, or Cyber Essentials badges, and we never claim official government or regulator endorsement.</p>
          <ul class="check-list">
            <li><strong>Confirmed Breach Notification:</strong> Within 24 hours</li>
            <li><strong>Disclosure Acknowledgement:</strong> Within 24 business hours (<a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a>)</li>
            <li><strong>Exit Deletion:</strong> Certified permanent destruction within 30 calendar days</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="procurement-pack">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">IT &amp; DPO Desk</span>
        <h2>Request the UK GDPR DPA &amp; DPIA Technical Input Brief</h2>
        <p>Delivered within 1 UK business day for buyer IT and data-protection reviews.</p>
      </div>
      <div class="form-card">
        <form data-scutari-form data-ajax-endpoint="{FORM_AJAX}" action="{FORM_ACTION}" method="POST">
          <input type="hidden" name="source_page" value="[Procurement Pack: /security]">
          <input type="hidden" name="_subject" value="ScutariLabs Procurement Pack Request [Procurement Pack: /security]">
          <input type="hidden" name="_captcha" value="false">
          <div class="hp-field" aria-hidden="true">
            <label for="hp-security">Leave blank</label>
            <input type="text" id="hp-security" name="_honey" tabindex="-1" autocomplete="off">
          </div>
          <div class="form-grid">
            <div class="form-field">
              <label class="form-label" for="sec-name">Full name &amp; role</label>
              <input class="form-input" id="sec-name" name="name" type="text" autocomplete="name" required placeholder="e.g. David Patel — Head of IT / DPO">
            </div>
            <div class="form-field">
              <label class="form-label" for="sec-email">Work email</label>
              <input class="form-input" id="sec-email" name="email" type="email" autocomplete="email" required placeholder="dpo@organisation.co.uk">
            </div>
            <div class="form-field">
              <label class="form-label" for="sec-org">Organisation name</label>
              <input class="form-input" id="sec-org" name="organisation" type="text" autocomplete="organization" required placeholder="e.g. Pennine Housing Group">
            </div>
            <div class="form-field">
              <label class="form-label" for="sec-tier">Target tier</label>
              <select class="form-select" id="sec-tier" name="tier">
                <option value="Banded Compliance SaaS (£459–£769/month)">Banded Compliance SaaS (£459–£769/month)</option>
                <option value="Estate Standard (£10,950 + £1,450/month)">Estate Standard (£10,950 + £1,450/month)</option>
                <option value="Estate Portfolio (£14,500 + £1,895/month)">Estate Portfolio (£14,500 + £1,895/month)</option>
                <option value="Enterprise Custom (Client AWS/Azure / SSO)">Enterprise Custom (Client AWS/Azure / SSO)</option>
              </select>
            </div>
            <div class="form-field form-field-full">
              <label class="form-label" for="sec-notes">DPIA, SSO, or IT questionnaire notes</label>
              <textarea class="form-textarea" id="sec-notes" name="requirements" required placeholder="Outline any specific DPIA, Art. 9 PEEPs, or security questionnaire requirements."></textarea>
            </div>
          </div>
          <div class="cta-row">
            <button type="submit" class="btn btn-primary btn-lg">Request Procurement Pack &rarr;</button>
            <span class="text-muted">Security desk: <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></span>
          </div>
          <div class="form-status" data-form-status role="status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </section>
"""
    return render_page(
        title="Security & Trust Center | ScutariLabs Studio",
        description="Ed25519 audit verification, isolated single-tenant PostgreSQL in London (eu-west-2), zero outbound telemetry, and UK GDPR DPA/DPIA procurement pack.",
        canonical_path="/security",
        body_html=body,
        active_path="/security",
        has_local_scope=False,
    )


def build_labs():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Labs · Cryptographic &amp; Edge R&amp;D</span>
          <h1>Zero-cloud R&amp;D backing the Compliance Engine.</h1>
          <p class="lead">
            Our offline Ed25519 signing, local SQLCipher vaults, and zero-telemetry engineering discipline are proven in production across our commercial SDKs and Google Play apps.
          </p>
        </div>
        <div class="card card-featured">
          <span class="badge badge-blue">Looking for Compliance Software?</span>
          <h3 class="mt-12">ScutariLabs Studio Compliance Engine</h3>
          <p class="mt-12">Explore our flagship UK Gas Safety, Fire Risk Assessment, and residential estate compliance platform.</p>
          <div class="cta-row mt-16">
            <a href="/engine" class="btn btn-primary btn-sm">Compliance Engine &rarr;</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">Live Gas Demo</a>
          </div>
          {DEMO_SANDBOX_NOTE}
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="sdks">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Commercial B2B SDKs</span>
        <h2>Offline cryptography and on-device inference (GBP licensing).</h2>
        <p>Dual-licensed under GNU GPLv3 for open-source evaluation or flat annual GBP commercial agreements with offline Ed25519 licence keys.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">Flutter / Dart · Rust FFI Roadmap</span>
          <h3 class="mt-12">ScutariCore</h3>
          <p class="mt-12">SQLCipher encrypted local vaults, offline Ed25519 signature verification, Android ADPF thermal governing, and a Rust FFI post-quantum ML-DSA-65 roadmap.</p>
          <div class="card-footer"><a href="#sdk-inquiry">Enquire for GBP Licensing &rarr;</a></div>
        </div>
        <div class="card">
          <span class="badge badge-blue">LiteRT / TFLite · 100% On-Device</span>
          <h3 class="mt-12">Scutari Audio Core</h3>
          <p class="mt-12">Real-time on-device acoustic event classification in volatile rolling RAM buffers with zero disk persistence and zero cloud audio upload.</p>
          <div class="card-footer"><a href="#sdk-inquiry">Enquire for GBP Licensing &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section-subtle" id="apps">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Published Mobile Applications</span>
        <h2>Live zero-cloud apps on Google Play.</h2>
        <p>Both apps run 100% on-device with zero cloud servers and maintain standalone mobile privacy policies strictly isolated from our B2B portals.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-green"><span class="badge-dot"></span>Live on Google Play</span>
          <h3 class="mt-12">Travel Safe AI</h3>
          <p class="mt-12">Offline acoustic threat detection and stealth earbud alerts. Optional upgrade to <strong>Travel Safe AI Pro</strong> via Google Play Billing.</p>
          <div class="cta-row mt-16">
            <a href="https://play.google.com/store/apps/details?id=com.scutarilabs.travelsafeai" target="_blank" rel="noopener noreferrer" class="btn btn-dark btn-sm">Google Play &rarr;</a>
            <a href="/travel-safe-ai/privacy" class="btn btn-secondary btn-sm">Privacy Policy</a>
            <a href="/support" class="btn btn-secondary btn-sm">Support</a>
          </div>
        </div>
        <div class="card">
          <span class="badge badge-green"><span class="badge-dot"></span>Live on Google Play</span>
          <h3 class="mt-12">RoomClear</h3>
          <p class="mt-12">Guided 60-second room privacy sweep using local optical, magnetometer, and BLE analysis. Optional upgrade to <strong>RoomClear Pro</strong> (£1.99 7-day travel pass &amp; yearly Pro unlock).</p>
          <div class="cta-row mt-16">
            <a href="https://play.google.com/store/apps/details?id=com.scutarilabs.roomclear&amp;pcampaignid=web_share" target="_blank" rel="noopener noreferrer" class="btn btn-dark btn-sm">Google Play &rarr;</a>
            <a href="/roomclear/privacy" class="btn btn-secondary btn-sm">Privacy Policy</a>
            <a href="/support" class="btn btn-secondary btn-sm">Support</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="sdk-inquiry">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">Commercial SDK Desk (GBP)</span>
        <h2>Request ScutariCore or Scutari Audio Core Licensing</h2>
      </div>
      <div class="form-card">
        <form data-scutari-form data-ajax-endpoint="{FORM_AJAX}" action="{FORM_ACTION}" method="POST">
          <input type="hidden" name="source_page" value="[SDK Inquiry: /labs]">
          <input type="hidden" name="_subject" value="ScutariLabs SDK Licensing Enquiry [SDK Inquiry: /labs]">
          <input type="hidden" name="_captcha" value="false">
          <div class="hp-field" aria-hidden="true">
            <label for="hp-labs">Leave blank</label>
            <input type="text" id="hp-labs" name="_honey" tabindex="-1" autocomplete="off">
          </div>
          <div class="form-grid">
            <div class="form-field">
              <label class="form-label" for="sdk-name">Your name</label>
              <input class="form-input" id="sdk-name" name="name" type="text" autocomplete="name" required placeholder="Alex Turner">
            </div>
            <div class="form-field">
              <label class="form-label" for="sdk-email">Work email</label>
              <input class="form-input" id="sdk-email" name="email" type="email" autocomplete="email" required placeholder="alex@company.co.uk">
            </div>
            <div class="form-field form-field-full">
              <label class="form-label" for="sdk-module">SDK of interest</label>
              <select class="form-select" id="sdk-module" name="sdk_module">
                <option value="ScutariCore (Flutter/Dart, SQLCipher, Ed25519)">ScutariCore (Flutter/Dart, SQLCipher, Ed25519)</option>
                <option value="Scutari Audio Core (LiteRT On-Device Audio)">Scutari Audio Core (LiteRT On-Device Audio)</option>
                <option value="Both ScutariCore & Scutari Audio Core">Both ScutariCore &amp; Scutari Audio Core</option>
              </select>
            </div>
            <div class="form-field form-field-full">
              <label class="form-label" for="sdk-notes">Platform, bundle count &amp; timeline</label>
              <textarea class="form-textarea" id="sdk-notes" name="use_case" required placeholder="Outline target OS (Android/iOS/Flutter), production app bundle count, and evaluation goals."></textarea>
            </div>
          </div>
          <div class="cta-row">
            <button type="submit" class="btn btn-primary btn-block">Submit GBP SDK Licensing Enquiry &rarr;</button>
          </div>
          <div class="form-status" data-form-status role="status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </section>
"""
    return render_page(
        title="Labs | Cryptographic SDKs & Zero-Cloud R&D | ScutariLabs",
        description="Labs by ScutariLabs: ScutariCore and Scutari Audio Core commercial SDKs (GBP licensing) plus zero-cloud Google Play apps Travel Safe AI and RoomClear.",
        canonical_path="/labs",
        body_html=body,
        active_path="/labs",
        has_local_scope=False,
    )
