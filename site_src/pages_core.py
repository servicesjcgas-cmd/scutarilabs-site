from site_src.layout import (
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
          <div class="chrome-url">portal.yourorganisation.co.uk/dispatch/gas-plant</div>
          <span class="badge badge-green"><span class="badge-dot"></span>Ed25519 Live</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi">
              <div class="mock-kpi-val">99.4%</div>
              <div class="mock-kpi-lbl">CP12 Portfolio In-Date</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val">14 / 16</div>
              <div class="mock-kpi-lbl">AM/PM Slots Dispatched</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val" style="color: var(--status-alert);">1 GIUSP</div>
              <div class="mock-kpi-lbl">ID Notice Isolated</div>
            </div>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">CP12 Landlord Safety Record · Flat 14B Oakridge</div>
              <div class="mock-sub">Eng #04 (Offline sync 09:14) · Flue &amp; burner pressure passed</div>
            </div>
            <span class="badge badge-green">Signed PDF</span>
          </div>

          <div class="mock-row mock-row-subtle">
            <div>
              <div class="mock-title">GIUSP Warning Notice (IGEM/G/11) · Boiler House North</div>
              <div class="mock-sub">Immediately Dangerous (ID) · Valve capped · Tenant counter-signed</div>
            </div>
            <span class="badge badge-amber">ID Logged</span>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">8-Week Non-Domestic Plant Audit · Cascade Boilers 1–3</div>
              <div class="mock-sub">Ventilation, interlock &amp; CP17 check · Next due 22 Jan 2027</div>
            </div>
            <span class="badge badge-blue">AM Dispatch</span>
          </div>

          <div class="seal-bar">
            <span><strong>Cryptographic Seal:</strong> Ed25519 + SHA-256 Verified</span>
            <span class="mono">sha256:9f4b…c82e</span>
          </div>
        </div>
      </div>"""


COMPETITOR_MONTHLY_TABLE = """
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Team Configuration</th>
              <th>ScutariLabs Option 1</th>
              <th>Tradify Plus (£44/u)</th>
              <th>Joblogic Std (£49/u)</th>
              <th>Commusoft Entry (£59/u)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">10 Eng + 2 Office (12 seats)</td>
              <td class="td-strong">Core Team · £399/mo</td>
              <td>£528/mo <span class="td-save">(Save £129/mo · 24.4%)</span></td>
              <td>£588/mo <span class="td-save">(Save £189/mo · 32.1%)</span></td>
              <td>£708/mo <span class="td-save">(Save £309/mo · 43.6%)</span></td>
            </tr>
            <tr>
              <td class="td-strong">10 Eng + 5 Office (15 seats)</td>
              <td class="td-strong">Core Team · £399/mo</td>
              <td>£660/mo <span class="td-save">(Save £261/mo · 39.5%)</span></td>
              <td>£735/mo <span class="td-save">(Save £336/mo · 45.7%)</span></td>
              <td>£885/mo <span class="td-save">(Save £486/mo · 54.9%)</span></td>
            </tr>
            <tr class="tr-highlight">
              <td class="td-strong">15 Eng + 3 Office (18 seats)</td>
              <td class="td-strong">Growth Team · £499/mo</td>
              <td>£792/mo <span class="td-save">(Save £293/mo · 37.0%)</span></td>
              <td>£882/mo <span class="td-save">(Save £383/mo · 43.4%)</span></td>
              <td>£1,062/mo <span class="td-save">(Save £563/mo · 53.0%)</span></td>
            </tr>
            <tr>
              <td class="td-strong">16 Eng + 4 Office (20 seats)</td>
              <td class="td-strong">Scale Ops · £649/mo</td>
              <td>£880/mo <span class="td-save">(Save £231/mo · 26.2%)</span></td>
              <td>£980/mo <span class="td-save">(Save £331/mo · 33.8%)</span></td>
              <td>£1,180/mo <span class="td-save">(Save £531/mo · 45.0%)</span></td>
            </tr>
            <tr>
              <td class="td-strong">20 Eng + 5 Office (25 seats)</td>
              <td class="td-strong">Scale Ops · £649/mo</td>
              <td>£1,100/mo <span class="td-save">(Save £451/mo · 41.0%)</span></td>
              <td>£1,225/mo <span class="td-save">(Save £576/mo · 47.0%)</span></td>
              <td>£1,475/mo <span class="td-save">(Save £826/mo · 56.0%)</span></td>
            </tr>
          </tbody>
        </table>
      </div>"""

COMPETITOR_3YR_TABLE = """
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Team Configuration</th>
              <th>ScutariLabs 3-Year Total</th>
              <th>Tradify Plus 3-Year</th>
              <th>Joblogic Std 3-Year</th>
              <th>Commusoft Entry 3-Year</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">10 Eng + 2 Office (12 seats)</td>
              <td class="td-strong">£14,364 (£0 setup)</td>
              <td>£19,008 <span class="td-save">(Save £4,644 · 24.4%)</span></td>
              <td>£21,168 <span class="td-save">(Save £6,804 · 32.1%)</span></td>
              <td>£25,488 <span class="td-save">(Save £11,124 · 43.6%)</span></td>
            </tr>
            <tr>
              <td class="td-strong">10 Eng + 5 Office (15 seats)</td>
              <td class="td-strong">£14,364 (£0 setup)</td>
              <td>£23,760 <span class="td-save">(Save £9,396 · 39.5%)</span></td>
              <td>£26,460 <span class="td-save">(Save £12,096 · 45.7%)</span></td>
              <td>£31,860 <span class="td-save">(Save £17,496 · 54.9%)</span></td>
            </tr>
            <tr class="tr-highlight">
              <td class="td-strong">15 Eng + 3 Office (18 seats)</td>
              <td class="td-strong">£17,964 (£0 setup)</td>
              <td>£28,512 <span class="td-save">(Save £10,548 · 37.0%)</span></td>
              <td>£31,752 <span class="td-save">(Save £13,788 · 43.4%)</span></td>
              <td>£38,232 <span class="td-save">(Save £20,268 · 53.0%)</span></td>
            </tr>
            <tr>
              <td class="td-strong">16 Eng + 4 Office (20 seats)</td>
              <td class="td-strong">£23,364 (£0 setup)</td>
              <td>£31,680 <span class="td-save">(Save £8,316 · 26.2%)</span></td>
              <td>£35,280 <span class="td-save">(Save £11,916 · 33.8%)</span></td>
              <td>£42,480 <span class="td-save">(Save £19,116 · 45.0%)</span></td>
            </tr>
            <tr>
              <td class="td-strong">20 Eng + 5 Office (25 seats)</td>
              <td class="td-strong">£23,364 (£0 setup)</td>
              <td>£39,600 <span class="td-save">(Save £16,236 · 41.0%)</span></td>
              <td>£44,100 <span class="td-save">(Save £20,736 · 47.0%)</span></td>
              <td>£53,100 <span class="td-save">(Save £29,736 · 56.0%)</span></td>
            </tr>
          </tbody>
        </table>
      </div>"""


def build_home():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">ScutariLabs Studio Compliance Engine</span>
          <h1>Tamper-evident compliance infrastructure for UK estates and regulated operations.</h1>
          <p class="lead">
            Offline-resilient field capture, AM/PM dispatch, Ed25519 cryptographic signing, and isolated single-tenant databases — proven live in our Gas &amp; Plant Room reference portal and modularised for Housing Associations, Martyn&#39;s Law estates, BTR/PBSA blocks, and Care Groups.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Gas Portal Demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Scope Your Estate Blueprint</a>
          </div>
          <p class="text-muted mt-12">Ungated live demo — test CP12 capture, GIUSP notices, AM/PM dispatch, and signed PDFs in 60 seconds.</p>
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>UK Registered Ltd (No. 17615840)</strong>
          <span>ScutariLabs Ltd, 128 City Road, London, EC1V 2NX. Governed under English law.</span>
        </div>
        <div class="trust-item">
          <strong>Ed25519 Cryptographic Proof</strong>
          <span>Every statutory certificate and evidence bundle is SHA-256 hashed and signed at capture.</span>
        </div>
        <div class="trust-item">
          <strong>Offline-Resilient Capture</strong>
          <span>Built for basement plant rooms, risers, and low-signal estates with deterministic queue sync.</span>
        </div>
        <div class="trust-item">
          <strong>Dedicated Data Sovereignty</strong>
          <span>Isolated single-tenant database, white-label domain, and zero outbound third-party telemetry.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Live Reference Build Spotlight</span>
        <h2>Inspect the live Gas &amp; Non-Domestic Plant Room Portal in 60 seconds.</h2>
        <p>No sales gate or credit card required. Walk through a working production build before scoping your own statutory workflows.</p>
      </div>
      <div class="grid-3">
        <div class="card">
          <span class="step-num">STEP 01</span>
          <h3>Capture CP12 &amp; GIUSP Records</h3>
          <p>Log domestic CP12 landlord gas safety checks, IGEM/G/11 Immediately Dangerous (ID) or At Risk (AR) warning notices, and 8-week non-domestic plant room audits with mandatory photo and pressure validation.</p>
        </div>
        <div class="card">
          <span class="step-num">STEP 02</span>
          <h3>Run the AM/PM Dispatch Board</h3>
          <p>Assign jobs across engineers, track no-access attempts with timestamped evidence, and trigger automated 60/30/14-day certificate renewal alerts before compliance lapses.</p>
        </div>
        <div class="card">
          <span class="step-num">STEP 03</span>
          <h3>Verify the Ed25519 Signed PDF</h3>
          <p>Export a branded statutory PDF sealed with a cryptographic Ed25519 signature and verification manifest — giving insurers, freeholders, and regulators independent tamper evidence.</p>
        </div>
      </div>
      <div class="callout callout-blue mt-24">
        <h4>One Modular Engine Across Five UK Statutory Regimes</h4>
        <p>The exact same offline capture queue, AM/PM dispatch engine, cryptographic signing pipeline, and isolated single-tenant database powering our live Gas Portal also powers <strong>Fire Risk Assessments (PAS 79 / s.156)</strong>, <strong>Water Hygiene (ACOP L8 / HTM 04-01)</strong>, <strong>Awaab&#39;s Law Phase 2 SLAs</strong>, and <strong>Martyn&#39;s Law Multi-Site Estates</strong>.</p>
        <div class="cta-row mt-16">
          <a href="/demo" class="btn btn-primary btn-sm">Read the 60-Second Demo Guide</a>
          <a href="/engine" class="btn btn-secondary btn-sm">Explore Engine Architecture &rarr;</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Track B UK Statutory Duty-Holders</span>
        <h2>Purpose-built blueprints for high-accountability UK estates.</h2>
        <p>Replace fragmented spreadsheets and £35k–£54k/yr legacy compliance silos with a unified, isolated estate suite configured around published UK statutory guidance.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <div class="mb-16"><span class="badge badge-amber">In Force 30 Nov 2026</span></div>
          <h3>Housing Associations &amp; Social Landlords</h3>
          <p>Enforce Awaab&#39;s Law Phase 2 statutory clocks (24-hour emergency, 10-working-day investigation, 3-day written tenant summary) alongside Big Six compliance and Building Safety Act s.88 Golden Thread exports.</p>
          <div class="card-footer">
            <a href="/industries/housing-associations" class="btn btn-secondary btn-sm">View Housing Blueprint &rarr;</a>
          </div>
        </div>
        <div class="card">
          <div class="mb-16"><span class="badge badge-blue">SIA s.12 Guidance Live · Spring 2027</span></div>
          <h3>Martyn&#39;s Law Multi-Site Estates</h3>
          <p>Manage Enhanced Tier (800+) and Standard Tier (200–799) venues under one named Senior Individual governance register — with Security of Information controls and 72-hour SIA inspection packs.</p>
          <div class="card-footer">
            <a href="/industries/martyns-law" class="btn btn-secondary btn-sm">View Martyn&#39;s Law Blueprint &rarr;</a>
          </div>
        </div>
        <div class="card">
          <div class="mb-16"><span class="badge badge-blue">BSR 28-Day BAC &amp; PEEPs Live</span></div>
          <h3>BTR, PBSA &amp; Block Managing Agents</h3>
          <p>Maintain one-click 28-day Building Assessment Certificate (BAC) packs, Residential PEEPs &amp; BEEPs consent registers (in force 6 April 2026), s.156 written FRAs, and unlimited freeholder/RMC portals.</p>
          <div class="card-footer">
            <a href="/industries/block-management" class="btn btn-secondary btn-sm">View Block Management Blueprint &rarr;</a>
          </div>
        </div>
        <div class="card">
          <div class="mb-16"><span class="badge badge-green">CQC Safe Environments &amp; HTM 04-01</span></div>
          <h3>Care Home Groups &amp; Private Healthcare</h3>
          <p>Eliminate backfilled water logs with tamper-evident HTM 04-01 / SHTM 04-01 flushing and TMV D08 scald checks, sleeping-risk FRAs, resident PEEPs, CP42 kitchens, and LOLER hoist registers.</p>
          <div class="card-footer">
            <a href="/industries/care-healthcare" class="btn btn-secondary btn-sm">View Care &amp; Healthcare Blueprint &rarr;</a>
          </div>
        </div>
      </div>
      <div class="callout mt-24">
        <p><strong>Running a 10–20 engineer Gas, Commercial Heating, FRA, or Water Hygiene contractor?</strong> Start immediately with £0 setup on our flagship <a href="/industries/gas-heating">Gas &amp; Commercial Heating Banded SaaS &rarr;</a></p>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Modular Architecture Stack</span>
        <h2>Four statutory modules over one cryptographically verified foundation.</h2>
        <p>Deploy a single regulated workflow in 2 weeks, then activate additional statutory modules on the same database without migrating data.</p>
      </div>
      <div class="grid-4">
        <div class="card">
          <h3>Gas &amp; Plant Rooms</h3>
          <p>CP12, IGEM/G/11 GIUSP ID/AR notices, 8-week non-domestic plant room audits, CP17 &amp; CP42 commercial certificates.</p>
        </div>
        <div class="card">
          <h3>Fire Risk Assessments</h3>
          <p>PAS 79 &amp; s.156 full written FRAs, remedial action SLAs, compartmentation photos, and Residential PEEPs / BEEPs.</p>
        </div>
        <div class="card">
          <h3>Water Hygiene</h3>
          <p>HSE ACOP L8 / HSG274 sentinel temperatures, HTM 04-01 / SHTM 04-01 flushing schedules, and TMV D08 scald checks.</p>
        </div>
        <div class="card">
          <h3>Martyn&#39;s &amp; Awaab&#39;s SLAs</h3>
          <p>Awaab&#39;s Law Phase 2 statutory clocks, no-access evidence trails, and Enhanced/Standard Martyn&#39;s Law venue registers.</p>
        </div>
      </div>
      <div class="foundation-bar">
        <strong>Shared Compliance Engine Foundation</strong>
        <div class="foundation-pills">
          <span>Offline Capture Queue</span>
          <span>AM/PM Dispatch</span>
          <span>Ed25519 Signing</span>
          <span>Isolated Single-Tenant DB</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Commercial Advantage</span>
        <h2>Why UK contractors and duty-holders leave per-seat SaaS behind.</h2>
        <p>Per-user field software penalises you every time you add an office coordinator, compliance administrator, or read-only client portal.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Operational Dimension</th>
              <th>Spreadsheets &amp; Shared Drives</th>
              <th>Commercial Per-Seat SaaS (Tradify / Joblogic / Commusoft)</th>
              <th>ScutariLabs Studio Compliance Engine</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">Pricing Model</td>
              <td>Hidden admin cost; manual chasing</td>
              <td>£44–£59/user/month charged on every field &amp; office seat</td>
              <td class="td-strong">Banded team fee (£399–£649/mo) + 5 free office seats</td>
            </tr>
            <tr>
              <td class="td-strong">External Stakeholder Access</td>
              <td>Manual PDF emailing &amp; ZIP assembly</td>
              <td>Restricted or extra paid licences per partner</td>
              <td class="td-strong">Unlimited free read-only landlord, freeholder, RMC &amp; auditor portals</td>
            </tr>
            <tr>
              <td class="td-strong">Evidential Integrity</td>
              <td>Editable cells; backfilling risk</td>
              <td>Mutable cloud logs without cryptographic sealing</td>
              <td class="td-strong">Ed25519 cryptographic signing + SHA-256 verification manifests</td>
            </tr>
            <tr>
              <td class="td-strong">Database Isolation</td>
              <td>Uncontrolled file copies</td>
              <td>Shared multi-tenant SaaS database</td>
              <td class="td-strong">Isolated single-tenant database &amp; white-label domain</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="callout callout-green mt-24">
        <h4>Option 1 Verified 3-Year Savings Benchmark (16 Engineers + 4 Office Staff = 20 Seats)</h4>
        <p>On ScutariLabs <strong>Scale Operations (£649/mo · £23,364 over 3 years, £0 setup)</strong>, a 20-seat commercial team saves <strong>£8,316 (26.2%)</strong> vs Tradify Plus (£31,680), <strong>£11,916 (33.8%)</strong> vs Joblogic Standard (£35,280), and <strong>£19,116 (45.0%)</strong> vs Commusoft Entry (£42,480) — with zero per-seat admin tax.</p>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">4-Week Deployment Timeline</span>
        <h2>From statutory audit to live white-label handover in four weeks.</h2>
        <p>Structured, milestone-driven rollout with zero multi-month ERP drag.</p>
      </div>
      <div class="grid-3">
        <div class="card">
          <span class="step-num">STEP 01 · WEEK 1</span>
          <h3>Statutory Workflow Audit</h3>
          <p>We map your existing certificates, SLA clocks, asset registers, and regulator reporting formats, locking the exact module scope and UK GDPR DPA documentation.</p>
        </div>
        <div class="card">
          <span class="step-num">STEP 02 · WEEKS 2–3</span>
          <h3>White-Label Build &amp; CSV Import</h3>
          <p>We provision your isolated single-tenant database on <code>portal.yourorganisation.co.uk</code>, import existing site/asset CSVs, and configure Ed25519 signing keys and dispatch queues.</p>
        </div>
        <div class="card">
          <span class="step-num">STEP 03 · WEEK 4</span>
          <h3>Handover &amp; Expansion</h3>
          <p>Live onboarding for field staff and office coordinators, read-only stakeholder portal activation, and clear roadmap to add additional Track B statutory modules as needed.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Option 1 Commercial Pricing (GBP)</span>
        <h2>Transparent pricing for contractors and multi-site UK estates.</h2>
        <p>Zero hidden setup surprises, zero per-seat office tax, and unlimited free read-only stakeholder portals.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">Path 1 · Regulated Contractors</span>
          <h3 class="mt-12">Banded Compliance SaaS</h3>
          <p class="mt-12"><strong>£0 upfront setup</strong> · 12-month term, 30-day rolling after. Includes white-label domain, isolated database, CSV import, offline capture, Ed25519 signing, and <strong>5 free internal office seats</strong> (£25/mo extra seat).</p>
          <ul class="check-list">
            <li><strong>Core Team (up to 10 field staff):</strong> £399/mo (£4,788 Yr 1 · £14,364 3-Yr)</li>
            <li><strong>Growth Team (11–15 field staff):</strong> £499/mo (£5,988 Yr 1 · £17,964 3-Yr)</li>
            <li><strong>Scale Operations (16–20 field staff):</strong> £649/mo (£7,788 Yr 1 · £23,364 3-Yr)</li>
          </ul>
          <div class="card-footer">
            <a href="/pricing#banded-saas" class="btn btn-primary btn-sm">Compare Banded SaaS &amp; Calculator &rarr;</a>
          </div>
        </div>
        <div class="card card-featured">
          <span class="badge badge-green">Path 2 · Track B UK Duty-Holders</span>
          <h3 class="mt-12">Multi-Module Estate Suites</h3>
          <p class="mt-12">Milestone setup (40% kickoff / 40% build / 20% handover) + monthly operating fee. Includes <strong>unlimited free subcontractor certificate uploads</strong>, unlimited stakeholder portals, and UK GDPR DPA/DPIA pack.</p>
          <ul class="check-list">
            <li><strong>Estate Standard (up to 1,000 units / 10 sites):</strong> £9,500 setup + £1,195/mo (£52,520 3-Yr)</li>
            <li><strong>Estate Portfolio (1,001–5,000 units / 11–25 sites):</strong> £14,500 setup + £1,895/mo (£82,720 3-Yr)</li>
            <li><strong>Enterprise Custom (5,000+ units / 25+ sites):</strong> Scoped SSO, multi-entity &amp; custom SLA</li>
          </ul>
          <div class="card-footer">
            <a href="/pricing#estate-suites" class="btn btn-primary btn-sm">Explore Estate Suite Pricing &rarr;</a>
          </div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section-subtle section-compact">
    <div class="container">
      <div class="grid-2">
        <div class="card">
          <span class="eyebrow">Enterprise Assurance</span>
          <h3>Security &amp; Trust Center</h3>
          <p>Inspect our Ed25519 verification manifest schema, UK GDPR sub-processor register, zero-outbound-telemetry guarantees, and request our Track B DPIA procurement pack.</p>
          <div class="card-footer">
            <a href="/security" class="btn btn-secondary btn-sm">Visit Security &amp; Trust Center &rarr;</a>
          </div>
        </div>
        <div class="card">
          <span class="eyebrow">Cryptographic &amp; Edge R&amp;D Pedigree</span>
          <h3>ScutariLabs Labs</h3>
          <p>Our Compliance Engine inherits its offline cryptography and zero-cloud discipline from our published R&amp;D: <strong>ScutariCore</strong>, <strong>Scutari Audio Core</strong>, <strong>Travel Safe AI</strong>, and <strong>RoomClear</strong>.</p>
          <div class="card-footer">
            <a href="/labs" class="btn btn-secondary btn-sm">Explore ScutariLabs Labs &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  {render_scoping_form("/")}
"""
    return render_page(
        title="ScutariLabs Studio | UK Tamper-Evident Compliance Engine",
        description="Tamper-evident UK statutory compliance infrastructure: offline field capture, AM/PM dispatch, Ed25519 cryptographic signing, and isolated single-tenant databases. Live Gas Portal demo.",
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
        <h1>Engineered for offline plant rooms, statutory deadlines, and cryptographic audit defence.</h1>
        <p class="lead">
          ScutariLabs Studio Compliance Engine separates statutory workflow logic from a hardened core built on offline-resilient capture, deterministic AM/PM dispatch, Ed25519 document sealing, and isolated single-tenant databases.
        </p>
        <div class="cta-row">
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Test Live Gas Engine Demo &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Scope Your Architecture</a>
        </div>
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>Offline-First Sync</strong>
          <span>Indexed local queue with deterministic conflict resolution when signal returns.</span>
        </div>
        <div class="trust-item">
          <strong>Ed25519 + SHA-256</strong>
          <span>Asymmetric signing at point of record lock with verifiable JSON manifests.</span>
        </div>
        <div class="trust-item">
          <strong>Single-Tenant DB</strong>
          <span>Dedicated Postgres isolation in UK/EEA regions with daily encrypted backups.</span>
        </div>
        <div class="trust-item">
          <strong>Zero Telemetry</strong>
          <span>No third-party trackers, ad pixels, or opaque behavioural analytics scripts.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">4-Layer Reference Architecture</span>
        <h2>Clean separation between statutory rules and cryptographic infrastructure.</h2>
        <p>Every deployment runs the same battle-tested core while configuring statutory forms, SLA clocks, and portal roles per organisation.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Layer</th>
              <th>Responsibility</th>
              <th>Key Components</th>
              <th>Audit &amp; Operational Outcome</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">1. Statutory Blueprint Layer</td>
              <td>UK legislation &amp; guidance workflows</td>
              <td>CP12/GIUSP, PAS 79 / s.156 FRA, ACOP L8 / HTM 04-01, Awaab&#39;s Law Phase 2, Martyn&#39;s Law</td>
              <td>Structured validation aligned to published UK statutory guidance</td>
            </tr>
            <tr>
              <td class="td-strong">2. Field Capture &amp; Dispatch Engine</td>
              <td>Offline capture, scheduling &amp; SLA escalation</td>
              <td>Local queue storage, photo/signature capture, AM/PM board, UK bank-holiday-aware working-day clocks</td>
              <td>Zero lost basement records; automated deadline escalation</td>
            </tr>
            <tr>
              <td class="td-strong">3. Cryptographic Trust &amp; Output Layer</td>
              <td>Tamper evidence &amp; regulator packaging</td>
              <td>SHA-256 payload hashing, Ed25519 signatures, branded PDF generator, one-click ZIP audit bundles</td>
              <td>Independently verifiable records that prevent silent backfilling</td>
            </tr>
            <tr>
              <td class="td-strong">4. Isolated Tenancy &amp; Integration Layer</td>
              <td>Data sovereignty &amp; external sync</td>
              <td>Dedicated single-tenant DB, white-label domain, zero-licence subcontractor portals, Xero/Sage/HMS webhooks</td>
              <td>Clean IT/DPO sign-off and instant exit portability</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Four Architectural Pillars</span>
        <h2>Operational resilience built for real UK field teams and estates.</h2>
      </div>

      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">Pillar 01</span>
          <h3 class="mt-12">Offline-Resilient Field Capture</h3>
          <p class="mt-12">Plant rooms, basement risers, concrete stairwells, and rural care homes routinely drop 4G/5G connectivity. Field forms, appliance tables, temperature logs, and timestamped photographs cache locally and synchronise deterministically once connectivity resumes — preserving original capture timestamps rather than upload times.</p>
        </div>
        <div class="card">
          <span class="badge badge-blue">Pillar 02</span>
          <h3 class="mt-12">AM/PM Dispatch &amp; Bank-Holiday-Aware Scheduling</h3>
          <p class="mt-12">Assign AM and PM engineer runs, log timestamped no-access attempts ("all reasonable endeavours" evidence), and track England &amp; Wales bank-holiday-aware working-day clocks for Awaab&#39;s Law 10-working-day investigations and 3-working-day written tenant summaries.</p>
        </div>
        <div class="card">
          <span class="badge badge-green">Pillar 03</span>
          <h3 class="mt-12">Ed25519 Signing 3-Step Pipeline</h3>
          <ul class="check-list">
            <li><strong>Step 1 — Canonical Freeze:</strong> Record JSON, timestamps, engineer ID, and attachment digests are canonicalised on submission.</li>
            <li><strong>Step 2 — SHA-256 &amp; Ed25519 Seal:</strong> The canonical payload and generated PDF are hashed and signed using the tenant&#39;s Ed25519 signing key.</li>
            <li><strong>Step 3 — Manifest Verification:</strong> Every audit ZIP includes a machine-readable manifest so regulators or insurers can verify zero tampering offline.</li>
          </ul>
        </div>
        <div class="card">
          <span class="badge badge-green">Pillar 04</span>
          <h3 class="mt-12">Zero-Licence Subcontractor &amp; Stakeholder Portals</h3>
          <p class="mt-12">Stop paying £44–£59/user/month for external access. Invite specialist gas, fire, lift, and water subcontractors to upload certificates via scoped magic-link portals at £0 extra licence cost, while freeholders, RMCs, boards, and auditors view live read-only RAG dashboards.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="modules">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Interactive 5-Module Explorer</span>
        <h2>Inspect each UK statutory module built on the engine.</h2>
        <p>Select a regulatory regime to inspect its structured capture fields, statutory clocks, and audit outputs.</p>
      </div>

      <div data-tabs>
        <div class="tabs-nav" role="tablist" aria-label="Statutory compliance modules">
          <button class="tab-btn" type="button" role="tab" id="tab-gas" aria-controls="panel-gas" aria-selected="true" tabindex="0">1. Gas &amp; Plant</button>
          <button class="tab-btn" type="button" role="tab" id="tab-fra" aria-controls="panel-fra" aria-selected="false" tabindex="-1">2. FRA (PAS 79 / s.156)</button>
          <button class="tab-btn" type="button" role="tab" id="tab-water" aria-controls="panel-water" aria-selected="false" tabindex="-1">3. Water Hygiene (L8 / HTM 04-01)</button>
          <button class="tab-btn" type="button" role="tab" id="tab-awaab" aria-controls="panel-awaab" aria-selected="false" tabindex="-1">4. Awaab&#39;s Law &amp; Big Six</button>
          <button class="tab-btn" type="button" role="tab" id="tab-martyn" aria-controls="panel-martyn" aria-selected="false" tabindex="-1">5. Martyn&#39;s Law Multi-Site</button>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-gas" aria-labelledby="tab-gas">
          <span class="badge badge-green">Live Production Reference Build</span>
          <h3 class="mt-12">Gas Safety &amp; Non-Domestic Plant Rooms</h3>
          <p class="mt-12">Structured around the Gas Safety (Installation and Use) Regulations 1998 and IGEM/G/11 (GIUSP). Covers domestic CP12 landlord safety records, Immediately Dangerous (ID) and At Risk (AR) warning notices, 8-week non-domestic boiler plant audits, commercial CP17/CP42 certificates, and timestamped no-access evidence logs.</p>
          <div class="cta-row mt-16">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Launch Live Gas Demo &rarr;</a>
            <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas &amp; Heating Blueprint</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-fra" aria-labelledby="tab-fra" hidden>
          <span class="badge badge-blue">Building Safety Act s.156 &amp; PEEPs</span>
          <h3 class="mt-12">Fire Risk Assessments (PAS 79 / s.156) &amp; Residential PEEPs</h3>
          <p class="mt-12">Captures full written Fire Risk Assessments (mandatory under s.156 amendments to the Fire Safety Order 2005), tracks high/medium/low remedial actions with photographic closure proof, and manages Residential PEEPs / PCFRAs and annual BEEPs (in force 6 April 2026) with explicit resident consent audit trails.</p>
          <div class="cta-row mt-16">
            <a href="/industries/block-management" class="btn btn-secondary btn-sm">Block Management Blueprint &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-water" aria-labelledby="tab-water" hidden>
          <span class="badge badge-blue">HSE ACOP L8 · HSG274 · HTM 04-01</span>
          <h3 class="mt-12">Water Hygiene, Sentinel Temperatures &amp; TMV D08 Checks</h3>
          <p class="mt-12">Eliminates backfilled paper logbooks across communal blocks and care estates. Enforces scheduled weekly little-used outlet flushing, monthly hot/cold sentinel temperature checks, TMV D08 scald-risk thresholds with automatic quarantine escalation, and calorifier/tank inspection proof aligned to ACOP L8 and HTM 04-01 / emerging UK-wide SHTM 04-01.</p>
          <div class="cta-row mt-16">
            <a href="/industries/care-healthcare" class="btn btn-secondary btn-sm">Care &amp; Healthcare Blueprint &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-awaab" aria-labelledby="tab-awaab" hidden>
          <span class="badge badge-amber">In Force 30 November 2026</span>
          <h3 class="mt-12">Awaab&#39;s Law Phase 2 Clocks &amp; Big Six Estate Compliance</h3>
          <p class="mt-12">Runs automated statutory countdown timers for 24-hour emergency hazards (calendar clock), 10-working-day investigations, 3-working-day written tenant summaries, 5-working-day safety works, and 12-week preventative/decant escalation — unified with Gas, Fire, Electrical (EICR), Water (L8), Lifts (LOLER), and Asbestos (CAR 2012).</p>
          <div class="cta-row mt-16">
            <a href="/industries/housing-associations" class="btn btn-secondary btn-sm">Housing Associations Blueprint &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-martyn" aria-labelledby="tab-martyn" hidden>
          <span class="badge badge-blue">Home Office s.27 &amp; SIA s.12 Guidance</span>
          <h3 class="mt-12">Martyn&#39;s Law Multi-Site Enhanced (800+) &amp; Standard (200–799) Estates</h3>
          <p class="mt-12">Built for multi-venue hospitality, stadium, retail, university, and cultural groups preparing for expected Spring 2027 commencement. Centralises Responsible Person and named Senior Individual registers, reasonably practicable public protection procedures and measures, Security of Information role isolation, and 72-hour SIA inspection packs.</p>
          <div class="cta-row mt-16">
            <a href="/industries/martyns-law" class="btn btn-secondary btn-sm">Martyn&#39;s Law Blueprint &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">IT &amp; Procurement Comparison</span>
        <h2>Shared multi-tenant SaaS vs ScutariLabs isolated infrastructure.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>IT &amp; Security Control</th>
              <th>Typical Shared Multi-Tenant SaaS</th>
              <th>ScutariLabs Compliance Engine</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">Tenant Database Isolation</td>
              <td>Shared tables separated by row ID</td>
              <td class="td-strong">Dedicated single-tenant database instance per client</td>
            </tr>
            <tr>
              <td class="td-strong">Outbound Client Telemetry</td>
              <td>Product analytics, session replay, marketing pixels</td>
              <td class="td-strong">0 KB outbound third-party telemetry</td>
            </tr>
            <tr>
              <td class="td-strong">Record Immutability</td>
              <td>Editable admin logs</td>
              <td class="td-strong">SHA-256 + Ed25519 cryptographic signing manifest</td>
            </tr>
            <tr>
              <td class="td-strong">Exit &amp; Data Portability</td>
              <td>Proprietary CSV exports; lock-in fees</td>
              <td class="td-strong">Full SQL/JSON + signed PDF ZIP archive &amp; 30-day certified deletion</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="grid-2 mt-24">
        <div class="card">
          <h4>Deep-Dive IT Assurance</h4>
          <p>Review our sub-processor register, Ed25519 JSON manifest, and request our UK GDPR DPA + DPIA pack on the <a href="/security">Security &amp; Trust Center &rarr;</a></p>
        </div>
        <div class="card">
          <h4>Zero-Cloud Cryptographic R&amp;D</h4>
          <p>See how our published offline cryptography SDKs and Google Play apps harden the Compliance Engine in <a href="/labs">ScutariLabs Labs &rarr;</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Option 1 Pricing Bridge</span>
        <h2>Choose Banded SaaS (£0 setup) or a Multi-Module Estate Suite.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Banded Compliance SaaS</h3>
          <p class="mt-12"><strong>£399 / £499 / £649 per month</strong> · £0 setup · 5 free internal office seats · unlimited free stakeholder portals.</p>
          <div class="card-footer"><a href="/pricing#banded-saas" class="btn btn-primary btn-sm">View Banded Pricing &rarr;</a></div>
        </div>
        <div class="card">
          <h3>Multi-Module Estate Suites</h3>
          <p class="mt-12"><strong>Estate Standard (£9,500 + £1,195/mo)</strong> or <strong>Estate Portfolio (£14,500 + £1,895/mo)</strong> · unlimited free subcontractor uploads.</p>
          <div class="card-footer"><a href="/pricing#estate-suites" class="btn btn-primary btn-sm">View Estate Suites &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  {render_scoping_form("/engine")}
"""
    return render_page(
        title="Compliance Engine Architecture | Offline & Ed25519 | ScutariLabs",
        description="Explore ScutariLabs Studio Compliance Engine: 4-layer architecture, offline-resilient capture, AM/PM dispatch, Ed25519 signing, and 5 UK statutory modules.",
        canonical_path="/engine",
        body_html=body,
        active_path="/engine",
        has_local_scope=True,
    )


def build_pricing():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Option 1 Commercial Pricing (UK GBP)</span>
        <h1>Transparent, banded UK compliance pricing — zero per-seat office tax.</h1>
        <p class="lead">
          Two clear commercial paths: <strong>£0-setup Banded Compliance SaaS</strong> for 10–20 engineer regulated contractors, and <strong>Multi-Module Estate Suites</strong> for UK statutory duty-holders.
        </p>
        <div class="cta-row">
          <a href="#calculator" class="btn btn-primary btn-lg">Calculate Your 3-Year Savings &darr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Book Scoping Call</a>
        </div>
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>£0 Setup (Banded SaaS)</strong>
          <span>White-label portal, isolated DB, CSV import &amp; onboarding included.</span>
        </div>
        <div class="trust-item">
          <strong>5 Free Office Seats</strong>
          <span>Worth £220–£295/mo (£7,920–£10,620 over 3 years) vs rivals.</span>
        </div>
        <div class="trust-item">
          <strong>Unlimited Stakeholder Portals</strong>
          <span>Free read-only portals for landlords, freeholders, RMCs &amp; auditors.</span>
        </div>
        <div class="trust-item">
          <strong>Clear 12-Month Term</strong>
          <span>30-day rolling thereafter with full data portability at exit.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="banded-saas">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Path 1 · Regulated Contractors (10–20 Field Staff)</span>
        <h2>Banded Compliance SaaS — £0 upfront setup.</h2>
        <p>Ideal for Gas &amp; Commercial Heating contractors, FRA practices, and ACOP L8 Water Hygiene consultancies. 12-month initial term, 30-day rolling after.</p>
      </div>

      <div class="grid-3">
        <div class="card">
          <span class="badge">Up to 10 Field Staff</span>
          <h3 class="mt-12">Core Team</h3>
          <div class="mt-12"><span class="price-amount">£399</span><span class="price-unit">/mo</span></div>
          <div class="price-meta">£0 setup · Year 1: £4,788 · 3-Year Total: <strong>£14,364</strong></div>
          <ul class="check-list">
            <li>1 statutory workflow (Gas CP12/GIUSP/Plant, FRA, or L8 Water)</li>
            <li>White-label domain (<code>portal.yourorganisation.co.uk</code>)</li>
            <li>Isolated single-tenant database &amp; daily backups</li>
            <li>Offline field capture + Ed25519 cryptographic signing</li>
            <li><strong>5 free internal office seats</strong> (£25/mo per extra seat)</li>
            <li>Unlimited free read-only client/landlord/auditor portals</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Scope Core Team</a></div>
        </div>

        <div class="card card-featured">
          <span class="badge badge-blue">Most Popular · 11–15 Field Staff</span>
          <h3 class="mt-12">Growth Team</h3>
          <div class="mt-12"><span class="price-amount">£499</span><span class="price-unit">/mo</span></div>
          <div class="price-meta">£0 setup · Year 1: £5,988 · 3-Year Total: <strong>£17,964</strong></div>
          <ul class="check-list">
            <li>Everything in Core Team, plus:</li>
            <li><strong>AM/PM Dispatch Board</strong> &amp; engineer run scheduling</li>
            <li>Automated 60/30/14-day certificate renewal alerts</li>
            <li>Timestamped no-access attempt packs</li>
            <li><strong>5 free internal office seats</strong> (£25/mo per extra seat)</li>
            <li>Unlimited free read-only client/landlord/auditor portals</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-primary btn-block">Scope Growth Team</a></div>
        </div>

        <div class="card">
          <span class="badge">16–20 Field Staff</span>
          <h3 class="mt-12">Scale Operations</h3>
          <div class="mt-12"><span class="price-amount">£649</span><span class="price-unit">/mo</span></div>
          <div class="price-meta">£0 setup · Year 1: £7,788 · 3-Year Total: <strong>£23,364</strong></div>
          <ul class="check-list">
            <li>Everything in Growth Team, plus:</li>
            <li><strong>Xero / Sage &amp; webhook integration sync</strong></li>
            <li>Priority UK business-hours engineering SLA</li>
            <li>Quarterly statutory template &amp; workflow tuning</li>
            <li><strong>5 free internal office seats</strong> (£25/mo per extra seat)</li>
            <li>Unlimited free read-only client/landlord/auditor portals</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Scope Scale Operations</a></div>
        </div>
      </div>

      <div class="callout callout-green mt-24">
        <h4>Why 5 Free Internal Office Seats Matter</h4>
        <p>Commercial peers charge £44–£59/user/month for every dispatcher, compliance manager, and finance coordinator. Our 5 included internal office seats save <strong>£220–£295/month (£7,920–£10,620 over 3 years)</strong> before you add a single extra seat — and any additional internal seat beyond 5 is just <strong>£25/mo</strong> (a 43.2%–57.6% saving vs commercial peers).</p>
      </div>

      <div class="card card-subtle mt-24">
        <h3>What&#39;s Included in Your 2-Week £0-Setup Rollout</h3>
        <div class="grid-3 mt-12">
          <div><strong>1. Domain &amp; Database Provisioning</strong><p class="mt-12">White-label HTTPS domain, dedicated single-tenant database, and tenant Ed25519 key pair.</p></div>
          <div><strong>2. CSV Asset &amp; Property Import</strong><p class="mt-12">Clean import of your existing properties, boilers/plant rooms, renewal dates, and landlord contacts.</p></div>
          <div><strong>3. Live Team Onboarding</strong><p class="mt-12">Hands-on session for office dispatchers and field engineers plus live verification of your first signed PDFs.</p></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="calculator">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Interactive Savings Calculator &amp; Competitor Benchmarks</span>
        <h2>Compare ScutariLabs Option 1 against UK commercial per-seat peers.</h2>
        <p>Benchmarked strictly against late-2026 UK commercial field service peers (ex. VAT): <strong>Tradify Plus (£44/u/mo)</strong>, <strong>Joblogic Standard (£49/u/mo, billed annually)</strong>, and <strong>Commusoft Entry (£59/u/mo, 12-month binding)</strong>.</p>
      </div>

      <div class="calc-box mb-24" data-pricing-calc>
        <div class="calc-controls">
          <div class="calc-control">
            <label for="calc-engineers"><span>Field Engineers</span><span id="calc-engineers-val">15 field engineers</span></label>
            <input id="calc-engineers" type="range" min="1" max="20" value="15">
          </div>
          <div class="calc-control">
            <label for="calc-office"><span>Internal Office &amp; Compliance Staff</span><span id="calc-office-val">3 office seats</span></label>
            <input id="calc-office" type="range" min="0" max="15" value="3">
          </div>
        </div>
        <div class="calc-results">
          <div class="calc-stat calc-stat-highlight">
            <div class="calc-stat-label" id="calc-tier-name">Growth Team (5 office seats free)</div>
            <div class="calc-stat-value" id="calc-scutari-mo">£499/mo</div>
            <div class="calc-stat-sub" id="calc-scutari-3yr" style="color: var(--accent-primary);">£17,964 over 3 yrs (£0 setup)</div>
          </div>
          <div class="calc-stat">
            <div class="calc-stat-label">vs Tradify Plus (£44/u)</div>
            <div class="calc-stat-value" id="calc-save-tradify">Save £10,548</div>
            <div class="calc-stat-sub" id="calc-sub-tradify">£293/mo (37.0%) vs £792/mo</div>
          </div>
          <div class="calc-stat">
            <div class="calc-stat-label">vs Joblogic Std (£49/u)</div>
            <div class="calc-stat-value" id="calc-save-joblogic">Save £13,788</div>
            <div class="calc-stat-sub" id="calc-sub-joblogic">£383/mo (43.4%) vs £882/mo</div>
          </div>
          <div class="calc-stat">
            <div class="calc-stat-label">vs Commusoft (£59/u)</div>
            <div class="calc-stat-value" id="calc-save-commusoft">Save £20,268</div>
            <div class="calc-stat-sub" id="calc-sub-commusoft">£563/mo (53.0%) vs £1,062/mo</div>
          </div>
        </div>
      </div>

      <h3 class="mb-16">Verified Monthly Commercial Comparison (GBP, Ex. VAT)</h3>
      {COMPETITOR_MONTHLY_TABLE}

      <h3 class="mt-32 mb-16">Verified 3-Year Total Cost of Ownership Comparison (GBP, Ex. VAT)</h3>
      {COMPETITOR_3YR_TABLE}
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section" id="estate-suites">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Path 2 · Track B UK Statutory Duty-Holders</span>
        <h2>Multi-Module Estate Suites.</h2>
        <p>Built for Housing Associations, Multi-Site Enhanced Martyn&#39;s Law Estates, BTR/PBSA Block Managers, and Care Home Groups. Setup is billed 40% kickoff / 40% build / 20% handover; 12-month operating term, 30-day rolling after.</p>
      </div>

      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Estate Tier</th>
              <th>Portfolio Scale</th>
              <th>Implementation Fee (40/40/20)</th>
              <th>Monthly Operating Fee</th>
              <th>Year 1 Total</th>
              <th>Year 2+ Annual</th>
              <th>3-Year Total</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">Estate Standard</td>
              <td>Up to 1,000 units or 10 sites/blocks/venues/homes</td>
              <td class="td-strong">£9,500<br><span class="text-muted">(£3,800 / £3,800 / £1,900)</span></td>
              <td class="td-strong">£1,195/mo</td>
              <td>£23,840</td>
              <td>£14,340/yr</td>
              <td class="td-strong">£52,520</td>
            </tr>
            <tr class="tr-highlight">
              <td class="td-strong">Estate Portfolio <span class="badge badge-blue">Recommended</span></td>
              <td>1,001–5,000 units or 11–25 sites/blocks/venues/homes</td>
              <td class="td-strong">£14,500<br><span class="text-muted">(£5,800 / £5,800 / £2,900)</span></td>
              <td class="td-strong">£1,895/mo</td>
              <td>£37,240</td>
              <td>£22,740/yr</td>
              <td class="td-strong">£82,720</td>
            </tr>
            <tr>
              <td class="td-strong">Enterprise Custom</td>
              <td>5,000+ units or 25+ sites</td>
              <td>Scoped</td>
              <td>Custom SLA</td>
              <td>Scoped</td>
              <td>Scoped</td>
              <td>Scoped</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2 mt-24">
        <div class="card">
          <h3>Every Estate Suite Includes</h3>
          <ul class="check-list">
            <li>Isolated single-tenant database &amp; white-label custom domain</li>
            <li>Portfolio RAG compliance dashboards &amp; one-click regulator ZIP exports</li>
            <li><strong>Unlimited free subcontractor certificate uploads</strong> (magic-link portals)</li>
            <li>Unlimited free read-only board, freeholder, RMC &amp; regulator portals</li>
            <li>UK GDPR DPA, sub-processor schedule &amp; DPIA procurement pack</li>
            <li>Estate Standard: 2–3 unified modules + webhook/Xero/Sage sync</li>
            <li>Estate Portfolio: full 5-module statutory stack + two-way HMS/CAFM/ERP sync</li>
          </ul>
        </div>
        <div class="card card-subtle">
          <h3>Track B Market Benchmarks (3-Year TCO)</h3>
          <ul class="check-list">
            <li><strong>True Compliance:</strong> £33,285–£35,000/yr (£99,855–£105,000 over 3 years) — ScutariLabs Estate Portfolio (£82,720) saves <strong>17%–21%</strong>.</li>
            <li><strong>RiskBase360:</strong> ~£1/flat/month fire-only (£90,000 over 3 years for 2,500 flats) — ScutariLabs delivers the full 5-module statutory stack for less.</li>
            <li><strong>Radar Healthcare:</strong> ~£54,000/yr (£162,000 over 3 years) — ScutariLabs saves <strong>48.9%–67.6%</strong> across multi-site care estates.</li>
          </ul>
          <div class="callout callout-blue mt-16">
            <h4>Phase 1 Pilot Option ("Land with Gas")</h4>
            <p>Duty-holders with an in-house DLO can launch Phase 1 on £0-setup Banded SaaS for Gas/Plant first, then expand into a Multi-Module Estate Suite with zero data migration.</p>
          </div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section-subtle">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">Procurement &amp; Commercial FAQs</span>
        <h2>Eight common questions from operations and finance leads.</h2>
      </div>
      <div class="faq-list">
        <details class="faq-item">
          <summary>Why is Banded Compliance SaaS £0 setup when Estate Suites have an implementation fee?</summary>
          <div class="faq-body">Banded SaaS deploys a single standardised statutory workflow (Gas/Plant, FRA, or ACOP L8 Water) with CSV import on our proven template stack, allowing a 2-week rollout at £0 setup. Multi-Module Estate Suites configure 2–5 unified statutory modules, custom RAG dashboards, HMS/CAFM/ERP integrations, and formal DPIA/procurement onboarding across large portfolios.</div>
        </details>
        <details class="faq-item">
          <summary>Are VAT charges added on top of published GBP fees?</summary>
          <div class="faq-body">No. All fees are stated in GBP. ScutariLabs Ltd is currently below the £90,000 HMRC VAT registration threshold, so no VAT is currently added to invoices.</div>
        </details>
        <details class="faq-item">
          <summary>What happens if we hire a 6th internal office administrator on Banded SaaS?</summary>
          <div class="faq-body">Your first 5 internal office seats are free. Each additional internal office seat is £25/month — still 43.2%–57.6% cheaper than adding an admin seat on Tradify Plus (£44), Joblogic (£49), or Commusoft (£59). Read-only external portals for landlords, freeholders, and auditors remain unlimited and free.</div>
        </details>
        <details class="faq-item">
          <summary>Do subcontractors pay per seat to upload certificates into an Estate Suite?</summary>
          <div class="faq-body">Never. Both Estate Standard and Estate Portfolio include unlimited free subcontractor certificate upload portals via scoped magic links, with automated validation and Ed25519 sealing upon ingestion.</div>
        </details>
        <details class="faq-item">
          <summary>What are the contract term and exit data portability guarantees?</summary>
          <div class="faq-body">Both Banded SaaS and Estate Suites carry an initial 12-month operating term, transitioning automatically to a 30-day rolling agreement thereafter. At any exit, we provide a complete SQL/JSON export plus every Ed25519-signed PDF archive and certified deletion within 30 days.</div>
        </details>
        <details class="faq-item">
          <summary>How is the Estate Suite implementation fee invoiced?</summary>
          <div class="faq-body">In three clear milestones tied to delivery: 40% at kickoff, 40% upon staging build completion, and 20% upon production handover. For Estate Standard (£9,500) that is £3,800 / £3,800 / £1,900; for Estate Portfolio (£14,500) that is £5,800 / £5,800 / £2,900.</div>
        </details>
        <details class="faq-item">
          <summary>Can we move from Core Team to Growth Team or Scale Operations mid-term?</summary>
          <div class="faq-body">Yes. Upgrades take effect immediately on your next billing cycle with zero migration fee or downtime, because every tier runs on the same isolated database engine.</div>
        </details>
        <details class="faq-item">
          <summary>Do you offer custom client-hosted AWS or Azure tenancy?</summary>
          <div class="faq-body">Yes — Enterprise Custom (5,000+ units or 25+ sites) supports Microsoft Entra ID SSO, multi-entity isolation, and optional deployment inside your own UK AWS or Azure tenancy.</div>
        </details>
      </div>
    </div>
  </section>

  {render_scoping_form("/pricing")}
"""
    return render_page(
        title="Pricing (UK GBP) | Compliance Engine | ScutariLabs Studio",
        description="Option 1 GBP pricing for ScutariLabs Studio Compliance Engine: £0-setup Banded SaaS (£399–£649/mo) and Multi-Module Estate Suites (£9,500 / £14,500) with interactive savings calculator.",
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
          <span class="eyebrow">60-Second Guided Walkthrough</span>
          <h1>Test the live Gas &amp; Non-Domestic Plant Room Portal — ungated.</h1>
          <p class="lead">
            Open our live reference deployment in a new tab to inspect offline-resilient CP12 capture, GIUSP ID/AR notices, AM/PM dispatch scheduling, and Ed25519 cryptographically signed PDFs.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Demo Portal &rarr;</a>
            <a href="/pricing" class="btn btn-secondary btn-lg">View Option 1 GBP Pricing</a>
          </div>
          <p class="text-muted mt-12">Direct URL: <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer">{DEMO_URL}</a></p>
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">What to Test in 60 Seconds</span>
        <h2>Four workflows to verify inside the live reference portal.</h2>
      </div>
      <div class="grid-4">
        <div class="card">
          <span class="step-num">01 · CP12 CAPTURE</span>
          <h3>Domestic Landlord Safety Record</h3>
          <p>Complete appliance combustion checks, flue safety fields, and landlord/tenant signatures with structured validation aligned to GSIUR 1998.</p>
        </div>
        <div class="card">
          <span class="step-num">02 · GIUSP NOTICE</span>
          <h3>IGEM/G/11 ID / AR Escalation</h3>
          <p>Trigger an Immediately Dangerous (ID) or At Risk (AR) warning notice, record isolation actions, and inspect how high-risk alerts surface on the office board.</p>
        </div>
        <div class="card">
          <span class="step-num">03 · AM/PM DISPATCH</span>
          <h3>Engineer Queue &amp; Plant Audits</h3>
          <p>Reassign AM/PM slots, inspect 8-week non-domestic plant room schedules, and verify how renewal countdowns flag upcoming statutory expiries.</p>
        </div>
        <div class="card">
          <span class="step-num">04 · ED25519 PDF</span>
          <h3>Cryptographically Signed Export</h3>
          <p>Generate the branded PDF certificate and inspect the embedded SHA-256 hash and Ed25519 verification seal proving the record has not been altered post-capture.</p>
        </div>
      </div>

      <div class="callout callout-blue mt-32">
        <h4>Ready to review IT governance or commercial pricing?</h4>
        <div class="cta-row mt-12">
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Open Live Demo in New Tab &rarr;</a>
          <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas &amp; Commercial Heating Page</a>
          <a href="/security" class="btn btn-secondary btn-sm">Security &amp; Trust Center</a>
          <a href="/pricing" class="btn btn-secondary btn-sm">Option 1 Pricing (GBP)</a>
        </div>
      </div>
    </div>
  </section>

  {render_scoping_form("/demo", heading="Liked the Live Demo? Scope Your White-Label Portal")}
"""
    return render_page(
        title="Live Gas & Plant Room Demo | ScutariLabs Studio",
        description="60-second guided walkthrough of the live ungated ScutariLabs Gas & Non-Domestic Plant Room compliance portal featuring CP12, GIUSP, AM/PM dispatch, and Ed25519 signed PDFs.",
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
          <span class="eyebrow">Enterprise Security &amp; Trust Center</span>
          <h1>Verifiable cryptographic integrity, isolated tenancy, and zero outbound telemetry.</h1>
          <p class="lead">
            Built to pass UK IT security questionnaires, DPO Data Protection Impact Assessments (DPIAs), and regulator evidence audits without marketing theatre or fabricated compliance badges.
          </p>
          <div class="cta-row">
            <a href="#procurement-pack" class="btn btn-primary btn-lg">Request IT &amp; DPIA Procurement Pack &darr;</a>
            <a href="#ed25519" class="btn btn-secondary btn-lg">Inspect Ed25519 Manifest</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-green"><span class="badge-dot"></span>Procurement Quick-Reference</span>
          <h3 class="mt-12">ScutariLabs Ltd Governance Profile</h3>
          <ul class="check-list">
            <li><strong>Legal Entity:</strong> ScutariLabs Ltd (England &amp; Wales, No. 17615840)</li>
            <li><strong>Registered Office:</strong> 128 City Road, London, EC1V 2NX</li>
            <li><strong>UK GDPR Roles:</strong> Client = Data Controller · ScutariLabs = Data Processor (under signed DPA)</li>
            <li><strong>Cryptography:</strong> Ed25519 asymmetric signing + SHA-256 record &amp; PDF digests</li>
            <li><strong>Security &amp; Disclosure Desk:</strong> <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></li>
          </ul>
        </div>
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>0 KB Outbound Telemetry</strong>
          <span>No GA4, GTM, ad pixels, session replay, or third-party tracking scripts.</span>
        </div>
        <div class="trust-item">
          <strong>Single-Tenant DB</strong>
          <span>Dedicated Postgres isolation in UK/EEA regions per client portal.</span>
        </div>
        <div class="trust-item">
          <strong>24-Hour Breach Notice</strong>
          <span>Contractual 24-hour notification window for confirmed security incidents.</span>
        </div>
        <div class="trust-item">
          <strong>30-Day Certified Exit</strong>
          <span>Full SQL/JSON + PDF export followed by certified deletion within 30 days.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="ed25519">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Ed25519 Cryptographic Verification</span>
        <h2>Tamper-evident records verified mathematically, not by trust alone.</h2>
        <p>Every completed inspection, statutory warning notice, and evidence bundle passes through a four-step cryptographic sealing pipeline.</p>
      </div>
      <div class="grid-4 mb-24">
        <div class="card">
          <span class="step-num">01 · CAPTURE</span>
          <h4>Canonical JSON Lock</h4>
          <p>Field inputs, capture timestamps, and photo hashes are locked in deterministic key order.</p>
        </div>
        <div class="card">
          <span class="step-num">02 · HASH</span>
          <h4>SHA-256 Digests</h4>
          <p>Both the raw payload and rendered statutory PDF receive independent SHA-256 hashes.</p>
        </div>
        <div class="card">
          <span class="step-num">03 · SIGN</span>
          <h4>Ed25519 Signature</h4>
          <p>The tenant&#39;s Ed25519 private signing key seals the digest pair inside a verification manifest.</p>
        </div>
        <div class="card">
          <span class="step-num">04 · AUDIT</span>
          <h4>Offline Verification</h4>
          <p>Regulators, insurers, or legal counsel can verify unaltered integrity offline against your public key.</p>
        </div>
      </div>

      <h3 class="mb-16">Sample <span class="mono">ed25519_verification_manifest.json</span></h3>
      <pre class="code-block">{manifest_json}</pre>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Infrastructure &amp; IT Questionnaire Controls</span>
        <h2>8-point control matrix and tier deployment boundaries.</h2>
      </div>
      <div class="table-wrap mb-24">
        <table>
          <thead>
            <tr>
              <th>Control Domain</th>
              <th>Technical Implementation</th>
              <th>Verification Evidence</th>
            </tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">1. Tenant Isolation</td><td>Dedicated single-tenant Postgres database &amp; storage bucket per client</td><td>Tenant architecture diagram &amp; connection isolation spec</td></tr>
            <tr><td class="td-strong">2. Encryption in Transit</td><td>TLS 1.3 enforced via Cloudflare edge with HSTS</td><td>SSL Labs / TLS endpoint audit on tenant domain</td></tr>
            <tr><td class="td-strong">3. Encryption at Rest</td><td>AES-256 disk &amp; automated daily backup encryption</td><td>Cloud infrastructure encryption attestation</td></tr>
            <tr><td class="td-strong">4. Authentication &amp; RBAC</td><td>Role-scoped access (Admin, Dispatcher, Field Engineer, Read-Only Stakeholder, Subcontractor Magic Link)</td><td>Role permission matrix + optional Entra ID SSO (Enterprise)</td></tr>
            <tr><td class="td-strong">5. Zero Outbound Telemetry</td><td>Zero third-party analytics, ad pixels, cookie banners, or remote font CDNs</td><td>Browser DevTools Network tab audit (0 third-party calls)</td></tr>
            <tr><td class="td-strong">6. Evidence Integrity</td><td>Append-only audit log + SHA-256 &amp; Ed25519 manifest sealing</td><td>Independent offline verification script + manifest JSON</td></tr>
            <tr><td class="td-strong">7. Backups &amp; Recovery</td><td>Automated daily encrypted backups with point-in-time recovery</td><td>Backup retention policy &amp; restore drill log</td></tr>
            <tr><td class="td-strong">8. Exit Portability</td><td>Full SQL/JSON + signed PDF ZIP export &amp; certified 30-day deletion</td><td>Written deletion certificate on contract termination</td></tr>
          </tbody>
        </table>
      </div>

      <h3 class="mb-16">Deployment Isolation by Commercial Tier</h3>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Tier</th>
              <th>Database &amp; Storage</th>
              <th>Identity &amp; SSO</th>
              <th>Hosting Boundary</th>
            </tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">Banded SaaS (Core / Growth / Scale)</td><td>Isolated single-tenant DB</td><td>Email/password + MFA + scoped portals</td><td>ScutariLabs managed UK/EEA cloud</td></tr>
            <tr><td class="td-strong">Estate Standard &amp; Estate Portfolio</td><td>Isolated single-tenant DB + dedicated audit bucket</td><td>RBAC + unlimited stakeholder &amp; subcontractor portals</td><td>ScutariLabs managed UK/EEA cloud + signed DPA/DPIA pack</td></tr>
            <tr><td class="td-strong">Enterprise Custom</td><td>Dedicated DB + multi-entity partitioning</td><td>Microsoft Entra ID / SAML SSO</td><td>Optional client-hosted UK AWS or Azure tenancy</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">High-Sensitivity UK Statutory Data Controls</span>
        <h2>Designed for special-category and security-sensitive estate records.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Martyn&#39;s Law — Security of Information</h3>
          <p>Public protection procedures, vulnerability assessments, and counter-terrorism site plans are segregated by named Senior Individual RBAC so sensitive venue layouts are never exposed to general maintenance users or external contractors.</p>
        </div>
        <div class="card">
          <h3>Residential &amp; Care PEEPs (UK GDPR Art. 9)</h3>
          <p>Personal Emergency Evacuation Plans contain special-category health and mobility data. Our workflows enforce explicit resident consent logging, purpose-limited views, and controlled Fire &amp; Rescue Authority sharing logs.</p>
        </div>
        <div class="card">
          <h3>Awaab&#39;s Law Vulnerability Flags</h3>
          <p>Household health and vulnerability flags driving 24-hour emergency triage are scoped strictly to authorised housing compliance officers, keeping repair subcontractors limited to job-site technical instructions.</p>
        </div>
        <div class="card">
          <h3>BTR &amp; Institutional Fund Isolation</h3>
          <p>Managing agents operating portfolios for multiple institutional freeholders can partition read-only Golden Thread and BAC dashboards strictly by fund or SPV without cross-client leakage.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">UK GDPR Sub-Processor Register &amp; Procurement Pack</span>
        <h2>Minimal, transparent sub-processor footprint.</h2>
      </div>
      <div class="table-wrap mb-24">
        <table>
          <thead>
            <tr>
              <th>Sub-Processor</th>
              <th>Primary Function</th>
              <th>Data Residency / Region</th>
              <th>Scope Boundary</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">Supabase (AWS Infrastructure)</td>
              <td>Isolated single-tenant Postgres database, authentication &amp; encrypted object storage</td>
              <td>London (<code>eu-west-2</code>) / EEA</td>
              <td>Stores client compliance records under dedicated tenant isolation</td>
            </tr>
            <tr>
              <td class="td-strong">Cloudflare, Inc.</td>
              <td>Workers runtime, Pages hosting, DNS routing, TLS 1.3 &amp; DDoS protection</td>
              <td>UK / Global Edge</td>
              <td>Routes encrypted HTTPS traffic; zero persistent compliance record storage</td>
            </tr>
            <tr>
              <td class="td-strong">Stripe / Monzo Business</td>
              <td>Commercial invoicing &amp; B2B subscription settlement</td>
              <td>UK / EEA</td>
              <td>Billing metadata only; zero access to compliance portals or tenant databases</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2">
        <div class="card">
          <h3>Track B IT Procurement &amp; DPIA Pack Checklist</h3>
          <ul class="check-list">
            <li>Pre-completed UK GDPR Data Processing Agreement (DPA)</li>
            <li>Template Data Protection Impact Assessment (DPIA) covering PEEPs &amp; Awaab&#39;s Law data</li>
            <li>Sub-processor schedule &amp; London (<code>eu-west-2</code>) residency confirmation</li>
            <li>Ed25519 verification manifest specification &amp; offline verifier guide</li>
            <li>Incident response, 24-hour breach notification &amp; 30-day exit deletion clauses</li>
          </ul>
        </div>
        <div class="card">
          <h3>Candid Assurance Boundaries &amp; Responsible Disclosure</h3>
          <p class="mt-12">We publish real architectural controls candidly and <strong>never fabricate ISO 27001, SOC 2, or Cyber Essentials certification badges</strong>. We invite every prospective IT team to verify our zero-outbound-telemetry posture directly via browser DevTools and our Ed25519 manifests offline.</p>
          <ul class="check-list">
            <li><strong>Security Contact:</strong> <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></li>
            <li><strong>Disclosure Acknowledgement:</strong> Within 24 UK business hours</li>
            <li><strong>Confirmed Breach Notification:</strong> Within 24 hours of confirmation</li>
            <li><strong>Exit Certified Deletion:</strong> Complete within 30 calendar days</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">IT &amp; DPO FAQs</span>
        <h2>Five technical assurance questions answered directly.</h2>
      </div>
      <div class="faq-list">
        <details class="faq-item">
          <summary>Are mobile app privacy policies separate from B2B Compliance Engine portals?</summary>
          <div class="faq-body">Yes. Our consumer Google Play apps (Travel Safe AI and RoomClear) run 100% on-device with zero cloud servers and maintain strictly isolated privacy policies. B2B Compliance Engine portals use isolated UK/EEA databases governed by your signed UK GDPR DPA.</div>
        </details>
        <details class="faq-item">
          <summary>How can our auditors verify an Ed25519-signed certificate without trusting ScutariLabs?</summary>
          <div class="faq-body">Every exported audit ZIP includes the original PDF, the JSON verification manifest, and your tenant&#39;s Ed25519 public key. Any auditor can compute the SHA-256 digest and validate the Ed25519 signature offline using standard OpenSSL or Python tooling.</div>
        </details>
        <details class="faq-item">
          <summary>Can ScutariLabs sign our organisation&#39;s standard UK GDPR DPA and security questionnaire?</summary>
          <div class="faq-body">Yes. We provide our pre-populated Track B DPIA &amp; DPA pack immediately and complete buyer IT security questionnaires during scoping.</div>
        </details>
        <details class="faq-item">
          <summary>Does the marketing website or portal run Google Analytics or third-party tracking scripts?</summary>
          <div class="faq-body">No. Zero outbound third-party telemetry is enforced across both scutarilabs.com and client portals — no Google Analytics, GTM, ad pixels, cookie-consent trackers, or external font CDN calls.</div>
        </details>
        <details class="faq-item">
          <summary>Can Enterprise Custom deployments run inside our own UK AWS or Azure subscription?</summary>
          <div class="faq-body">Yes. For portfolios above 5,000 units or 25 sites, Enterprise Custom supports dedicated client-hosted UK AWS or Azure tenancy alongside Microsoft Entra ID SSO.</div>
        </details>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="procurement-pack">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">IT &amp; DPO Desk</span>
        <h2>Request the Track B IT Procurement &amp; DPIA Pack</h2>
        <p>Receive our DPA, DPIA template, sub-processor schedule, and Ed25519 verification specification within 1 UK business day.</p>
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
              <label class="form-label" for="sec-tier">Target deployment tier</label>
              <select class="form-select" id="sec-tier" name="tier">
                <option value="Banded Compliance SaaS (£399–£649/mo)">Banded Compliance SaaS (£399–£649/mo)</option>
                <option value="Estate Standard (£9,500 + £1,195/mo)">Estate Standard (£9,500 + £1,195/mo)</option>
                <option value="Estate Portfolio (£14,500 + £1,895/mo)">Estate Portfolio (£14,500 + £1,895/mo)</option>
                <option value="Enterprise Custom (Client AWS/Azure / SSO)">Enterprise Custom (Client AWS/Azure / SSO)</option>
              </select>
            </div>
            <div class="form-field form-field-full">
              <label class="form-label" for="sec-notes">Specific DPIA, SSO, or questionnaire requirements</label>
              <textarea class="form-textarea" id="sec-notes" name="requirements" required placeholder="Let us know if you need Art. 9 PEEPs DPIA templates, Martyn's Law Security of Information controls, or a custom buyer security questionnaire completed."></textarea>
            </div>
          </div>
          <div class="cta-row">
            <button type="submit" class="btn btn-primary btn-lg">Request Procurement Pack &rarr;</button>
            <span class="text-muted">Security disclosures: <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></span>
          </div>
          <div class="form-status" data-form-status role="status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </section>
"""
    return render_page(
        title="Security & Trust Center | Ed25519 & UK GDPR | ScutariLabs",
        description="ScutariLabs Enterprise Security & Trust Center: Ed25519 cryptographic verification manifests, isolated single-tenant databases, UK GDPR sub-processors, and DPIA procurement pack.",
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
          <span class="eyebrow">ScutariLabs Labs · Zero-Cloud R&amp;D Proof</span>
          <h1>The cryptographic SDKs and zero-cloud mobile R&amp;D behind our Compliance Engine.</h1>
          <p class="lead">
            Before building UK statutory compliance portals, ScutariLabs engineered offline Ed25519 verification, local SQLCipher vaults, and zero-cloud edge inference shipped in production on Google Play.
          </p>
          <div class="cta-row">
            <a href="#sdks" class="btn btn-primary btn-lg">Explore B2B SDKs &darr;</a>
            <a href="#apps" class="btn btn-secondary btn-lg">View Published Apps</a>
          </div>
        </div>
        <div class="card card-featured">
          <span class="badge badge-blue">Looking for Compliance Software?</span>
          <h3 class="mt-12">ScutariLabs Studio Compliance Engine</h3>
          <p class="mt-12">If you are looking for our flagship UK statutory compliance portals for Gas &amp; Plant, Housing Associations, Martyn&#39;s Law, Block Management, or Care Groups, explore the Compliance Engine directly.</p>
          <div class="cta-row mt-16">
            <a href="/engine" class="btn btn-primary btn-sm">Compliance Engine &rarr;</a>
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">Live Gas Demo</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">R&amp;D To Production Lineage</span>
        <h2>How Labs R&amp;D directly hardens the Compliance Engine.</h2>
        <p>Every security claim on our B2B compliance platform is backed by shipped offline engineering.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Labs R&amp;D Asset</th>
              <th>Core Engineering Discipline</th>
              <th>Direct Compliance Engine Benefit</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">ScutariCore</td>
              <td>Offline Ed25519 signature verification, SQLCipher encrypted storage, Rust FFI &amp; ML-DSA-65 roadmap</td>
              <td>Powers tamper-evident certificate sealing, offline audit manifests, and local field queue security</td>
            </tr>
            <tr>
              <td class="td-strong">Scutari Audio Core</td>
              <td>LiteRT / TFLite local inference in volatile rolling RAM buffers with 0 KB cloud upload</td>
              <td>Proves zero-outbound-telemetry engineering discipline and deterministic mobile hardware governance</td>
            </tr>
            <tr>
              <td class="td-strong">Travel Safe AI</td>
              <td>Production Google Play offline safety application functioning in zero-signal environments</td>
              <td>Validates reliable offline field operation in basement plant rooms and low-connectivity estates</td>
            </tr>
            <tr>
              <td class="td-strong">RoomClear</td>
              <td>Air-gapped multi-sensor inspection workflows &amp; local PDF audit export on Google Play</td>
              <td>Directly informs structured guided inspection checklists and on-device PDF evidence packaging</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="sdks">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Commercial B2B SDKs</span>
        <h2>Zero-telemetry cryptography and edge inference libraries (GBP licensing).</h2>
        <p>Open-source evaluation under GPLv3 or royalty-free flat annual GBP commercial licensing with offline Ed25519 licence keys — zero MAU caps and zero runtime activation calls.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">Flutter / Dart · Rust FFI Roadmap</span>
          <h3 class="mt-12">ScutariCore</h3>
          <p class="mt-12">Offline security foundation for high-assurance mobile and field applications: SQLCipher encrypted local vaults, instant offline Ed25519 signature verification, Android ADPF thermal governing, runtime integrity controls, and a Rust FFI post-quantum ML-DSA-65 roadmap.</p>
          <ul class="check-list">
            <li>Zero network permission required (air-gapped core)</li>
            <li>Instant offline Ed25519 verification with zero activation servers</li>
            <li>Flat annual GBP commercial licensing — scoped by bundle ID</li>
          </ul>
          <div class="card-footer"><a href="#sdk-inquiry" class="btn btn-primary btn-sm">Enquire for GBP Licensing &rarr;</a></div>
        </div>

        <div class="card">
          <span class="badge badge-blue">LiteRT / TFLite · 100% On-Device</span>
          <h3 class="mt-12">Scutari Audio Core</h3>
          <p class="mt-12">Real-time on-device acoustic event classification powered by LiteRT (TensorFlow Lite). Audio frames process strictly inside short rolling RAM buffers with zero disk persistence and zero audio upload to external cloud servers.</p>
          <ul class="check-list">
            <li>100% on-device inference — zero cloud API latency or egress</li>
            <li>Short rolling in-memory buffers; raw audio never written to disk</li>
            <li>Flat annual GBP commercial licensing with unlimited deployed devices</li>
          </ul>
          <div class="card-footer"><a href="#sdk-inquiry" class="btn btn-primary btn-sm">Enquire for GBP Licensing &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section" id="apps">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Published Mobile Applications</span>
        <h2>Live zero-cloud apps on Google Play.</h2>
        <p>Both applications execute 100% on-device with zero cloud servers and maintain standalone mobile privacy policies isolated from our B2B portals.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <div class="mb-16"><span class="badge badge-green"><span class="badge-dot"></span>Live on Google Play</span></div>
          <h3>Travel Safe AI</h3>
          <p class="mt-12">Offline acoustic threat detection and stealth earbud safety alerts for solo travellers. Upgradeable to <strong>Travel Safe AI Pro</strong> via Google Play Billing while keeping all audio and location processing 100% on-device.</p>
          <div class="cta-row mt-16">
            <a href="https://play.google.com/store/apps/details?id=com.scutarilabs.travelsafeai" target="_blank" rel="noopener noreferrer" class="btn btn-dark btn-sm">Google Play &rarr;</a>
            <a href="/travel-safe-ai/privacy" class="btn btn-secondary btn-sm">Privacy Policy</a>
            <a href="/support" class="btn btn-secondary btn-sm">App Support</a>
          </div>
        </div>

        <div class="card">
          <div class="mb-16"><span class="badge badge-green"><span class="badge-dot"></span>Live on Google Play</span></div>
          <h3>RoomClear</h3>
          <p class="mt-12">Guided 60-second room privacy sweep using local optical, magnetometer, and lightweight Bluetooth sensor analysis with local PDF audit exports. Upgradeable to <strong>RoomClear Pro</strong> (£1.99 7-day travel pass and yearly Pro unlock via Google Play Billing).</p>
          <div class="cta-row mt-16">
            <a href="https://play.google.com/store/apps/details?id=com.scutarilabs.roomclear&amp;pcampaignid=web_share" target="_blank" rel="noopener noreferrer" class="btn btn-dark btn-sm">Google Play &rarr;</a>
            <a href="/roomclear/privacy" class="btn btn-secondary btn-sm">Privacy Policy</a>
            <a href="/support" class="btn btn-secondary btn-sm">App Support</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle section-compact">
    <div class="container">
      <div class="grid-3">
        <div class="card">
          <h3>1. Physical Data Elimination</h3>
          <p>Data that never leaves a handset or tenant database cannot be leaked from shared third-party buckets.</p>
        </div>
        <div class="card">
          <h3>2. Verifiable Cryptography</h3>
          <p>Offline Ed25519 verification replaces fragile online licence servers and unverifiable audit logs.</p>
        </div>
        <div class="card">
          <h3>3. Zero Outbound Telemetry</h3>
          <p>We ship zero behavioural trackers, zero ad SDKs, and zero hidden network calls across apps, SDKs, and portals.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="sdk-inquiry">
    <div class="container">
      <div class="grid-2" style="align-items: start;">
        <div class="card card-subtle">
          <span class="eyebrow">Flagship B2B Platform</span>
          <h3>Need UK Statutory Compliance Infrastructure?</h3>
          <p class="mt-12">If you manage regulated Gas/Plant teams, Housing Associations, Martyn&#39;s Law estates, BTR/PBSA blocks, or Care Groups, explore our flagship Compliance Engine with Option 1 GBP pricing.</p>
          <div class="cta-row mt-24">
            <a href="/engine" class="btn btn-primary btn-sm">Explore Compliance Engine</a>
            <a href="/pricing" class="btn btn-secondary btn-sm">View Option 1 Pricing</a>
          </div>
        </div>

        <div class="form-card">
          <span class="eyebrow">Commercial SDK Desk (GBP)</span>
          <h3 class="mb-16">Request ScutariCore or Scutari Audio Core Licensing</h3>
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
                <label class="form-label" for="sdk-notes">Target platform, app bundle count &amp; timeline</label>
                <textarea class="form-textarea" id="sdk-notes" name="use_case" required placeholder="Outline your target OS (Android/iOS/Flutter), number of production app bundle IDs, and evaluation goals."></textarea>
              </div>
            </div>
            <div class="cta-row">
              <button type="submit" class="btn btn-primary btn-block">Submit GBP SDK Licensing Enquiry &rarr;</button>
            </div>
            <div class="form-status" data-form-status role="status" aria-live="polite"></div>
          </form>
        </div>
      </div>
    </div>
  </section>
"""
    return render_page(
        title="ScutariLabs Labs | Cryptographic SDKs & Zero-Cloud R&D",
        description="Explore ScutariLabs Labs: ScutariCore and Scutari Audio Core B2B SDKs (GBP licensing) plus published zero-cloud Google Play apps Travel Safe AI and RoomClear.",
        canonical_path="/labs",
        body_html=body,
        active_path="/labs",
        has_local_scope=False,
    )
