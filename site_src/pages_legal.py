from site_src.layout import ORG_SCHEMA, SITE_URL, render_json_ld, render_page


def build_privacy():
    body = """  <section class="section">
    <div class="container-narrow prose">
      <span class="eyebrow">Corporate &amp; B2B Portal Privacy Notice</span>
      <h1>ScutariLabs Ltd Privacy Policy</h1>
      <p class="text-muted mt-12">Effective Date: 21 December 2026 · Data Controller: ScutariLabs Ltd (England &amp; Wales, Company No. 17615840)</p>

      <div class="callout callout-blue mt-24 mb-24">
        <h4>Standalone Mobile App Privacy Policies (Strictly Isolated)</h4>
        <p>This notice covers <code>scutarilabs.com</code>, B2B scoping enquiries, commercial licensing, and managed ScutariLabs Studio Compliance Engine portals. Our consumer Google Play applications operate 100% on-device with zero cloud servers and maintain separate standalone policies: <a href="/travel-safe-ai/privacy">Travel Safe AI Privacy Policy</a> and <a href="/roomclear/privacy">RoomClear Privacy Policy</a>.</p>
      </div>

      <h2>1. Data Controller Identity</h2>
      <p>This Privacy Policy governs the processing of personal data by <strong>ScutariLabs Ltd</strong> ("we", "us", or "our"), registered in England and Wales under Company No. 17615840, registered office 128 City Road, London, EC1V 2NX, United Kingdom. We comply with the UK General Data Protection Regulation (UK GDPR) and the Data Protection Act 2018.</p>

      <h2>2. Website Zero-Telemetry Commitment</h2>
      <p><code>scutarilabs.com</code> enforces zero outbound third-party telemetry. We do not deploy Google Analytics, Google Tag Manager, Meta/LinkedIn pixels, session replay tools, third-party ad scripts, or tracking cookies.</p>

      <h2>3. Information Processed Through B2B Operations</h2>
      <ul>
        <li><strong>Scoping, Procurement &amp; SDK Lead Forms:</strong> Name, work email address, organisation name/type, selected statutory workflows, scale tier, and project notes submitted voluntarily via our web forms or email.</li>
        <li><strong>Compliance Engine Client Portals:</strong> Where an organisation deploys a dedicated ScutariLabs Studio Compliance Engine portal, the client organisation acts as <strong>Data Controller</strong> and ScutariLabs Ltd acts as <strong>Data Processor</strong> under a signed UK GDPR Data Processing Agreement (DPA).</li>
        <li><strong>Billing &amp; Commercial Records:</strong> Corporate billing contact details, invoice records, and payment confirmation metadata handled via Stripe or UK bank settlement (Monzo Business). ScutariLabs Ltd never stores payment card numbers.</li>
        <li><strong>Infrastructure Security Logs:</strong> Standard HTTP edge routing metadata processed by Cloudflare strictly for TLS delivery, uptime, and DDoS mitigation.</li>
      </ul>

      <h2>4. Key B2B Sub-Processors</h2>
      <ul>
        <li><strong>Supabase (AWS London <code>eu-west-2</code> / EEA):</strong> Isolated single-tenant Postgres databases and encrypted storage for managed Compliance Engine portals.</li>
        <li><strong>Cloudflare, Inc.:</strong> DNS, TLS 1.3 edge delivery, Workers runtime, and static Pages hosting.</li>
        <li><strong>Stripe / Monzo Business:</strong> Commercial invoicing and B2B payment settlement only.</li>
      </ul>

      <h2>5. Lawful Bases &amp; Retention</h2>
      <p>We process B2B contact and contractual records under Performance of a Contract (Art. 6(1)(b)), Legitimate Interests in responding to commercial enquiries and securing our infrastructure (Art. 6(1)(f)), and Legal Obligation for HMRC statutory accounting records retained for 6 years (Art. 6(1)(c)). Client portal records are exported and certified deleted within 30 calendar days of contract exit.</p>

      <h2>6. Your UK GDPR Rights &amp; Contact</h2>
      <p>You may request access, rectification, erasure, restriction, or portability of your personal data by emailing <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a> or <a href="mailto:support@scutarilabs.com">support@scutarilabs.com</a>. You also have the right to complain to the UK Information Commissioner&#39;s Office (ICO) at <a href="https://ico.org.uk" target="_blank" rel="noopener noreferrer">ico.org.uk</a>.</p>
    </div>
  </section>"""
    return render_page(
        title="Privacy Policy | ScutariLabs Ltd",
        description="UK GDPR Privacy Policy for ScutariLabs Ltd (Company No. 17615840), covering scutarilabs.com, B2B lead forms, and Compliance Engine portals.",
        canonical_path="/privacy",
        body_html=body,
        active_path="/privacy",
        has_local_scope=False,
    )


def build_terms():
    body = """  <section class="section">
    <div class="container-narrow prose">
      <span class="eyebrow">Legal Agreement · England &amp; Wales</span>
      <h1>ScutariLabs Ltd Terms of Service</h1>
      <p class="text-muted mt-12">Effective Date: 21 December 2026 · Governing Law: England &amp; Wales · Company No. 17615840</p>

      <h2>1. Contracting Entity</h2>
      <p>These Terms of Service govern access to <code>scutarilabs.com</code>, evaluation demos, ScutariLabs Studio Compliance Engine subscriptions, and commercial SDK licences provided by <strong>ScutariLabs Ltd</strong> (Company No. 17615840, 128 City Road, London, EC1V 2NX, United Kingdom).</p>

      <h2>2. Statutory Guidance &amp; Regulatory Responsibility</h2>
      <p>ScutariLabs Studio Compliance Engine workflows are structured around published UK statutory guidance (including GSIUR 1998, IGEM/G/11, Building Safety Act 2022, Awaab&#39;s Law Phase 2, Residential PEEPs Regulations 2025, Terrorism (Protection of Premises) Act 2025, HSE ACOP L8, and HTM 04-01). ScutariLabs Ltd does not provide legal advice and does not claim official endorsement or accreditation from the Home Office, SIA, BSR, RSH, CQC, HSE, or Gas Safe Register. Legal statutory compliance remains the responsibility of the client organisation and its competent persons.</p>

      <h2>3. Compliance Engine Commercial Terms (GBP)</h2>
      <ul>
        <li><strong>Banded Compliance SaaS:</strong> £0 upfront setup, billed monthly in GBP on a 12-month initial operating term, continuing on a 30-day rolling basis thereafter. Includes 5 free internal office seats (£25/mo per additional internal seat) and unlimited free read-only external stakeholder portals.</li>
        <li><strong>Multi-Module Estate Suites:</strong> Implementation fees billed in three delivery milestones (40% kickoff, 40% staging build, 20% production handover), alongside the agreed monthly operating fee on a 12-month initial term and 30-day rolling thereafter.</li>
        <li><strong>VAT Status:</strong> All fees are stated in GBP. ScutariLabs Ltd is currently below the £90,000 HMRC VAT registration threshold, so no VAT is currently added to invoices.</li>
        <li><strong>Exit &amp; Data Portability:</strong> Upon termination, ScutariLabs Ltd supplies a complete SQL/JSON export and all Ed25519-signed PDF archives, followed by certified deletion within 30 calendar days.</li>
      </ul>

      <h2>4. Labs SDK Dual-Licensing (GPLv3 vs Commercial GBP)</h2>
      <p><code>ScutariCore</code> and <code>Scutari Audio Core</code> are dual-licensed under GNU GPLv3 for open-source evaluation and under flat annual GBP commercial agreements for proprietary closed-source applications. Reverse engineering or tampering with offline Ed25519 verification keys is prohibited.</p>

      <h2>5. Limitation of Liability &amp; Governing Law</h2>
      <p>Unless varied in a signed Master Services Agreement, ScutariLabs Ltd&#39;s aggregate liability for claims arising in any 12-month period is capped at the total fees paid by the customer in that preceding 12-month period, except where liability cannot be excluded under English law. These Terms are governed exclusively by the laws and courts of England and Wales.</p>

      <h2>6. Legal &amp; Commercial Contact</h2>
      <p>Commercial &amp; legal notices: <a href="mailto:admin@scutarilabs.com">admin@scutarilabs.com</a> · Security disclosures: <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a>.</p>
    </div>
  </section>"""
    return render_page(
        title="Terms of Service | ScutariLabs Ltd",
        description="Terms of Service for ScutariLabs Ltd covering the Compliance Engine, GBP commercial terms, regulatory responsibility, and SDK dual-licensing under English law.",
        canonical_path="/terms",
        body_html=body,
        active_path="/terms",
        has_local_scope=False,
    )


def build_support():
    body = """  <section class="section">
    <div class="container-narrow">
      <span class="eyebrow">Support &amp; Official Policy Directory</span>
      <h1>App Support, B2B Desk &amp; Policy Links</h1>
      <p class="lead mt-12">Direct engineering support for ScutariLabs Studio Compliance Engine deployments, B2B SDK licensees, and published Google Play mobile applications.</p>

      <div class="grid-2 mt-32">
        <div class="card">
          <h3>B2B Compliance &amp; Commercial Desk</h3>
          <p class="mt-12">For Compliance Engine scoping, portal support, UK GDPR DPIA packs, and GBP SDK licensing:</p>
          <ul class="check-list">
            <li><strong>Commercial &amp; Scoping:</strong> <a href="mailto:admin@scutarilabs.com">admin@scutarilabs.com</a></li>
            <li><strong>Security &amp; Disclosures:</strong> <a href="mailto:security@scutarilabs.com">security@scutarilabs.com</a></li>
            <li><strong>Response SLA:</strong> Within 1 UK business day</li>
          </ul>
        </div>
        <div class="card">
          <h3>Google Play Mobile App Support</h3>
          <p class="mt-12">For <strong>Travel Safe AI</strong> (and Travel Safe AI Pro) or <strong>RoomClear</strong> (and RoomClear Pro — £1.99 7-day travel pass &amp; yearly Pro unlock):</p>
          <ul class="check-list">
            <li><strong>App Support Email:</strong> <a href="mailto:support@scutarilabs.com">support@scutarilabs.com</a></li>
            <li><strong>Billing &amp; Refunds:</strong> Managed via Google Play Subscriptions</li>
            <li><strong>Response SLA:</strong> Within 1–2 UK business days</li>
          </ul>
        </div>
      </div>

      <div class="card card-subtle mt-24">
        <h3>Official Privacy Policies &amp; Legal Documents</h3>
        <div class="cta-row mt-16">
          <a href="/travel-safe-ai/privacy" class="btn btn-secondary btn-sm">Travel Safe AI Privacy Policy</a>
          <a href="/roomclear/privacy" class="btn btn-secondary btn-sm">RoomClear Privacy Policy</a>
          <a href="/privacy" class="btn btn-secondary btn-sm">Corporate &amp; Portal Privacy Policy</a>
          <a href="/terms" class="btn btn-secondary btn-sm">Terms of Service</a>
        </div>
      </div>

      <div class="card mt-24">
        <h3>Registered Corporate Details</h3>
        <p class="mt-12"><strong>ScutariLabs Ltd</strong> · Private Limited Company registered in England &amp; Wales (Company No. 17615840) · Registered Office: 128 City Road, London, EC1V 2NX, United Kingdom.</p>
      </div>
    </div>
  </section>"""
    return render_page(
        title="App Support & Policies | ScutariLabs Ltd",
        description="Official support contacts and privacy policy directory for ScutariLabs Ltd, Compliance Engine, Travel Safe AI, and RoomClear.",
        canonical_path="/support",
        body_html=body,
        active_path="/support",
        has_local_scope=False,
    )


def build_standalone_mobile_policy(*, app_name, pro_tier, canonical_path, permissions_html, billing_note):
    """Strictly isolated standalone HTML page for Google Play Data Safety compliance.
    Zero B2B portal claims, zero Cloudflare/Supabase/Stripe mentions, zero trackers.
    """
    canonical_url = f"{SITE_URL}{canonical_path}"
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{app_name} Privacy Policy | ScutariLabs Ltd</title>
  <meta name="description" content="Standalone Privacy Policy for {app_name} by ScutariLabs Ltd. 100% on-device processing, zero cloud servers, and zero personal data collected.">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical_url}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="stylesheet" href="/css/main.css">
  {render_json_ld([ORG_SCHEMA])}
</head>
<body>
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

  <main>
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
        <p>Because {app_name} does not transmit or store personal data on any remote server, ScutariLabs Ltd holds no user accounts, sensor logs, or personal records to retain or sell. Clearing the app&#39;s local storage or uninstalling the application removes all local preferences immediately. {app_name} is not directed to children under 13 and does not knowingly collect personal data from minors.</p>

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
