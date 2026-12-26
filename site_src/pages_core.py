from site_src.layout import (
    DEMO_SANDBOX_NOTE,
    DEMO_URL,
    FRA_DEMO_ACCESS_NOTE,
    FRA_DEMO_URL,
    GAS_DEMO_ACCESS_NOTE,
    SOFTWARE_OFFERS_SCHEMA,
    VAT_NOTE_HTML,
    render_page,
    render_scoping_form,
    render_short_enquiry_form,
)
from site_src.pricing_config import (
    render_comparison_matrix_html,
    render_pricing_faqs_html,
    render_pricing_section_body,
)

GAS_PORTAL_MOCKUP = """
      <div class="browser-frame" role="region" aria-label="Sample Gas Safety and Plant Room portal preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">portal.yourcompany.co.uk/gas-safety</div>
          <span class="badge badge-amber">Sample data</span>
          <span class="badge badge-green"><span class="badge-dot"></span>Tamper-Evident Seal</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi">
              <div class="mock-kpi-val">99.4%</div>
              <div class="mock-kpi-lbl">CP12s In-Date (Sample)</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val">14 / 16</div>
              <div class="mock-kpi-lbl">AM/PM Jobs Done (Sample)</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val mock-kpi-alert">1 Alert</div>
              <div class="mock-kpi-lbl">GIUSP Isolated (Sample)</div>
            </div>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">CP12 Landlord Certificate · Flat 14B Oakridge</div>
              <div class="mock-sub">Saved offline 09:14 · Boiler &amp; flue checks passed</div>
            </div>
            <span class="badge badge-green">Signed PDF</span>
          </div>

          <div class="mock-row mock-row-subtle">
            <div>
              <div class="mock-title">Unsafe Situation Notice (GIUSP) · Boiler House North</div>
              <div class="mock-sub">Immediately Dangerous · Valve capped &amp; office alerted</div>
            </div>
            <span class="badge badge-amber">ID Logged</span>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">8-Week Plant Room Check · Cascade Boilers 1–3</div>
              <div class="mock-sub">Ventilation, interlock &amp; CP17 check recorded</div>
            </div>
            <span class="badge badge-blue">AM Dispatch</span>
          </div>

          <div class="seal-bar">
            <span><strong>Sample data · Audit-Ready Proof:</strong> Time-stamped &amp; Tamper-Evident</span>
            <span class="mono">Verified Record</span>
          </div>
        </div>
      </div>"""

FRA_PORTAL_MOCKUP = """
      <div class="browser-frame" role="region" aria-label="Sample Fire Risk Assessment portal preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">portal.yourcompany.co.uk/fire-risk-assessments</div>
          <span class="badge badge-amber">Sample data</span>
          <span class="badge badge-green"><span class="badge-dot"></span>s.156 Audit-Ready</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi">
              <div class="mock-kpi-val">Type 1–4</div>
              <div class="mock-kpi-lbl">Written FRAs (Sample)</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val mock-kpi-alert">4 High</div>
              <div class="mock-kpi-lbl">Remedials Open (Sample)</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val mock-kpi-ok">100%</div>
              <div class="mock-kpi-lbl">Fire Doors Checked (Sample)</div>
            </div>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">Written Housing FRA · Meridian House (BS 9792:2025)</div>
              <div class="mock-sub">Photos &amp; compartmentation notes saved offline · Assessor signed</div>
            </div>
            <span class="badge badge-green">Signed PDF</span>
          </div>

          <div class="mock-row mock-row-subtle">
            <div>
              <div class="mock-title">Communal Fire Door Remedial · Floor 4 Lobby</div>
              <div class="mock-sub">Intumescent strip replaced · Before &amp; after photos approved</div>
            </div>
            <span class="badge badge-blue">Closed</span>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">High-Priority Action Follow-Up · East Stairwell</div>
              <div class="mock-sub">Assigned to contractor · Photo evidence due in 5 days</div>
            </div>
            <span class="badge badge-amber">In Progress</span>
          </div>

          <div class="seal-bar">
            <span><strong>Sample data · Audit-Ready Proof:</strong> Before/After Photo Close-Out</span>
            <span class="mono">Verified Record</span>
          </div>
        </div>
      </div>"""


def build_home():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Built for UK Gas &amp; Heating Contractors · Plus Fire Risk Assessments</span>
          <h1>Compliance. Verified.</h1>
          <p class="lead">
            Stop chasing engineers on WhatsApp and digging through spreadsheets. Built for Gas Safe registered contractors running domestic CP12s, boiler servicing, GIUSP notices, commercial plant rooms, and AM/PM dispatch — with dedicated Fire Risk Assessment (FRA) workflows alongside.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>Works Without Signal</strong>
          <span>Complete CP12s, boiler checks, photos, and signatures in basement plant rooms and stairwells — everything syncs automatically once back online.</span>
        </div>
        <div class="trust-item">
          <strong>Tamper-Evident Records</strong>
          <span>Every certificate and FRA report is permanently time-stamped and sealed with Ed25519 at submission — ready for landlords, councils, and insurers.</span>
        </div>
        <div class="trust-item">
          <strong>Your Brand, Your Domain</strong>
          <span>Run the portal on your own web address with your own logo, clear daily AM/PM dispatch, and UK-hosted records you control.</span>
        </div>
        <div class="trust-item">
          <strong>UK Limited Company</strong>
          <span>Engineered and supported by Stefan Carrington (<a href="mailto:stefan@scutarilabs.com">stefan@scutarilabs.com</a>) at ScutariLabs Ltd (Companies House No. 17615840, 128 City Road, London, EC1V 2NX).</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Live Working Portals</span>
        <h2>Try the Gas &amp; Heating demo — or inspect the Fire Risk Assessment portal.</h2>
        <p>Explore day-to-day AM/PM dispatch, offline field capture, and branded PDF outputs with sample data before booking a call.</p>
      </div>
      <div class="grid-2">
        <div class="card card-featured">
          <span class="badge badge-green"><span class="badge-dot"></span>Primary · Gas &amp; Heating Demo</span>
          <h3 class="mt-12">Gas Safety &amp; Plant Room Portal</h3>
          <p class="mt-12">Built for Gas Safe registered domestic and commercial heating contractors, landlords, and local authority gas teams.</p>
          <ul class="check-list">
            <li>Log domestic CP12s, boiler services, and IGEM/G/11 GIUSP warning notices offline</li>
            <li>Run simple AM/PM engineer dispatch and record no-access visits in seconds</li>
            <li>Coordinate external EICR, FRA, and supporting trades (carpenters, builders, multi-traders) via zero-login guest upload links with zero extra seat fees</li>
            <li>Produce branded, tamper-evident PDF certificates for landlords and councils</li>
          </ul>
          <div class="cta-row mt-16">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Try the demo &rarr;</a>
            <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas Safety Details</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>

        <div class="card">
          <span class="badge badge-blue">Secondary · Fire Risk Assessment Demo</span>
          <h3 class="mt-12">Fire Risk Assessment (FRA) Portal</h3>
          <p class="mt-12">Built for UK fire risk assessment firms, block managers, landlords, and housing compliance teams.</p>
          <ul class="check-list">
            <li>Complete full written Type 1–4 FRAs offline (BS 9792:2025 for housing; PAS 79-1:2020 for non-housing)</li>
            <li>Log communal fire door defects, hazard photos, and priority remedial actions</li>
            <li>Coordinate external assessors and supporting remedial trades via zero-login guest upload links with contractor approval and zero extra seat fees</li>
            <li>Close out actions with mandatory before-and-after photos and tamper-evident reports</li>
          </ul>
          <div class="cta-row mt-16">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Try the FRA demo &rarr;</a>
            <a href="/industries/fire-risk-assessments" class="btn btn-secondary btn-sm">FRA Details</a>
          </div>
          {FRA_DEMO_ACCESS_NOTE}
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Built for UK Field Teams</span>
        <h2>Less admin chasing. Clearer proof of work.</h2>
      </div>
      <div class="grid-4">
        <div class="card">
          <h3>Stop Chasing Engineers</h3>
          <p>No more missing photos on WhatsApp or digging through spreadsheets. Track every CP12, boiler service, GIUSP notice, and remedial job in one place.</p>
        </div>
        <div class="card">
          <h3>Always Audit-Ready</h3>
          <p>Give landlords, managing agents, councils, and insurers instant, tamper-evident compliance records without hours of manual chasing.</p>
        </div>
        <div class="card">
          <h3>Simple AM/PM Dispatch</h3>
          <p>Clear daily runs for field engineers, automatic renewal alerts for office staff, and your own branding on your own web domain.</p>
        </div>
        <div class="card">
          <h3>Control Without Lock-In</h3>
          <p>Predictable team pricing with zero forced tier jumps, 30-day rolling terms after your 90-day pilot, and full data export whenever you need it.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="how-buying-works">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">How Buying Works</span>
        <h2>From first demo to live operations in five clear steps.</h2>
        <p>No drawn-out enterprise procurement theatre. Try the software first, speak directly with the founder, and roll out inside 4 weeks (up to 28 working days).</p>
      </div>
      <div class="buying-steps">
        <div class="card buying-step">
          <span class="step-num">01 · DEMO</span>
          <h3>Try the Demo</h3>
          <p>Explore the Gas Safety or FRA portal with sample data to verify day-to-day field capture and dispatch.</p>
        </div>
        <div class="card buying-step">
          <span class="step-num">02 · 20-MIN CALL</span>
          <h3>20-Minute Call</h3>
          <p>Walk through your engineer count, certificate templates, and current admin bottlenecks with Stefan Carrington.</p>
        </div>
        <div class="card buying-step">
          <span class="step-num">03 · PILOT</span>
          <h3>90-Day Pilot</h3>
          <p>Start on a 90-day pilot (moving to 30-day rolling terms) or choose Annual Prepay for 2 months free and £0 setup.</p>
        </div>
        <div class="card buying-step">
          <span class="step-num">04 · SETUP</span>
          <h3>Guided Setup</h3>
          <p>We import your property &amp; renewal CSVs, configure your domain, branded PDFs, and tamper-evident signing.</p>
        </div>
        <div class="card buying-step">
          <span class="step-num">05 · GO-LIVE</span>
          <h3>Team Go-Live</h3>
          <p>Hands-on office and engineer onboarding with full sign-off within 4 weeks (up to 28 working days).</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Pricing Overview (GBP)</span>
        <h2>Straightforward pricing for contractors, FRA firms, and estate teams.</h2>
      </div>
      <div class="grid-2">
        <div class="card card-featured">
          <span class="badge badge-blue">Gas &amp; FRA Contractor Plans</span>
          <h3 class="mt-12">From £299/month ex-VAT</h3>
          <p class="mt-12">Field Core (£299/mo or £2,990/yr), Commercial Ops (£549/mo or £5,490/yr), and Enterprise Fleet (£1,199/mo or £11,990/yr). Start with a 90-day pilot then 30-day rolling terms — or save up to £4,398 in Year 1 with 2 months free &amp; £0 setup on Annual Prepay.</p>
          <div class="card-footer"><a href="/pricing#commercial-tiers">View Commercial Tiers &rarr;</a></div>
        </div>
        <div class="card">
          <span class="badge badge-green">Multi-Module Estate Suites</span>
          <h3 class="mt-12">From £10,950 Setup + £1,450/month</h3>
          <p class="mt-12">Estate Standard (£10,950 setup + £1,450/mo) and Estate Portfolio (£14,500 setup + £1,895/mo) for housing associations, landlords, and managing agents running Gas Safety and FRAs across large estates.</p>
          <div class="card-footer"><a href="/pricing#estate-suites">View Estate Suite Tiers &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
      <p class="text-muted mt-16">Also supporting Housing Associations and Block Management portfolios. <a href="/industries">View all industries &rarr;</a></p>
    </div>
  </section>

  {render_scoping_form("/")}
"""
    return render_page(
        title="ScutariLabs Studio | UK Gas Safety & FRA Compliance Software",
        description="Compliance. Verified. Offline CP12s, boiler servicing, GIUSP notices, AM/PM dispatch, and BS 9792:2025 / PAS 79-1:2020 FRAs with tamper-evident records.",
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
        <span class="eyebrow">ScutariLabs Compliance Engine</span>
        <h1>One clear compliance portal for your office, your engineers, and your clients.</h1>
        <p class="lead">
          Built for Gas Safe registered heating contractors and UK fire risk assessors. Replace WhatsApp chasing and messy spreadsheets with simple AM/PM dispatch, offline site capture, and tamper-evident PDFs on your own branded domain.
        </p>
        <div class="cta-row">
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
        </div>
        {DEMO_SANDBOX_NOTE}
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>Works Offline Anywhere</strong>
          <span>Engineers complete checks, take photos, and collect signatures in basements or stairwells — nothing is lost when signal drops.</span>
        </div>
        <div class="trust-item">
          <strong>Tamper-Evident Proof</strong>
          <span>Every submitted certificate and FRA report is permanently time-stamped and sealed so post-submission alterations are detectable.</span>
        </div>
        <div class="trust-item">
          <strong>Your Brand &amp; Domain</strong>
          <span>Give landlords, councils, and managing agents instant access to live certificates under your own logo and web address.</span>
        </div>
        <div class="trust-item">
          <strong>UK-Hosted &amp; Yours to Export</strong>
          <span>Your compliance records stay safely hosted in the UK with zero third-party trackers and full export if you ever leave.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Built for Day-to-Day Operations</span>
        <h2>How the Compliance Engine removes daily admin headaches.</h2>
        <p>Everything your office staff, field engineers, and clients need — without bloated menus or complicated software setup.</p>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Area</th>
              <th>The Headache It Solves</th>
              <th>What Your Team Gets</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="td-strong">1. AM/PM Dispatch &amp; Renewals</td>
              <td>Chasing engineers on WhatsApp and tracking due dates in spreadsheets</td>
              <td>Clear AM/PM job boards, automatic annual renewal alerts, and time-stamped no-access records in one place.</td>
            </tr>
            <tr>
              <td class="td-strong">2. Offline Site Capture</td>
              <td>Losing forms in zero-signal plant rooms or re-typing notes back at the office</td>
              <td>Fast mobile web forms for CP12s, boiler services, GIUSP notices, and written Type 1–4 FRAs that sync automatically.</td>
            </tr>
            <tr>
              <td class="td-strong">3. Audit-Ready Proof of Work</td>
              <td>Hours of manual admin pulling together evidence for landlords, councils, or insurers</td>
              <td>Instant branded PDFs, mandatory before-and-after remedial photos, tamper-evident sealing, and one-click audit folders.</td>
            </tr>
            <tr>
              <td class="td-strong">4. Branded Client Portals</td>
              <td>Constantly emailing missing PDFs and being locked into rigid software contracts</td>
              <td>Your own domain, read-only client portals, accounting sync (Xero/Sage/QuickBooks configured at onboarding), UK hosting, and full data export on exit.</td>
            </tr>
            <tr>
              <td class="td-strong">5. Partner Trade Guest Uploads</td>
              <td>Paying extra seat fees or chasing subcontractors on WhatsApp for certs, photos, and invoices</td>
              <td>Scoped 7-day WhatsApp/email upload links for EICR, FRA, and supporting trades (carpenters, builders, multi-traders) with PDF + camera photo uploads, contractor approval gating, private internal invoices, and zero extra seat fees.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="modules">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Compliance Workflows</span>
        <h2>Start with Gas Safety or Fire Risk Assessments — expand only if you need to.</h2>
      </div>

      <div data-tabs>
        <div class="tabs-nav" role="tablist" aria-label="Compliance workflows">
          <button class="tab-btn" type="button" role="tab" id="tab-gas" aria-controls="panel-gas" aria-selected="true" tabindex="0">1. Gas Safety &amp; Plant</button>
          <button class="tab-btn" type="button" role="tab" id="tab-fra" aria-controls="panel-fra" aria-selected="false" tabindex="-1">2. Fire Risk Assessments (FRA)</button>
          <button class="tab-btn" type="button" role="tab" id="tab-awaab" aria-controls="panel-awaab" aria-selected="false" tabindex="-1">3. Housing Associations</button>
          <button class="tab-btn" type="button" role="tab" id="tab-block" aria-controls="panel-block" aria-selected="false" tabindex="-1">4. Block &amp; Estate Management</button>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-gas" aria-labelledby="tab-gas">
          <span class="badge badge-green"><span class="badge-dot"></span>Primary Workstream · Live Demo</span>
          <h3 class="mt-12">Gas Safety &amp; Non-Domestic Plant Rooms</h3>
          <p class="mt-12">Built for Gas Safe registered contractors. Manage domestic CP12 landlord certificates, boiler servicing, unsafe-situation warning notices (IGEM/G/11 GIUSP), 8-week boiler room audits, commercial CP17/CP42 records, and time-stamped no-access logs — all tied to a simple AM/PM dispatch board.</p>
          <div class="cta-row mt-16">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Try the demo &rarr;</a>
            <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas Safety Details</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-fra" aria-labelledby="tab-fra" hidden>
          <span class="badge badge-blue">Secondary Workstream · Live Demo</span>
          <h3 class="mt-12">Fire Risk Assessments (FRA) &amp; Fire Safety</h3>
          <p class="mt-12">Complete full written Type 1–4 Fire Risk Assessments structured around BS 9792:2025 for housing premises (which superseded PAS 79-2:2020), PAS 79-1:2020 for non-housing premises, and Building Safety Act s.156, plus communal fire door checks and photographic remedial close-out.</p>
          <div class="cta-row mt-16">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Try the FRA demo &rarr;</a>
            <a href="/industries/fire-risk-assessments" class="btn btn-secondary btn-sm">FRA Details</a>
          </div>
          {FRA_DEMO_ACCESS_NOTE}
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-awaab" aria-labelledby="tab-awaab" hidden>
          <span class="badge badge-amber">Wider Estate Suite · Industries</span>
          <h3 class="mt-12">Housing Associations &amp; Social Landlords</h3>
          <p class="mt-12">Bring Gas Safety and written BS 9792:2025 housing FRAs together with Awaab&#39;s Law Phase 2 deadline tracking, tenant summary records, and optional water hygiene, electrical, and asbestos registers on one clear portfolio dashboard.</p>
          <div class="cta-row mt-16">
            <a href="/industries/housing-associations" class="btn btn-secondary btn-sm">View Housing Workflow &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-block" aria-labelledby="tab-block" hidden>
          <span class="badge badge-blue">Wider Estate Suite · Industries</span>
          <h3 class="mt-12">BTR, PBSA &amp; Block Managing Agents</h3>
          <p class="mt-12">Keep written BS 9792:2025 housing FRAs, 28-day Building Assessment Certificate folders, Residential PEEPs, communal boiler plant checks, and water hygiene logs organised for freeholders and resident management companies.</p>
          <div class="cta-row mt-16">
            <a href="/industries/block-management" class="btn btn-secondary btn-sm">View Block Management Workflow &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Next Steps</span>
        <h2>Clear pricing for business owners. Full technical detail for IT reviews.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <h3>Straightforward GBP Pricing</h3>
          <p>Start with Field Core from £299/month ex-VAT, Commercial Ops at £549/month, Enterprise Fleet at £1,199/month, or Multi-Module Estate Suites for large portfolios.</p>
          <div class="card-footer"><a href="/pricing">View GBP Pricing &rarr;</a></div>
        </div>
        <div class="card">
          <h3>Security &amp; IT Procurement Pack</h3>
          <p>Need technical architecture details, UK hosting information, tamper-evident signing specs, or UK GDPR DPA/DPIA documentation for your IT or DPO review?</p>
          <div class="card-footer"><a href="/security">Security &amp; Trust Center &rarr;</a></div>
        </div>
      </div>
    </div>
  </section>

  {render_scoping_form("/engine")}
"""
    return render_page(
        title="Compliance Engine | Gas Safety & FRA Portal | ScutariLabs",
        description="Offline field capture, AM/PM dispatch, branded portals, and tamper-evident records for UK Gas Safety contractors and Fire Risk Assessments.",
        canonical_path="/engine",
        body_html=body,
        active_path="/engine",
        has_local_scope=True,
    )


def build_pricing():
    pricing_grid_html = render_pricing_section_body(
        show_full_features=True,
        cta_href="#scope",
        section_instance_id="pricing-main",
    )
    comparison_html = render_comparison_matrix_html()
    faqs_html = render_pricing_faqs_html()

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Pricing (UK GBP · ex-VAT)</span>
        <h1>Predictable commercial pricing with zero per-user cliffs.</h1>
        <p class="lead">
          Three clear tiers for UK gas and FRA teams — <strong>Field Core (£299/mo)</strong>, <strong>Commercial Ops (£549/mo)</strong>, and <strong>Enterprise Fleet (£1,199/mo)</strong> — with <strong>2 months free + £0 setup</strong> on Annual Prepay (save up to £4,398 in Year 1), plus Multi-Module Estate Suites for duty-holders.
        </p>
        <div class="cta-row">
          <a href="/demo" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
        </div>
        {DEMO_SANDBOX_NOTE}
      </div>
    </div>
  </section>

  <section class="section" id="commercial-tiers">
    <div id="banded-saas"></div>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Path 1 · UK Gas &amp; Commercial Compliance Tiers</span>
        <h2>Field Core, Commercial Ops &amp; Enterprise Fleet.</h2>
        <p>Start with a 90-day pilot moving to 30-day rolling terms, or lock in Annual Prepay to receive 2 months free and 100% waived white-glove onboarding &amp; CSV migration.</p>
      </div>

{pricing_grid_html}
    </div>
  </section>

  <section class="section-subtle" id="compare-features">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Full Feature Comparison</span>
        <h2>Every seat limit, portal boundary &amp; architecture tier at a glance.</h2>
        <p>Clear separation between UK-hosted isolated tenancy (Field Core &amp; Commercial Ops) and optional dedicated single-tenant UK hosting (Enterprise Fleet).</p>
      </div>

{comparison_html}
    </div>
  </section>

  <section class="section" id="estate-suites">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Path 2 · Multi-Module Estate Suites</span>
        <h2>Housing Associations, BTR/PBSA &amp; Block Managing Agents.</h2>
        <p>Unifying Gas Safety, s.156 Fire Risk Assessments (BS 9792:2025 housing &amp; PAS 79-1:2020 non-housing), Awaab&#39;s Law Phase 2, and ACOP L8 Water Hygiene. Implementation billed 40% / 40% / 20% on delivery milestones, followed by ongoing monthly platform operations on 30-day rolling notice.</p>
      </div>

      <div class="grid-3">
        <div class="card">
          <span class="badge">Up to 1,000 Units / 10 Blocks</span>
          <h3 class="mt-12">Estate Standard</h3>
          <div class="mt-12"><span class="price-amount">£1,450</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£10,950 setup (£4,380 / £4,380 / £2,190) · ex-VAT</div>
          <div class="price-meta">Yr 1: £28,350 · Yr 2+: £17,400/yr · 3-Yr: £63,150</div>
          <ul class="check-list">
            <li>2–3 unified statutory modules on isolated UK DB</li>
            <li>Unlimited free subcontractor certificate uploads</li>
            <li>Unlimited free board, freeholder &amp; RMC portals</li>
            <li>Webhook / Xero / Sage sync (configured during onboarding)</li>
            <li>UK GDPR DPA &amp; DPIA Technical Input Brief</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block" data-select-tier="estate_standard">Book a 20-minute call</a></div>
        </div>

        <div class="card card-featured">
          <span class="badge badge-blue">Recommended · 1,001–5,000 Units / 11–25 Blocks</span>
          <h3 class="mt-12">Estate Portfolio</h3>
          <div class="mt-12"><span class="price-amount">£1,895</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£14,500 setup (£5,800 / £5,800 / £2,900) · ex-VAT</div>
          <div class="price-meta">Yr 1: £37,240 · Yr 2+: £22,740/yr · 3-Yr: £82,720</div>
          <ul class="check-list">
            <li>Full statutory stack (Gas, FRA, Awaab&#39;s, BAC/PEEPs, L8)</li>
            <li>Two-way HMS / CAFM / ERP sync (configured on request)</li>
            <li>Unlimited free subcontractor &amp; stakeholder portals</li>
            <li>One-click BSR Golden Thread &amp; RSH ZIP exports</li>
            <li>UK GDPR DPA &amp; DPIA Technical Input Brief</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-primary btn-block" data-select-tier="estate_portfolio">Book a 20-minute call</a></div>
        </div>

        <div class="card">
          <span class="badge">5,000+ Units or 25+ Sites</span>
          <h3 class="mt-12">Enterprise Custom</h3>
          <div class="mt-12"><span class="price-amount">Scoped</span></div>
          <div class="price-meta">Tailored implementation &amp; SLA</div>
          <ul class="check-list">
            <li>Microsoft Entra ID / SAML SSO</li>
            <li>Multi-entity &amp; fund-level logical isolation</li>
            <li>Optional dedicated single-tenant UK AWS/Azure hosting</li>
            <li>Custom statutory workflow &amp; ERP engineering</li>
            <li>Dedicated enterprise SLA &amp; MSA</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block" data-select-tier="enterprise_custom">Book a 20-minute call</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  <section class="section-subtle" id="pricing-faq">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">Pricing &amp; Commercial FAQs</span>
        <h2>Five key commercial questions.</h2>
      </div>
      <div class="faq-list">
{faqs_html}
      </div>
    </div>
  </section>

  {render_scoping_form("/pricing")}
"""
    return render_page(
        title="Pricing (UK GBP) | ScutariLabs Studio",
        description="UK GBP ex-VAT pricing: Field Core (£299/mo), Commercial Ops (£549/mo), Enterprise Fleet (£1,199/mo), and Multi-Module Estate Suites.",
        canonical_path="/pricing",
        body_html=body,
        active_path="/pricing",
        has_local_scope=True,
        extra_schemas=[SOFTWARE_OFFERS_SCHEMA],
    )


def build_demo():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Live Working Portals · Gas Safety &amp; FRA</span>
        <h1>Try the Gas Safety and Fire Risk Assessment demos.</h1>
        <p class="lead">
          See how your office staff, field engineers, and clients use the Compliance Engine day to day. Start with the Gas &amp; Heating sandbox (primary) or inspect the Fire Risk Assessment sandbox (secondary).
        </p>
        <div class="cta-row">
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Try the demo (Gas) &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
        </div>
        {DEMO_SANDBOX_NOTE}
      </div>
    </div>
  </section>

  <section class="section" id="gas-demo">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Live Demo 01 · Primary · Gas Safety &amp; Plant Rooms</span>
          <h2>Gas Safety, CP12 &amp; Plant Room Portal.</h2>
          <p class="lead mt-12">
            Built for Gas Safe registered contractors. Test offline CP12 capture, unsafe-situation warning notices (IGEM/G/11 GIUSP), AM/PM engineer dispatch, 8-week boiler room audits, and branded landlord PDFs in your browser.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>

      <div class="grid-4 mt-32">
        <div class="card"><span class="step-num">01</span><h3>CP12 &amp; Boiler Checks</h3><p>Complete appliance checks, flue readings, and customer signatures cleanly — even without mobile signal.</p></div>
        <div class="card"><span class="step-num">02</span><h3>GIUSP Warning Notices</h3><p>Raise an Immediately Dangerous or At Risk notice on site and trigger an instant office alert.</p></div>
        <div class="card"><span class="step-num">03</span><h3>AM/PM Dispatch</h3><p>Allocate daily engineer runs, log 8-week plant room checks, and see upcoming renewals at a glance.</p></div>
        <div class="card"><span class="step-num">04</span><h3>Audit-Ready PDFs</h3><p>Export clear, branded landlord certificates sealed with a permanent, tamper-evident timestamp.</p></div>
      </div>
    </div>
  </section>

  <section class="section-subtle" id="fra-demo">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Live Demo 02 · Secondary · Fire Risk Assessments (FRA)</span>
          <h2>Fire Risk Assessment &amp; Remedial Portal.</h2>
          <p class="lead mt-12">
            Test full written Type 1–4 Fire Risk Assessments (structured around BS 9792:2025 for housing and PAS 79-1:2020 for non-housing premises), communal fire door inspections, photographic remedial close-out, and branded building reports.
          </p>
          <div class="cta-row">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Try the FRA demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book a 20-minute call</a>
          </div>
          {FRA_DEMO_ACCESS_NOTE}
        </div>
        {FRA_PORTAL_MOCKUP}
      </div>

      <div class="grid-4 mt-32">
        <div class="card"><span class="step-num">01</span><h3>Written Type 1–4 FRAs</h3><p>Capture structured site findings and compartmentation notes offline in stairwells and plant areas.</p></div>
        <div class="card"><span class="step-num">02</span><h3>Fire Door &amp; Hazard Logs</h3><p>Record communal fire door checks, defects, and tagged photo evidence without losing track of issues.</p></div>
        <div class="card"><span class="step-num">03</span><h3>Remedial Close-Out</h3><p>Assign priority actions with target dates and require before-and-after photos before sign-off.</p></div>
        <div class="card"><span class="step-num">04</span><h3>Audit-Ready Reports</h3><p>Generate clear, branded, tamper-evident FRA PDFs ready to share with landlords, councils, and insurers.</p></div>
      </div>
    </div>
  </section>

  {render_scoping_form("/demo", heading="See this with your own company branding")}
"""
    return render_page(
        title="Live Gas Safety & FRA Demos | ScutariLabs Studio",
        description="Try the live ScutariLabs Gas Safety & Plant Room portal and Fire Risk Assessment (FRA) portal using sample data, or book a 20-minute call.",
        canonical_path="/demo",
        body_html=body,
        active_path="/demo",
        has_local_scope=True,
    )


def build_security():
    manifest_json = """{
  "schema": "scutari.verification.v1",
  "sample_data": true,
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

    procurement_form = render_short_enquiry_form(
        section_id="procurement-pack",
        source_tag="[Procurement Pack: /security]",
        subject_line="ScutariLabs DPA & DPIA Pack Request",
        eyebrow="IT &amp; DPO Desk",
        heading="Request the UK GDPR DPA &amp; DPIA Technical Input Brief",
        subtitle="Delivered within 1 UK business day by ScutariLabs Ltd for buyer IT and data-protection reviews.",
        button_label="Request DPA &amp; DPIA Brief &rarr;",
        direct_email="security@scutarilabs.com",
        direct_email_label="Security desk:",
        section_class="section",
    )

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Security &amp; Trust Center</span>
          <h1>Isolated tenancy, Ed25519 verification, and zero outbound telemetry.</h1>
          <p class="lead">
            Architectural transparency built for UK IT security reviews, DPO Data Protection Impact Assessments (DPIAs), and tamper-evident record retention across Gas Safety, Fire Risk Assessments, Housing, and Block Management.
          </p>
          <div class="cta-row">
            <a href="/demo" class="btn btn-primary btn-lg">Try the demo &rarr;</a>
            <a href="#procurement-pack" class="btn btn-secondary btn-lg">Book a 20-minute call / DPA Pack</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-green"><span class="badge-dot"></span>Procurement Quick-Reference</span>
          <h2 class="card-h3 mt-12">ScutariLabs Ltd</h2>
          <ul class="check-list">
            <li><strong>Company No.:</strong> 17615840 (England &amp; Wales)</li>
            <li><strong>Registered Office:</strong> 128 City Road, London, EC1V 2NX</li>
            <li><strong>Founder &amp; Director:</strong> Stefan Carrington (<a href="mailto:stefan@scutarilabs.com">stefan@scutarilabs.com</a>)</li>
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
        <h2>Three-step tamper-evident sealing at point of submission.</h2>
      </div>
      <div class="grid-3 mb-24">
        <div class="card"><span class="step-num">01 · FREEZE</span><h3>Canonical Payload Lock</h3><p>Submitted form fields, UTC timestamps, and photo hashes are canonicalised on record lock.</p></div>
        <div class="card"><span class="step-num">02 · SIGN</span><h3>SHA-256 &amp; Ed25519 Seal</h3><p>Both raw payload and generated PDF are SHA-256 hashed and signed with the tenant Ed25519 key.</p></div>
        <div class="card"><span class="step-num">03 · VERIFY</span><h3>Offline Manifest Audit</h3><p>Exported ZIP bundles include the JSON manifest and public key for independent offline verification.</p></div>
      </div>
      <h3 class="mb-16">Sample data · <span class="mono">ed25519_verification_manifest.json</span></h3>
      <pre class="code-block">{manifest_json}</pre>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Infrastructure &amp; Tenancy Control Matrix</span>
        <h2>Isolated UK tenancy by default, with dedicated single-tenant Enterprise options.</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Control</th><th>Implementation</th></tr>
          </thead>
          <tbody>
            <tr><td class="td-strong">UK Tenancy &amp; Data Residency</td><td>UK-hosted isolated PostgreSQL tenancy in London (<code>eu-west-2</code>) on Field Core &amp; Commercial Ops; optional dedicated single-tenant UK hosting architecture on Enterprise Fleet &amp; Estate Suites.</td></tr>
            <tr><td class="td-strong">Transport &amp; Rest Encryption</td><td>TLS 1.3 with HSTS in transit; AES-256 encryption at rest across storage and daily backups.</td></tr>
            <tr><td class="td-strong">Least-Privilege RBAC</td><td>Scoped roles for Admins, Dispatchers, Field Staff, Read-Only Stakeholders, and Subcontractor Magic Links.</td></tr>
            <tr><td class="td-strong">Offline Draft Auto-Flush</td><td>Local offline drafts flush automatically from browser storage upon confirmed server sync.</td></tr>
            <tr><td class="td-strong">Zero Outbound Telemetry</td><td>Zero third-party analytics, ad pixels, session replay scripts, or external font CDNs on page load.</td></tr>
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
            <tr><td class="td-strong">Supabase (AWS)</td><td>UK-hosted isolated PostgreSQL &amp; object storage (optional dedicated single-tenant on Enterprise Fleet)</td><td>London (<code>eu-west-2</code>) / EEA</td></tr>
            <tr><td class="td-strong">Cloudflare, Inc.</td><td>Edge TLS 1.3, Workers runtime, DNS &amp; DDoS mitigation</td><td>UK / Global Edge (transit only)</td></tr>
            <tr><td class="td-strong">Stripe / Monzo Business</td><td>Commercial invoicing &amp; B2B payment settlement</td><td>UK / EEA (billing metadata only)</td></tr>
            <tr><td class="td-strong">FormSubmit</td><td>Website enquiry form delivery relay on <code>scutarilabs.com</code> only (never used inside client portals)</td><td>Enquiry form submissions only</td></tr>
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
          <p class="mt-12">We do not fabricate ISO 27001, SOC 2, or Cyber Essentials badges, and we never claim official government, BSI, or regulator endorsement.</p>
          <ul class="check-list">
            <li><strong>Confirmed Breach Notification:</strong> Within 24 hours</li>
            <li><strong>Disclosure Acknowledgement:</strong> Within 24 business hours (<a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a>)</li>
            <li><strong>Exit Deletion:</strong> Certified permanent destruction within 30 calendar days</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

{procurement_form}
"""
    return render_page(
        title="Security & Trust Center | ScutariLabs Studio",
        description="Ed25519 tamper-evident verification, London (eu-west-2) UK PostgreSQL tenancy, zero outbound telemetry, and UK GDPR DPA/DPIA documentation.",
        canonical_path="/security",
        body_html=body,
        active_path="/security",
        has_local_scope=False,
    )


def build_labs():
    sdk_form = render_short_enquiry_form(
        section_id="sdk-inquiry",
        source_tag="[SDK Inquiry: /labs]",
        subject_line="ScutariLabs SDK Licensing Enquiry",
        eyebrow="Commercial SDK Desk (GBP)",
        heading="Request ScutariCore or Scutari Audio Core Licensing",
        subtitle="Leave your details to discuss flat annual GBP licensing for ScutariCore or Scutari Audio Core.",
        button_label="Request SDK Licensing Info &rarr;",
        direct_email="admin@scutarilabs.com",
        direct_email_label="Or email",
        section_class="section",
    )

    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Labs · Cryptographic &amp; Edge R&amp;D</span>
          <h1>Zero-cloud R&amp;D backing the Compliance Engine.</h1>
          <p class="lead">
            Our offline Ed25519 signing, local SQLCipher vaults, and zero-telemetry engineering discipline are also shipped in our commercial SDKs and standalone Google Play apps.
          </p>
        </div>
        <div class="card card-featured">
          <span class="badge badge-blue">Looking for Compliance Software?</span>
          <h2 class="card-h3 mt-12">ScutariLabs Studio Compliance Engine</h2>
          <p class="mt-12">Explore our flagship UK Gas Safety, Fire Risk Assessment, and residential estate compliance platform.</p>
          <div class="cta-row mt-16">
            <a href="/demo" class="btn btn-primary btn-sm">Try the demo &rarr;</a>
            <a href="/pricing#scope" class="btn btn-secondary btn-sm">Book a 20-minute call</a>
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

{sdk_form}
"""
    return render_page(
        title="Labs | Cryptographic SDKs & Zero-Cloud R&D | ScutariLabs",
        description="Labs by ScutariLabs: ScutariCore and Scutari Audio Core commercial SDKs (GBP licensing) plus zero-cloud Google Play apps Travel Safe AI and RoomClear.",
        canonical_path="/labs",
        body_html=body,
        active_path="/labs",
        has_local_scope=False,
    )
