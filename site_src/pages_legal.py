from site_src.layout import (
    DEMO_SANDBOX_NOTE,
    ORG_SCHEMA,
    SITE_URL,
    asset_version,
    render_favicon_links,
    render_json_ld,
    render_page,
)


def build_privacy():
    body = """  <section class="section">
    <div class="container-narrow prose">
      <span class="eyebrow">Corporate &amp; B2B Portal Privacy Notice</span>
      <h1>ScutariLabs Ltd Privacy Policy</h1>
      <p class="text-muted mt-12">Effective Date: 25 December 2026 · Data Controller: ScutariLabs Ltd (England &amp; Wales, Company No. 17615840)</p>

      <div class="callout callout-blue mt-24 mb-24">
        <p class="callout-title">Standalone Mobile App Privacy Policies (Strictly Isolated)</p>
        <p>This notice covers <code>scutarilabs.com</code>, B2B enquiries, commercial licensing, and managed Compliance Engine portals. Our consumer Google Play apps operate 100% on-device with zero cloud servers and maintain separate standalone policies: <a href="/travel-safe-ai/privacy">Travel Safe AI Privacy Policy</a> and <a href="/roomclear/privacy">RoomClear Privacy Policy</a>.</p>
      </div>

      <h2>1. Data Controller Identity</h2>
      <p>This Privacy Policy governs personal data processed by <strong>ScutariLabs Ltd</strong> (Company No. 17615840, 128 City Road, London, EC1V 2NX, United Kingdom) under the UK General Data Protection Regulation (UK GDPR) and Data Protection Act 2018.</p>

      <h2>2. Zero-Telemetry Website</h2>
      <p><code>scutarilabs.com</code> enforces zero outbound third-party telemetry on page load. We do not deploy Google Analytics, Tag Manager, ad pixels, session replay scripts, external font CDNs, or tracking cookies.</p>

      <h2>3. B2B Processing &amp; Sub-Processors</h2>
      <ul>
        <li><strong>Web Enquiries:</strong> Contact details (Name, Company, Work Email, and optional Phone) submitted voluntarily via our web forms or email.</li>
        <li><strong>Client Portals:</strong> For managed Compliance Engine portals, the Client acts as Data Controller and ScutariLabs Ltd acts as Data Processor under a signed UK GDPR Article 28 DPA.</li>
        <li><strong>Sub-Processors:</strong> Supabase (AWS London <code>eu-west-2</code> / EEA) for UK-hosted isolated PostgreSQL and storage (with optional dedicated single-tenant hosting on Enterprise Fleet and Estate Suites); Cloudflare, Inc. for TLS 1.3 edge delivery and Workers runtime; Stripe / Monzo Business for B2B billing metadata only; FormSubmit (<code>formsubmit.co</code>) strictly for relaying optional web form submissions on <code>scutarilabs.com</code> (never used inside managed client portals).</li>
      </ul>

      <h2>4. Retention, Rights &amp; Contact</h2>
      <p>Statutory accounting records are retained for 6 years. Client portal data is exported and certified destroyed within 30 calendar days of termination. To exercise your UK GDPR rights, email <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a>. You may also lodge a complaint with the ICO at <a href="https://ico.org.uk" target="_blank" rel="noopener noreferrer">ico.org.uk</a>.</p>
    </div>
  </section>"""
    return render_page(
        title="Privacy Policy | ScutariLabs Ltd",
        description="UK GDPR Privacy Policy for ScutariLabs Ltd (Company No. 17615840), covering scutarilabs.com, B2B enquiries, and Compliance Engine portals.",
        canonical_path="/privacy",
        body_html=body,
        active_path="/privacy",
        has_local_scope=False,
    )


def build_terms():
    body = """  <section class="section">
    <div class="container-narrow prose">
      <span class="eyebrow">Legal Agreement · England &amp; Wales</span>
      <h1>Terms of Service</h1>
      <p class="text-muted mt-12">Effective Date: 25 December 2026 · ScutariLabs Ltd (Company No. 17615840), 128 City Road, London, EC1V 2NX, United Kingdom</p>

      <h2>1. B2B Scope &amp; Consumer Mobile App Carve-Out</h2>
      <p><strong>1.1 Business-to-Business Software:</strong> The ScutariLabs Studio Compliance Engine, white-label portals, estate suites, evaluation sandboxes, and commercial SDK licences (collectively, the <strong>&ldquo;B2B Services&rdquo;</strong>) are supplied strictly on a business-to-business basis to commercial organisations, contractors, housing providers, managing agents, and statutory duty-holders (<strong>&ldquo;Client&rdquo;</strong>). By commissioning or accessing the B2B Services, you warrant that you are acting wholly or mainly in the course of a trade, business, craft, or profession.</p>
      <p><strong>1.2 Consumer Google Play Mobile Apps Carve-Out:</strong> Separate from the B2B Services, ScutariLabs Ltd publishes consumer mobile applications on Google Play (<strong>Travel Safe AI</strong> / <strong>Travel Safe AI Pro</strong> and <strong>RoomClear</strong> / <strong>RoomClear Pro</strong>, including the £1.99 7-day travel pass and yearly Pro unlock). Nothing in these Terms excludes, restricts, or modifies any mandatory statutory rights available to individual consumers under the <strong>Consumer Rights Act 2015</strong> or applicable Google Play Billing refund policies. Consumer app privacy disclosures are governed solely by their standalone on-device policies (<a href="/travel-safe-ai/privacy">Travel Safe AI</a> and <a href="/roomclear/privacy">RoomClear</a>).</p>

      <h2>2. No Legal, Regulatory, or Safety Advice</h2>
      <p><strong>2.1 Workflow Software Only:</strong> ScutariLabs Ltd provides digital workflow, dispatch, and recordkeeping software only. We do not provide legal, gas-safety, fire-safety, structural, building-safety, or water-hygiene advice, nor do we inspect physical premises or certify installations.</p>
      <p><strong>2.2 No Statutory Compliance Guarantee:</strong> Although templates are structured around published UK statutory guidance — including the Gas Safety (Installation and Use) Regulations 1998, IGEM/G/11 (GIUSP), the Building Safety Act 2022, Article 9 / Section 156 of the Regulatory Reform (Fire Safety) Order 2005, BS 9792:2025 (housing), PAS 79-1:2020 (non-housing), Awaab&#39;s Law Phase 2, Residential PEEPs Regulations 2025, and HSE ACOP L8 — ScutariLabs Ltd does not warrant or guarantee statutory compliance, regulatory pass outcomes, or endorsement by the Building Safety Regulator (BSR), Regulator of Social Housing (RSH), Health and Safety Executive (HSE), British Standards Institution (BSI), or Gas Safe Register. All legal and statutory duty-holder obligations remain <strong>solely and exclusively</strong> with the Client and its competent persons.</p>

      <h2>3. Ed25519 Cryptographic Signing &amp; Audit Trail Boundaries</h2>
      <p><strong>3.1 Integrity From Submission Onward:</strong> Ed25519 digital signatures and SHA-256 verification manifests cryptographically attest only that a digital record, attachment digest, or generated PDF has not been altered <em>after</em> the timestamp of record submission and sealing within the platform.</p>
      <p><strong>3.2 No Verification of Physical Accuracy:</strong> ScutariLabs Ltd does not inspect, validate, or warrant the physical accuracy, truthfulness, legality, competence, or completeness of gas readings, Fire Risk Assessments, photographs, remedial claims, or subcontractor certificates entered or uploaded by the Client, its staff, or its contractors.</p>

      <h2>4. Limitation of Liability &amp; Exclusions (UCTA 1977)</h2>
      <p><strong>4.1 Mandatory Uncapped Carve-Outs:</strong> Nothing in these Terms excludes or limits either party&#39;s liability for: (a) death or personal injury caused by negligence; (b) fraud or fraudulent misrepresentation; or (c) any other liability that cannot lawfully be excluded or limited under the laws of England and Wales (including under the Unfair Contract Terms Act 1977).</p>
      <p><strong>4.2 Excluded Losses:</strong> Subject to Clause 4.1, ScutariLabs Ltd shall not be liable in contract, tort (including negligence), breach of statutory duty, misrepresentation, or otherwise for any indirect, special, or consequential loss or damage, nor for any of the following (whether direct or indirect): loss of profit, revenue, business, contracts, anticipated savings, or goodwill; business interruption; or <strong>any regulatory fines, civil penalties, improvement or prohibition notices, enforcement costs, Housing Ombudsman determinations or awards, tenant disrepair claims, insurer declinatures, or third-party damages</strong> arising from Client statutory non-compliance, missed deadlines, or user/contractor input errors.</p>
      <p><strong>4.3 Aggregate B2B Liability Cap:</strong> Subject to Clauses 4.1 and 4.2, ScutariLabs Ltd&#39;s total aggregate liability to the Client for all claims arising under or in connection with the B2B Services in contract, tort (including negligence), breach of statutory duty, or otherwise shall not exceed <strong>100% of the total fees actually paid by the Client to ScutariLabs Ltd in the twelve (12) months immediately preceding the event giving rise to the claim</strong>.</p>
      <p><strong>4.4 Free &amp; Demonstration Sandbox Environments:</strong> Demonstration sandboxes (including <code>demo-gas.scutarilabs.workers.dev</code> and <code>demo-fra.scutarilabs.workers.dev</code>) are provided strictly <em>&ldquo;as is&rdquo;</em> with no warranty of availability or fitness. To the fullest extent permitted by law, ScutariLabs Ltd&#39;s total liability for any free or sandbox environment is capped at <strong>£0</strong> (or, where a nominal cap is required for enforceability under English law, <strong>£100</strong>). Users are strictly prohibited from entering real personal, tenant, or confidential live operational data into demonstration sandboxes.</p>

      <h2>5. Client Warranties &amp; Indemnity</h2>
      <p><strong>5.1 Client Warranties:</strong> The Client warrants that it holds all necessary lawful authority, UK GDPR lawful bases, and explicit consents (including UK GDPR Article 9 consent for Residential PEEPs and household vulnerability flags) for all data uploaded to the platform, that its engineers and assessors hold valid statutory registrations, and that it properly administers role-based access control (RBAC) for staff and subcontractors.</p>
      <p><strong>5.2 Client Indemnity:</strong> The Client shall indemnify and hold harmless ScutariLabs Ltd against all third-party claims, regulatory investigations, fines, damages, and reasonable legal costs arising out of or in connection with: (a) unlawful or unauthorised data uploads by the Client or its users; (b) breach of licence scope or Acceptable Use restrictions; (c) misuse of the platform or public sandboxes; or (d) any failure by the Client or its contractors to discharge statutory gas, fire, housing, or building-safety duties.</p>

      <h2>6. Acceptable Use &amp; Demo Restrictions</h2>
      <p>The Client and its users must not: (a) reverse engineer, decompile, disassemble, or tamper with platform source code or Ed25519 verification routines beyond rights non-excludable by law; (b) perform unauthorised penetration testing, vulnerability scanning, or denial-of-service probes; (c) share active field logins to evade paid tier bands or resell/sublicence access without written consent; or (d) input real personal or tenant data into public demonstration sandboxes.</p>

      <h2>7. Fees, Seat Overages, Late Interest &amp; Suspension</h2>
      <p><strong>7.1 Billing Structure:</strong> All listed fees are stated in GBP (£) and exclude UK VAT at 20%. Commercial Compliance Portal tiers are billed either on <strong>Monthly Rolling</strong> terms — <strong>Field Core</strong> (£299/month + £500 one-off onboarding), <strong>Commercial Ops</strong> (£549/month + £1,000 one-off onboarding), and <strong>Enterprise Fleet</strong> (£1,199/month + £2,000 one-off onboarding) — or on optional <strong>Annual Prepay</strong> (12 months upfront for the price of 10 with 100% of the one-off setup fee waived: £2,990/year Field Core, £5,490/year Commercial Ops, £11,990/year Enterprise Fleet). Multi-Module Estate Suite implementation fees (£10,950 Estate Standard; £14,500 Estate Portfolio) are billed on delivery milestones of <strong>40% kickoff / 40% staging build / 20% production handover</strong>, alongside monthly operating fees (£1,450 / £1,895 per month ex-VAT).</p>
      <p><strong>7.2 Included Seats &amp; Flat Overage Rates:</strong> Each commercial tier includes fixed field engineer and office/dispatch seats (Field Core: 6 engineers + 2 office; Commercial Ops: 15 engineers + 4 office; Enterprise Fleet: 35 engineers + 8 office). Additional seats may be added at any time with zero forced tier upgrades at flat monthly overage rates: <strong>+£35/month</strong> per extra engineer and <strong>+£25/month</strong> per extra office seat on Field Core; <strong>+£29/month</strong> engineer and <strong>+£25/month</strong> office on Commercial Ops; and <strong>+£25/month</strong> engineer and <strong>+£20/month</strong> office on Enterprise Fleet.</p>
      <p><strong>7.3 Late Payment &amp; Suspension:</strong> Undisputed invoices overdue beyond their payment date accrue statutory interest (8% above the Bank of England base rate) and fixed debt-recovery costs under the <strong>Late Payment of Commercial Debts (Interest) Act 1998</strong>. ScutariLabs Ltd reserves the right to suspend portal access on <strong>14 days&#39; written notice</strong> for overdue undisputed sums without liability.</p>

      <h2>8. Term, Termination &amp; 30-Day Exit Export</h2>
      <p><strong>8.1 Term:</strong> Monthly Rolling commercial plans commence with a <strong>90-day initial pilot period</strong>, automatically moving onto a <strong>30-day rolling agreement</strong> thereafter with no annual lock-in. Optional Annual Prepay plans run for the prepaid annual billing period and renew or transition to 30-day rolling notice per the Order Form. Estate Suite ongoing platform operations run on 30-day written notice following production handover unless an annual operating agreement is selected.</p>
      <p><strong>8.2 Termination for Cause:</strong> Either party may terminate immediately on written notice if the other commits a material breach remaining uncured thirty (30) days after written notice, or enters insolvency, administration, liquidation, or receivership.</p>
      <p><strong>8.3 30-Day Post-Termination Export &amp; Destruction:</strong> Following termination, ScutariLabs Ltd provides a <strong>30-day export window</strong> to deliver the Client&#39;s complete SQL/JSON database dump, generated PDFs, and Ed25519 verification manifests. After the 30-day window (or earlier written confirmation of receipt), ScutariLabs Ltd permanently destroys all tenant copies and issues written deletion confirmation.</p>

      <h2>9. IP, Confidentiality, Data Protection &amp; General</h2>
      <p><strong>9.1 Intellectual Property:</strong> ScutariLabs Ltd retains 100% ownership of the Compliance Engine, templates, source code, SDKs, and documentation. The Client retains 100% ownership of all Client Data, inspection inputs, photographs, and exported statutory records.</p>
      <p><strong>9.2 Confidentiality:</strong> Each party shall keep the other&#39;s confidential information strictly confidential for five (5) years following disclosure or termination, except as required by law or regulator order.</p>
      <p><strong>9.3 Availability &amp; Force Majeure:</strong> Neither party is liable for delay or failure caused by events beyond reasonable control (Force Majeure), including upstream cloud infrastructure outages, telecoms failures, cyber-attacks not caused by gross negligence, or legislative change.</p>
      <p><strong>9.4 Data Protection (UK GDPR Art. 28):</strong> Processing of personal data within managed Client portals is governed by ScutariLabs Ltd&#39;s UK GDPR Article 28 Data Processing Agreement (DPA), incorporated by reference upon contract execution.</p>
      <p><strong>9.5 Entire Agreement, Severability &amp; Third-Party Rights:</strong> These Terms (together with any signed Order Form and DPA) constitute the entire agreement between the parties. If any clause is held unenforceable, the remaining provisions remain in full force. No person other than a party to the agreement has rights under the <strong>Contracts (Rights of Third Parties) Act 1999</strong> to enforce any term.</p>
      <p><strong>9.6 Governing Law &amp; Jurisdiction:</strong> These Terms and any dispute or claim (contractual or non-contractual) are governed by the laws of <strong>England and Wales</strong>, and the parties submit to the exclusive jurisdiction of the courts of England and Wales.</p>

      <p class="text-muted mt-24">Legal &amp; commercial desk: <a href="mailto:admin@scutarilabs.com">admin@scutarilabs.com</a> · Security disclosures: <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></p>
    </div>
  </section>"""
    return render_page(
        title="Terms of Service | ScutariLabs Ltd",
        description="UK B2B Terms of Service for ScutariLabs Ltd under England and Wales law, including UCTA 1977 liability protections and Consumer Rights Act 2015 mobile app carve-out.",
        canonical_path="/terms",
        body_html=body,
        active_path="/terms",
        has_local_scope=False,
    )


def build_support():
    body = """  <section class="section">
    <div class="container-narrow">
      <span class="eyebrow">Support &amp; Policy Directory</span>
      <h1>App Support, B2B Desk &amp; Legal Policies</h1>
      <p class="lead mt-12">Direct engineering support for ScutariLabs Studio deployments, SDK licensees, and published Google Play apps.</p>

      <div class="grid-2 mt-32">
        <div class="card">
          <h2 class="card-h3">B2B Compliance &amp; Commercial Desk</h2>
          <ul class="check-list">
            <li><strong>Commercial &amp; Scoping:</strong> <a href="mailto:admin@scutarilabs.com">admin@scutarilabs.com</a></li>
            <li><strong>Security &amp; Disclosures:</strong> <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></li>
            <li><strong>Response SLA:</strong> Within 1 UK business day</li>
          </ul>
        </div>
        <div class="card">
          <h2 class="card-h3">Google Play Mobile App Support</h2>
          <p class="mt-12">For <strong>Travel Safe AI</strong> (Travel Safe AI Pro) and <strong>RoomClear</strong> (RoomClear Pro — £1.99 7-day travel pass &amp; yearly Pro unlock):</p>
          <ul class="check-list">
            <li><strong>App Support:</strong> <a href="mailto:support@scutarilabs.com">support@scutarilabs.com</a></li>
            <li><strong>Subscriptions:</strong> Managed via Google Play Billing</li>
          </ul>
        </div>
      </div>

      <div class="card card-subtle mt-24">
        <h2 class="card-h3">Official Privacy Policies &amp; Legal Documents</h2>
        <div class="cta-row mt-16">
          <a href="/travel-safe-ai/privacy" class="btn btn-secondary btn-sm">Travel Safe AI Privacy Policy</a>
          <a href="/roomclear/privacy" class="btn btn-secondary btn-sm">RoomClear Privacy Policy</a>
          <a href="/privacy" class="btn btn-secondary btn-sm">Corporate Privacy Policy</a>
          <a href="/terms" class="btn btn-secondary btn-sm">Terms of Service</a>
        </div>
      </div>
    </div>
  </section>"""
    return render_page(
        title="App Support & Policies | ScutariLabs Ltd",
        description="Support contacts and privacy policy directory for ScutariLabs Ltd, Compliance Engine, Travel Safe AI, and RoomClear.",
        canonical_path="/support",
        body_html=body,
        active_path="/support",
        has_local_scope=False,
    )


def build_404():
    body = f"""  <section class="hero">
    <div class="container-narrow">
      <span class="eyebrow">404 · Page Not Found</span>
      <h1>This page has moved or does not exist.</h1>
      <p class="lead">
        Explore the ScutariLabs Studio Compliance Engine for UK Gas Safety and Fire Risk Assessments (FRA), or try our live demos.
      </p>
      <div class="cta-row">
        <a href="/demo" class="btn btn-primary">Try the demo &rarr;</a>
        <a href="/" class="btn btn-secondary">Return to Homepage</a>
        <a href="/pricing#scope" class="btn btn-secondary">Book a 20-minute call</a>
      </div>
      {DEMO_SANDBOX_NOTE}
    </div>
  </section>"""
    return render_page(
        title="Page Not Found | ScutariLabs Studio",
        description="Page not found on scutarilabs.com. Return to the ScutariLabs Studio homepage, industries hub, or live Gas and FRA demos.",
        canonical_path="/404.html",
        body_html=body,
        active_path="/",
        has_local_scope=False,
    )


def build_standalone_mobile_policy(*, app_name, pro_tier, canonical_path, permissions_html, billing_note):
    """Strictly isolated standalone HTML page for Google Play Data Safety compliance."""
    canonical_url = f"{SITE_URL}{canonical_path}"
    css_v = asset_version("css/main.css")
    desc = (
        f"Standalone Privacy Policy for {app_name} by ScutariLabs Ltd. "
        "100% on-device processing, zero cloud servers, and zero personal data collected."
    )
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{app_name} Privacy Policy | ScutariLabs Ltd</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical_url}">
  <meta property="og:locale" content="en_GB">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{app_name} Privacy Policy | ScutariLabs Ltd">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical_url}">
{render_favicon_links()}
  <link rel="stylesheet" href="/css/main.css?v={css_v}">
  {render_json_ld([ORG_SCHEMA])}
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header class="site-header">
    <div class="container header-inner">
      <a href="/labs#apps" class="brand-group">
        <span class="brand-mark" aria-hidden="true">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
          </svg>
        </span>
        <span>ScutariLabs</span>
        <span class="brand-pill">MOBILE APP POLICY</span>
      </a>
      <div class="header-actions">
        <a href="/support" class="btn btn-secondary btn-sm">App Support</a>
      </div>
    </div>
  </header>

  <main id="main-content">
    <section class="section">
      <div class="container-narrow prose">
        <span class="badge badge-green"><span class="badge-dot"></span>100% On-Device · Zero Cloud Servers · Zero Personal Data Collected</span>
        <h1 class="mt-16">{app_name} Privacy Policy</h1>
        <p class="text-muted mt-12">Developer Entity: ScutariLabs Ltd (Company No. 17615840, 128 City Road, London, EC1V 2NX) · Standalone Mobile Application Policy</p>

        <h2>1. Zero-Cloud, 100% On-Device Processing Guarantee</h2>
        <p><strong>{app_name}</strong> (including <strong>{pro_tier}</strong>) is engineered by ScutariLabs Ltd with a strict <strong>100% on-device processing</strong> architecture. ScutariLabs Ltd operates <strong>zero cloud servers</strong> for {app_name}, embeds zero third-party analytics or advertising SDKs, and <strong>collects zero personal data</strong> from users of this mobile application.</p>

        <h2>2. Device Permissions &amp; Local Sensor Handling</h2>
        {permissions_html}

        <h2>3. In-App Purchases &amp; Billing</h2>
        <p>{billing_note}</p>

        <h2>4. Data Retention, Deletion &amp; Children&#39;s Privacy</h2>
        <p>Because {app_name} does not transmit or store personal data on any remote server, ScutariLabs Ltd holds no user accounts, sensor logs, or personal records to retain or sell. Clearing local storage or uninstalling the app deletes all local preferences immediately. {app_name} is not directed to children under 13 and does not knowingly collect personal data from minors.</p>

        <h2>5. Contact &amp; App Support</h2>
        <p>For privacy or technical support regarding {app_name}, email <a href="mailto:support@scutarilabs.com">support@scutarilabs.com</a> or visit <a href="/support">scutarilabs.com/support</a>.</p>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-legal" style="padding-top: 0;">
        © 2026 ScutariLabs Ltd. Registered in England &amp; Wales (Company No. 17615840), 128 City Road, London, EC1V 2NX. Standalone mobile application privacy policy for {app_name} (100% on-device processing; zero personal data collected by ScutariLabs Ltd).
      </div>
    </div>
  </footer>
</body>
</html>
"""


def build_travelsafe_privacy():
    perms = """<ul>
          <li><strong>Microphone (<code>RECORD_AUDIO</code>):</strong> Used strictly for real-time local acoustic safety classification in short rolling in-memory RAM buffers. Audio is never recorded to permanent storage and never transmitted off-device.</li>
          <li><strong>Location (<code>ACCESS_FINE_LOCATION</code>):</strong> Processed strictly on-device when you explicitly trigger a user-initiated safety alert. ScutariLabs Ltd never receives, logs, or tracks your location history.</li>
          <li><strong>Bluetooth Audio Routing:</strong> Used locally to detect connected earbuds for private audio alert delivery.</li>
        </ul>"""
    billing = (
        "Optional upgrades to <strong>Travel Safe AI Pro</strong> are processed exclusively through Google Play Billing "
        "by Google LLC. ScutariLabs Ltd receives no payment card details and stores zero personal billing records on remote servers."
    )
    return build_standalone_mobile_policy(
        app_name="Travel Safe AI",
        pro_tier="Travel Safe AI Pro",
        canonical_path="/travel-safe-ai/privacy",
        permissions_html=perms,
        billing_note=billing,
    )


def build_roomclear_privacy():
    perms = """<ul>
          <li><strong>Camera &amp; Flashlight:</strong> Used strictly on-device for optical lens reflection assistance and local object highlighting in short rolling in-memory buffers. Frames are never saved to cloud storage or transmitted off-device.</li>
          <li><strong>Microphone (<code>RECORD_AUDIO</code>):</strong> Used strictly on-device for local acoustic frequency inspection in rolling memory buffers with zero disk persistence and zero off-device transmission.</li>
          <li><strong>Bluetooth &amp; Location (<code>BLUETOOTH_SCAN</code>, <code>ACCESS_FINE_LOCATION</code>):</strong> Required by Android OS for local Bluetooth Low Energy (BLE) tracker scanning and optional user-initiated local PDF audit timestamping. Data never leaves your device.</li>
          <li><strong>Magnetometer:</strong> Native local sensor read in memory during room sweeps; never uploaded.</li>
        </ul>"""
    billing = (
        "Optional upgrades to <strong>RoomClear Pro</strong> (including the £1.99 7-day travel pass and yearly Pro unlock) "
        "are processed exclusively through Google Play Billing by Google LLC. RoomClear operates without cloud servers and collects zero personal data."
    )
    return build_standalone_mobile_policy(
        app_name="RoomClear",
        pro_tier="RoomClear Pro",
        canonical_path="/roomclear/privacy",
        permissions_html=perms,
        billing_note=billing,
    )
