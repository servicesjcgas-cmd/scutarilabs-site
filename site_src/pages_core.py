from site_src.layout import (
    DEMO_LOGIN_MAILTO,
    DEMO_SANDBOX_NOTE,
    DEMO_URL,
    FORM_ACTION,
    FORM_AJAX,
    FRA_DEMO_ACCESS_NOTE,
    FRA_DEMO_LOGIN_MAILTO,
    FRA_DEMO_URL,
    GAS_DEMO_ACCESS_NOTE,
    GAS_DEMO_LOGIN_MAILTO,
    SOFTWARE_OFFERS_SCHEMA,
    VAT_NOTE_HTML,
    render_page,
    render_scoping_form,
)
from site_src.pricing_config import (
    render_comparison_matrix_html,
    render_pricing_faqs_html,
    render_pricing_section_body,
)

GAS_PORTAL_MOCKUP = """
      <div class="browser-frame" aria-label="Live Gas Safety &amp; Plant Room Portal preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">portal.yourcompany.co.uk/gas-safety</div>
          <span class="badge badge-green"><span class="badge-dot"></span>Tamper-Proof Seal</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi">
              <div class="mock-kpi-val">99.4%</div>
              <div class="mock-kpi-lbl">CP12s In-Date</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val">14 / 16</div>
              <div class="mock-kpi-lbl">AM/PM Jobs Done</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val" style="color: var(--status-alert);">1 Alert</div>
              <div class="mock-kpi-lbl">GIUSP Isolated</div>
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
            <span><strong>Audit-Ready Proof:</strong> Time-stamped &amp; Tamper-Evident</span>
            <span class="mono">Verified Record</span>
          </div>
        </div>
      </div>"""

FRA_PORTAL_MOCKUP = """
      <div class="browser-frame" aria-label="Live Fire Risk Assessment Portal preview">
        <div class="browser-chrome">
          <div class="chrome-dots" aria-hidden="true"><span></span><span></span><span></span></div>
          <div class="chrome-url">portal.yourcompany.co.uk/fire-risk-assessments</div>
          <span class="badge badge-green"><span class="badge-dot"></span>s.156 Audit-Ready</span>
        </div>
        <div class="browser-body">
          <div class="mock-kpi-grid">
            <div class="mock-kpi">
              <div class="mock-kpi-val">Type 1–4</div>
              <div class="mock-kpi-lbl">Written FRAs</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val" style="color: var(--status-alert);">4 High</div>
              <div class="mock-kpi-lbl">Remedials Open</div>
            </div>
            <div class="mock-kpi">
              <div class="mock-kpi-val" style="color: var(--status-verified);">100%</div>
              <div class="mock-kpi-lbl">Fire Doors Checked</div>
            </div>
          </div>

          <div class="mock-row">
            <div>
              <div class="mock-title">Written Fire Risk Assessment · Meridian House</div>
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
            <span><strong>Audit-Ready Proof:</strong> Before/After Photo Close-Out</span>
            <span class="mono">Verified Record</span>
          </div>
        </div>
      </div>"""


def build_home():
    body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">ScutariLabs Studio · Gas Safety &amp; Fire Risk Assessments</span>
          <h1>Compliance. Verified.</h1>
          <p class="lead">
            Stop chasing engineers on WhatsApp and digging through spreadsheets. Manage every CP12, boiler service, Fire Risk Assessment, and remedial action in one branded portal — built for UK gas contractors, fire risk assessors, landlords, local authorities, and property managers.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Gas Demo &rarr;</a>
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Launch FRA Demo &rarr;</a>
            <a href="#scope" class="btn btn-secondary btn-lg">Book Scoping Call</a>
          </div>
          {DEMO_SANDBOX_NOTE}
        </div>
        {GAS_PORTAL_MOCKUP}
      </div>

      <div class="trust-strip">
        <div class="trust-item">
          <strong>Works Without Signal</strong>
          <span>Complete inspections, photos, and signatures in basement plant rooms and concrete stairwells — everything syncs automatically once back online.</span>
        </div>
        <div class="trust-item">
          <strong>Always Audit-Ready</strong>
          <span>Every certificate and FRA report is permanently time-stamped and tamper-evident the moment it&#39;s submitted — ready for landlords, councils, and insurers.</span>
        </div>
        <div class="trust-item">
          <strong>Your Brand, Your Domain</strong>
          <span>Run the portal on your own web address with your own logo, clear daily AM/PM dispatch, and UK-hosted records you control.</span>
        </div>
        <div class="trust-item">
          <strong>No Vendor Lock-In</strong>
          <span>Start with a 90-day pilot then move to 30-day rolling terms, with full export of every PDF and record whenever you need it.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Live Working Portals</span>
        <h2>Try the Gas Safety and Fire Risk Assessment demos.</h2>
        <p>See how simple day-to-day dispatch, offline field capture, and client reporting feel before committing to a rollout. Both test portals require login details — email us for instant access.</p>
      </div>
      <div class="grid-2">
        <div class="card card-featured">
          <span class="badge badge-green"><span class="badge-dot"></span>Live Demo · Gas Safety</span>
          <h3 class="mt-12">Gas Safety &amp; Plant Room Portal</h3>
          <p class="mt-12">Built for domestic and commercial gas teams, landlords, and local authority heating teams.</p>
          <ul class="check-list">
            <li>Log domestic CP12s, boiler services, and unsafe-situation (GIUSP) notices offline</li>
            <li>Run simple AM/PM engineer dispatch and record no-access visits in seconds</li>
            <li>Produce branded, tamper-evident PDF certificates for landlords and councils</li>
          </ul>
          <div class="cta-row mt-16">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Launch Live Gas Demo &rarr;</a>
            <a href="/demo#gas-demo" class="btn btn-secondary btn-sm">Walkthrough Guide</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>

        <div class="card card-featured">
          <span class="badge badge-green"><span class="badge-dot"></span>Live Demo · Fire Safety</span>
          <h3 class="mt-12">Fire Risk Assessment (FRA) Portal</h3>
          <p class="mt-12">Built for fire risk assessment practices, block managers, landlords, and housing teams.</p>
          <ul class="check-list">
            <li>Complete full written Type 1–4 Fire Risk Assessments on site with zero mobile signal</li>
            <li>Log communal fire door defects, hazard photos, and priority remedial actions</li>
            <li>Close out actions with mandatory before-and-after photos and export audit-ready reports</li>
          </ul>
          <div class="cta-row mt-16">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Launch Live FRA Demo &rarr;</a>
            <a href="/demo#fra-demo" class="btn btn-secondary btn-sm">Walkthrough Guide</a>
          </div>
          {FRA_DEMO_ACCESS_NOTE}
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Two Active Workstreams</span>
        <h2>Purpose-built for UK Gas Safety and Fire Risk Assessments.</h2>
        <p>Focused strictly on what gas contractors, fire risk assessors, landlords, local authorities, and property managers need every day.</p>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">Gas Contractors · Landlords · Councils</span>
          <h3 class="mt-12">Gas Safety &amp; Plant Rooms</h3>
          <p class="mt-12">Replace paper pads, WhatsApp chasing, and scattered spreadsheets. Manage domestic CP12 landlord checks, boiler services, unsafe-situation notices (GIUSP), 8-week boiler room audits, and commercial CP17/CP42 certificates with clear AM/PM dispatch.</p>
          <div class="card-footer"><a href="/industries/gas-heating">Explore Gas Safety &rarr;</a></div>
        </div>
        <div class="card">
          <span class="badge badge-blue">FRA Practices · Block &amp; Property Managers</span>
          <h3 class="mt-12">Fire Risk Assessments (FRA)</h3>
          <p class="mt-12">Produce clear written Type 1–4 Fire Risk Assessments (structured around PAS 79 and Building Safety Act s.156), log communal fire door inspections, and track remedial actions through to verified before-and-after photo sign-off.</p>
          <div class="card-footer"><a href="/industries/fire-risk-assessments">Explore Fire Risk Assessments &rarr;</a></div>
        </div>
      </div>
      <p class="text-muted mt-24">Looking for additional residential or multi-discipline estate compliance workflows? <a href="/industries">View all industries &rarr;</a></p>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Built for Real-World Operations</span>
        <h2>Less admin chasing. Clearer proof of work.</h2>
      </div>
      <div class="grid-4">
        <div class="card">
          <h3>Stop Chasing Engineers</h3>
          <p>No more missing photos on WhatsApp or digging through spreadsheets. Track every CP12, boiler service, FRA inspection, and remedial action in one place.</p>
        </div>
        <div class="card">
          <h3>Always Audit-Ready</h3>
          <p>Give local authorities, landlords, insurers, and housing teams instant, clear compliance records and time-stamped proof of work without hours of manual admin.</p>
        </div>
        <div class="card">
          <h3>Easier Day-to-Day Ops</h3>
          <p>Simple AM/PM job dispatch for field teams, clear visibility of due dates for office staff, and your own branding on your own web domain.</p>
        </div>
        <div class="card">
          <h3>Control Without Lock-In</h3>
          <p>Predictable team pricing with zero forced tier jumps, free read-only client portals on Commercial Ops+, 30-day rolling terms after your pilot, and full data export.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Guided Rollout</span>
        <h2>Live with your team in 4 weeks (up to 28 working days).</h2>
      </div>
      <div class="grid-3">
        <div class="card">
          <span class="step-num">WEEK 1</span>
          <h3>Setup &amp; Property Import</h3>
          <p>We map your certificates and FRA forms, import your existing property and renewal lists, and connect your custom domain.</p>
        </div>
        <div class="card">
          <span class="step-num">WEEKS 2–3</span>
          <h3>Portal Build &amp; Field Testing</h3>
          <p>We configure your branded PDFs, office dispatch views, and tamper-proof signing, then test offline field capture with your workflows.</p>
        </div>
        <div class="card">
          <span class="step-num">WEEK 4 · TO DAY 28</span>
          <h3>Team Training &amp; Go-Live</h3>
          <p>Hands-on training for office staff and engineers, final sign-off, and a smooth switchover to live operations.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section-subtle">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Pricing Overview (GBP)</span>
        <h2>Straightforward pricing for contractors, landlords, and property teams.</h2>
      </div>
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-blue">Gas &amp; FRA Team Plans</span>
          <h3 class="mt-12">From £299/month ex-VAT</h3>
          <p class="mt-12">Field Core (£299/mo), Commercial Ops (£549/mo), and Enterprise Fleet (£1,199/mo). Start with a 90-day pilot then move to 30-day rolling terms — or save up to £4,398 with 2 months free &amp; £0 setup on Annual Prepay.</p>
          <div class="card-footer"><a href="/pricing#commercial-tiers">View Commercial Tiers &rarr;</a></div>
        </div>
        <div class="card card-featured">
          <span class="badge badge-green">Portfolio &amp; Estate Suites</span>
          <h3 class="mt-12">From £10,950 Setup + £1,450/month</h3>
          <p class="mt-12">For landlords, local authorities, and property managers running Gas Safety and Fire Risk Assessments across large estates, with unlimited free contractor uploads and client portals.</p>
          <div class="card-footer"><a href="/pricing#estate-suites">View Estate Suite Tiers &rarr;</a></div>
        </div>
      </div>
      {VAT_NOTE_HTML}
    </div>
  </section>

  {render_scoping_form("/", active_only=True)}
"""
    return render_page(
        title="ScutariLabs Studio | Compliance. Verified.",
        description="Compliance. Verified. Simple offline field capture, AM/PM dispatch, and audit-ready records for UK Gas Safety and Fire Risk Assessments (FRA).",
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
          Built for UK gas contractors, fire risk assessors, landlords, local authorities, and property managers. Replace WhatsApp chasing and messy spreadsheets with simple AM/PM job dispatch, offline site capture, and audit-ready PDFs on your own branded domain.
        </p>
        <div class="cta-row">
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Gas Demo &rarr;</a>
          <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg">Launch FRA Demo &rarr;</a>
          <a href="#scope" class="btn btn-secondary btn-lg">Book Scoping Call</a>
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
          <span>Every submitted certificate and FRA report is permanently time-stamped and sealed so records cannot be quietly altered later.</span>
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
              <td>Your own domain, read-only client portals, Xero/Sage/QuickBooks invoicing sync, UK hosting, and full data export on exit.</td>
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
          <span class="badge badge-green"><span class="badge-dot"></span>Active Workstream · Live Demo Available</span>
          <h3 class="mt-12">Gas Safety &amp; Non-Domestic Plant Rooms</h3>
          <p class="mt-12">Manage domestic CP12 landlord certificates, boiler servicing, unsafe-situation warning notices (GIUSP), 8-week boiler room audits, commercial CP17/CP42 records, and time-stamped no-access logs — all tied to a simple AM/PM dispatch board.</p>
          <div class="cta-row mt-16">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Launch Gas Demo &rarr;</a>
            <a href="/industries/gas-heating" class="btn btn-secondary btn-sm">Gas Safety Details</a>
          </div>
          {GAS_DEMO_ACCESS_NOTE}
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-fra" aria-labelledby="tab-fra" hidden>
          <span class="badge badge-green"><span class="badge-dot"></span>Active Workstream · Live Demo Available</span>
          <h3 class="mt-12">Fire Risk Assessments (FRA) &amp; Fire Safety</h3>
          <p class="mt-12">Complete full written Type 1–4 Fire Risk Assessments (aligned with PAS 79 and Building Safety Act s.156), log communal fire door and compartmentation checks, and track remedial actions through to verified before-and-after photo close-out.</p>
          <div class="cta-row mt-16">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Launch FRA Demo &rarr;</a>
            <a href="/industries/fire-risk-assessments" class="btn btn-secondary btn-sm">FRA Details</a>
          </div>
          {FRA_DEMO_ACCESS_NOTE}
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-awaab" aria-labelledby="tab-awaab" hidden>
          <span class="badge badge-amber">Wider Estate Suite · Industries</span>
          <h3 class="mt-12">Housing Associations &amp; Social Landlords</h3>
          <p class="mt-12">Bring Gas Safety and written FRAs together with Awaab&#39;s Law Phase 2 deadline tracking, tenant summary records, and optional water hygiene, electrical, and asbestos registers on one clear portfolio dashboard.</p>
          <div class="cta-row mt-16">
            <a href="/industries/housing-associations" class="btn btn-secondary btn-sm">View Housing Workflow &rarr;</a>
          </div>
        </div>

        <div class="card tab-panel" role="tabpanel" id="panel-block" aria-labelledby="tab-block" hidden>
          <span class="badge badge-blue">Wider Estate Suite · Industries</span>
          <h3 class="mt-12">BTR, PBSA &amp; Block Managing Agents</h3>
          <p class="mt-12">Keep written FRAs, 28-day Building Assessment Certificate folders, Residential PEEPs, communal boiler plant checks, and water hygiene logs organised for freeholders and resident management companies.</p>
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
          <p>Need technical architecture details, UK hosting information, tamper-proof signing specs, or UK GDPR DPA/DPIA documentation for your IT or DPO review?</p>
          <div class="card-footer"><a href="/security">Security &amp; Trust Center &rarr;</a></div>
        </div>
      </div>
    </div>
  </section>

  {render_scoping_form("/engine")}
"""
    return render_page(
        title="Compliance Engine | Gas Safety & FRA Portal | ScutariLabs Studio",
        description="Plain-English compliance software for UK Gas Safety and Fire Risk Assessments (FRA): simple AM/PM dispatch, offline field capture, branded client portals, and audit-ready records.",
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
          Three clear tiers for UK gas and commercial compliance teams — <strong>Field Core (£299/mo)</strong>, <strong>Commercial Ops (£549/mo)</strong>, and <strong>Enterprise Fleet (£1,199/mo)</strong> — with <strong>2 months free + £0 setup</strong> on Annual Prepay, plus Multi-Module Estate Suites for duty-holders.
        </p>
        <div class="cta-row">
          <a href="#commercial-tiers" class="btn btn-primary btn-lg">Compare Commercial Tiers</a>
          <a href="/demo" class="btn btn-secondary btn-lg">Explore Live Gas &amp; FRA Demos &rarr;</a>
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
        <p>Unifying Gas Safety, s.156 Fire Risk Assessments, Awaab&#39;s Law Phase 2, and ACOP L8 Water Hygiene. Implementation billed 40% / 40% / 20% on delivery milestones, followed by ongoing monthly platform operations on 30-day rolling notice.</p>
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
            <li>Webhook / Xero / Sage integration sync</li>
            <li>UK GDPR DPA &amp; DPIA Technical Input Brief</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Scope Estate Standard</a></div>
        </div>

        <div class="card card-featured">
          <span class="badge badge-blue">Recommended · 1,001–5,000 Units / 11–25 Blocks</span>
          <h3 class="mt-12">Estate Portfolio</h3>
          <div class="mt-12"><span class="price-amount">£1,895</span><span class="price-unit">/month</span></div>
          <div class="price-meta">£14,500 setup (£5,800 / £5,800 / £2,900) · ex-VAT</div>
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
            <li>Optional dedicated single-tenant UK AWS/Azure hosting</li>
            <li>Custom statutory workflow &amp; ERP engineering</li>
            <li>Dedicated enterprise SLA &amp; MSA</li>
          </ul>
          <div class="card-footer"><a href="#scope" class="btn btn-secondary btn-block">Request Enterprise Scope</a></div>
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
        description="UK GBP ex-VAT pricing for ScutariLabs Studio: Field Core (£299/mo), Commercial Ops (£549/mo), and Enterprise Fleet (£1,199/mo) with 2 months free + £0 setup on Annual Prepay.",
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
        <h1>Test the Gas Safety and Fire Risk Assessment portals.</h1>
        <p class="lead">
          See how your office team, field engineers, and clients use the Compliance Engine day to day. Both live portals are password-protected so test environments stay clean for real buyers — email us and we&#39;ll send your test login details straight back.
        </p>
        <div class="cta-row">
          <a href="{DEMO_LOGIN_MAILTO}" class="btn btn-primary btn-lg">Email for Demo Login Details &rarr;</a>
          <a href="#gas-demo" class="btn btn-secondary btn-lg">Gas Safety Demo</a>
          <a href="#fra-demo" class="btn btn-secondary btn-lg">FRA Demo</a>
        </div>
      </div>

      <div class="callout callout-blue demo-gate-bar mt-32">
        <div>
          <h4>Want to test either live portal?</h4>
          <p>Request test login credentials for the Gas Safety and FRA sandboxes via <a href="{DEMO_LOGIN_MAILTO}"><strong>admin@scutarilabs.com</strong></a>. Please use sample data only inside both portals.</p>
        </div>
        <a href="{DEMO_LOGIN_MAILTO}" class="btn btn-primary btn-sm">Request Login Details &rarr;</a>
      </div>
    </div>
  </section>

  <section class="section" id="gas-demo">
    <div class="container">
      <div class="hero-split">
        <div>
          <span class="eyebrow">Live Demo 01 · Gas Safety &amp; Plant Rooms</span>
          <h2>Gas Safety, CP12 &amp; Plant Room Portal.</h2>
          <p class="lead mt-12">
            Test offline CP12 capture, unsafe-situation warning notices (GIUSP), AM/PM engineer dispatch, 8-week boiler room audits, and branded landlord PDFs directly in your browser.
          </p>
          <div class="cta-row">
            <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live Gas Demo &rarr;</a>
            <a href="{GAS_DEMO_LOGIN_MAILTO}" class="btn btn-secondary btn-lg">Request Gas Login</a>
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
          <span class="eyebrow">Live Demo 02 · Fire Risk Assessments (FRA)</span>
          <h2>Fire Risk Assessment &amp; Remedial Portal.</h2>
          <p class="lead mt-12">
            Test full written Type 1–4 Fire Risk Assessments, communal fire door inspections, photographic remedial close-out, and clear audit-ready building reports directly in your browser.
          </p>
          <div class="cta-row">
            <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-lg">Launch Live FRA Demo &rarr;</a>
            <a href="{FRA_DEMO_LOGIN_MAILTO}" class="btn btn-secondary btn-lg">Request FRA Login</a>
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

  {render_scoping_form("/demo", heading="Ready to Set Up Your Own Branded Portal?", active_only=True)}
"""
    return render_page(
        title="Live Gas Safety & FRA Demos | ScutariLabs Studio",
        description="Test the live ScutariLabs Gas Safety & Plant Room portal and Fire Risk Assessment (FRA) portal. Email us to request test login details.",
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
            <tr><td class="td-strong">Supabase (AWS)</td><td>UK-hosted isolated PostgreSQL &amp; object storage (optional dedicated single-tenant on Enterprise Fleet)</td><td>London (<code>eu-west-2</code>) / EEA</td></tr>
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
                <option value="Field Core (£299/mo or £2,990/yr ex-VAT)">Field Core (£299/mo or £2,990/yr ex-VAT)</option>
                <option value="Commercial Ops (£549/mo or £5,490/yr ex-VAT)">Commercial Ops (£549/mo or £5,490/yr ex-VAT)</option>
                <option value="Enterprise Fleet (£1,199/mo or £11,990/yr ex-VAT)">Enterprise Fleet (£1,199/mo or £11,990/yr ex-VAT)</option>
                <option value="Estate Standard (£10,950 + £1,450/mo ex-VAT)">Estate Standard (£10,950 + £1,450/mo ex-VAT)</option>
                <option value="Estate Portfolio (£14,500 + £1,895/mo ex-VAT)">Estate Portfolio (£14,500 + £1,895/mo ex-VAT)</option>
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
        description="Ed25519 audit verification, UK-hosted isolated PostgreSQL tenancy in London (eu-west-2) with dedicated single-tenant Enterprise options, zero outbound telemetry, and UK GDPR DPA/DPIA brief.",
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
            <a href="/demo" class="btn btn-secondary btn-sm">Live Gas &amp; FRA Demos</a>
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
