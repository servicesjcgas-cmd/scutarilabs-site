import json

SITE_URL = "https://scutarilabs.com"
DEMO_URL = "https://demo-gas.scutarilabs.workers.dev"
OG_IMAGE = f"{SITE_URL}/assets/og-compliance-engine-v2.png"
FORM_ACTION = "https://formsubmit.co/admin@scutarilabs.com"
FORM_AJAX = "https://formsubmit.co/ajax/admin@scutarilabs.com"

VAT_NOTE_HTML = (
    '<p class="vat-note">All fees are stated in GBP. ScutariLabs Ltd is currently below the '
    '£90,000 HMRC VAT registration threshold, so no VAT is currently added to invoices.</p>'
)

FOOTER_LEGAL_TEXT = (
    "© 2026 ScutariLabs Ltd. Registered in England &amp; Wales (Company No. 17615840), "
    "128 City Road, London, EC1V 2NX. ScutariLabs aligns compliance workflows with published UK "
    "statutory guidance and does not claim official Home Office, SIA, BSR, RSH, CQC, or Gas Safe "
    "Register endorsement."
)

ORG_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "ScutariLabs Ltd",
    "legalName": "ScutariLabs Ltd",
    "url": f"{SITE_URL}/",
    "identifier": "17615840",
    "email": "security@scutarilabs.com",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "128 City Road",
        "addressLocality": "London",
        "postalCode": "EC1V 2NX",
        "addressCountry": "GB",
    },
    "contactPoint": [
        {
            "@type": "ContactPoint",
            "contactType": "sales",
            "email": "admin@scutarilabs.com",
            "areaServed": "GB",
        },
        {
            "@type": "ContactPoint",
            "contactType": "security",
            "email": "security@scutarilabs.com",
            "areaServed": "GB",
        },
    ],
    "sameAs": ["https://github.com/ScutariLabs"],
}

SOFTWARE_OFFERS_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    "name": "ScutariLabs Studio Compliance Engine",
    "applicationCategory": "BusinessApplication",
    "operatingSystem": "Web, iOS, Android",
    "url": f"{SITE_URL}/engine",
    "description": (
        "Modular, tamper-evident UK statutory compliance infrastructure featuring offline-resilient "
        "field capture, AM/PM dispatch, Ed25519 cryptographic signing, and isolated single-tenant databases."
    ),
    "provider": {
        "@type": "Organization",
        "name": "ScutariLabs Ltd",
        "url": f"{SITE_URL}/",
        "identifier": "17615840",
    },
    "offers": [
        {
            "@type": "Offer",
            "name": "Core Team (Up to 10 field staff)",
            "price": "399",
            "priceCurrency": "GBP",
            "description": "£0 setup, £399/mo banded compliance SaaS, 1 statutory workflow, 5 free internal office seats.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Growth Team (11–15 field staff)",
            "price": "499",
            "priceCurrency": "GBP",
            "description": "£0 setup, £499/mo banded compliance SaaS with AM/PM dispatch board and renewal alerts, 5 free office seats.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Scale Operations (16–20 field staff)",
            "price": "649",
            "priceCurrency": "GBP",
            "description": "£0 setup, £649/mo banded compliance SaaS with Xero/Sage webhooks, Priority UK SLA, and quarterly tuning.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Estate Standard Implementation (Up to 1,000 units or 10 sites)",
            "price": "9500",
            "priceCurrency": "GBP",
            "description": "£9,500 milestone implementation plus £1,195/mo operating fee for 2–3 unified statutory modules.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Estate Portfolio Implementation (1,001–5,000 units or 11–25 sites)",
            "price": "14500",
            "priceCurrency": "GBP",
            "description": "£14,500 milestone implementation plus £1,895/mo operating fee for the full 5-module statutory stack.",
            "url": f"{SITE_URL}/pricing",
        },
    ],
}

NAV_ITEMS = [
    ("Compliance Engine", "/engine"),
    ("Industries", "/industries"),
    ("Live Demo", "/demo"),
    ("Security", "/security"),
    ("Pricing", "/pricing"),
]


def render_json_ld(blocks):
    out = []
    for block in blocks:
        serialized = json.dumps(block, indent=2, ensure_ascii=False)
        out.append(f'<script type="application/ld+json">\n{serialized}\n</script>')
    return "\n  ".join(out)


def render_header(active_path="/", has_local_scope=True):
    cta_href = "#scope" if has_local_scope else "/pricing#scope"
    desktop_links = []
    mobile_links = []
    for label, href in NAV_ITEMS:
        is_active = (
            active_path == href
            or (href == "/industries" and active_path.startswith("/industries"))
        )
        aria = ' aria-current="page"' if is_active else ""
        desktop_links.append(f'<li><a href="{href}"{aria}>{label}</a></li>')
        mobile_links.append(f'<li><a class="mobile-nav-link" href="{href}"{aria}>{label}</a></li>')

    return f"""  <header class="site-header">
    <div class="container header-inner">
      <a href="/" class="brand-group" aria-label="ScutariLabs Studio home">
        <span class="brand-mark" aria-hidden="true">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
          </svg>
        </span>
        <span>ScutariLabs</span>
        <span class="brand-pill">STUDIO</span>
      </a>

      <nav class="nav-desktop" aria-label="Primary navigation">
        <ul class="nav-list">
          {"".join(desktop_links)}
        </ul>
      </nav>

      <div class="header-actions">
        <a href="{cta_href}" class="btn btn-primary btn-sm btn-header-cta">Book Scoping Call</a>
        <button class="mobile-toggle" type="button" aria-label="Toggle navigation menu" aria-expanded="false" data-mobile-toggle>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
            <line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/>
          </svg>
        </button>
      </div>
    </div>
    <div class="mobile-drawer" data-mobile-drawer>
      <ul>
        {"".join(mobile_links)}
      </ul>
      <a href="{cta_href}" class="btn btn-primary btn-block">Book Scoping Call</a>
    </div>
  </header>"""


def render_footer():
    return f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <h4>Platform</h4>
          <ul>
            <li><a href="/engine">Compliance Engine</a></li>
            <li><a href="/demo">Live Gas Demo</a></li>
            <li><a href="/pricing">Pricing (GBP)</a></li>
            <li><a href="/security">Security &amp; Trust Center</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Industries</h4>
          <ul>
            <li><a href="/industries/gas-heating">Gas &amp; Commercial Heating</a></li>
            <li><a href="/industries/housing-associations">Housing Associations</a></li>
            <li><a href="/industries/martyns-law">Martyn&#39;s Law Estates</a></li>
            <li><a href="/industries/block-management">BTR &amp; Block Management</a></li>
            <li><a href="/industries/care-healthcare">Care &amp; Healthcare Estates</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>R&amp;D &amp; Resources</h4>
          <ul>
            <li><a href="/labs">ScutariLabs Labs</a></li>
            <li><a href="/blog">Engineering Blog</a></li>
            <li><a href="/labs#apps">Travel Safe AI</a></li>
            <li><a href="/labs#apps">RoomClear</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Company &amp; Legal</h4>
          <ul>
            <li><a href="/privacy">Privacy Policy</a></li>
            <li><a href="/terms">Terms of Service</a></li>
            <li><a href="/support">App Support &amp; Policies</a></li>
            <li><a href="mailto:security@scutarilabs.com">Security Disclosure (security@scutarilabs.com)</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-legal">
        {FOOTER_LEGAL_TEXT}
      </div>
    </div>
  </footer>"""


def render_scoping_form(source_route, heading="Book a 20-Minute Statutory Scoping Call", subtitle=None, default_org=""):
    sub = subtitle or (
        "Share your statutory workflows, team or estate scale, and current bottleneck. "
        "We respond within 1 UK business day with an architecture outline and Option 1 GBP pricing confirmation."
    )
    org_options = [
        "Regulated Gas / Heating / Plant Contractor",
        "Housing Association / Social Landlord",
        "Multi-Site Venue / Hospitality / Martyn's Law Estate",
        "BTR / PBSA / Block Managing Agent",
        "Care Home Group / Private Healthcare Estate",
        "FRA / Water Hygiene Consultancy",
        "Other UK Statutory Duty-Holder",
    ]
    org_html = "".join(
        f'<option value="{opt}"{" selected" if opt == default_org else ""}>{opt}</option>'
        for opt in org_options
    )
    tag = f"[Lead: {source_route}]"
    return f"""  <section class="section-subtle" id="scope">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">Scoping &amp; Rollout</span>
        <h2>{heading}</h2>
        <p>{sub}</p>
      </div>
      <div class="form-card">
        <form data-scutari-form data-ajax-endpoint="{FORM_AJAX}" action="{FORM_ACTION}" method="POST">
          <input type="hidden" name="source_page" value="{tag}">
          <input type="hidden" name="_subject" value="ScutariLabs Scoping Enquiry {tag}">
          <input type="hidden" name="_captcha" value="false">
          <div class="hp-field" aria-hidden="true">
            <label for="hp-{source_route.strip('/').replace('/', '-') or 'home'}">Leave blank</label>
            <input type="text" id="hp-{source_route.strip('/').replace('/', '-') or 'home'}" name="_honey" tabindex="-1" autocomplete="off">
          </div>

          <div class="form-grid">
            <div class="form-field">
              <label class="form-label" for="scope-name">Full name</label>
              <input class="form-input" id="scope-name" name="name" type="text" autocomplete="name" required placeholder="e.g. Claire Henderson">
            </div>
            <div class="form-field">
              <label class="form-label" for="scope-email">Work email</label>
              <input class="form-input" id="scope-email" name="email" type="email" autocomplete="email" required placeholder="name@organisation.co.uk">
            </div>
            <div class="form-field">
              <label class="form-label" for="scope-org">Organisation type</label>
              <select class="form-select" id="scope-org" name="organisation_type" required>
                {org_html}
              </select>
            </div>
            <div class="form-field">
              <label class="form-label" for="scope-scale">Target Option 1 scale</label>
              <select class="form-select" id="scope-scale" name="option1_scale" required>
                <option value="Core Team (Up to 10 field staff — £399/mo, £0 setup)">Core Team — Up to 10 field staff (£399/mo · £0 setup)</option>
                <option value="Growth Team (11–15 field staff — £499/mo, £0 setup)">Growth Team — 11–15 field staff (£499/mo · £0 setup)</option>
                <option value="Scale Operations (16–20 field staff — £649/mo, £0 setup)">Scale Operations — 16–20 field staff (£649/mo · £0 setup)</option>
                <option value="Estate Standard (Up to 1,000 units or 10 sites — £9,500 + £1,195/mo)">Estate Standard — Up to 1,000 units or 10 sites (£9,500 + £1,195/mo)</option>
                <option value="Estate Portfolio (1,001–5,000 units or 11–25 sites — £14,500 + £1,895/mo)">Estate Portfolio — 1,001–5,000 units or 11–25 sites (£14,500 + £1,895/mo)</option>
                <option value="Enterprise Custom (5,000+ units or 25+ sites — Scoped)">Enterprise Custom — 5,000+ units or 25+ sites (Scoped)</option>
              </select>
            </div>
            <div class="form-field form-field-full">
              <span class="form-label">Priority statutory workflows</span>
              <div class="checkbox-grid">
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Gas Safety (CP12 / GIUSP / Plant Rooms)"> <span>Gas Safety (CP12, GIUSP, 8-Week Plant)</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Fire Risk Assessments (PAS 79 / s.156 / PEEPs)"> <span>Fire Safety (PAS 79, s.156, PEEPs)</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Water Hygiene (ACOP L8 / HTM 04-01 / TMV)"> <span>Water Hygiene (ACOP L8 / HTM 04-01)</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Awaab's Law Phase 2 & Big Six"> <span>Awaab&#39;s Law Phase 2 &amp; Big Six</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Martyn's Law Multi-Site Estates"> <span>Martyn&#39;s Law Multi-Site Estates</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="BSR Golden Thread & 28-Day BAC Packs"> <span>BSR Golden Thread &amp; 28-Day BAC Packs</span></label>
              </div>
            </div>
            <div class="form-field form-field-full">
              <label class="form-label" for="scope-notes">Current bottleneck &amp; rollout timeline</label>
              <textarea class="form-textarea" id="scope-notes" name="bottleneck" required placeholder="Outline your current systems (e.g. spreadsheets, Tradify/Joblogic/Commusoft, legacy CAFM), site/unit count, and target go-live window."></textarea>
            </div>
          </div>

          <div class="cta-row">
            <button type="submit" class="btn btn-primary btn-lg">Request Scoping Call &rarr;</button>
            <span class="text-muted">Or email <a href="mailto:admin@scutarilabs.com">admin@scutarilabs.com</a> directly.</span>
          </div>
          <div class="form-status" data-form-status role="status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </section>"""


def render_page(
    *,
    title,
    description,
    canonical_path,
    body_html,
    active_path=None,
    has_local_scope=True,
    extra_schemas=None,
):
    canonical_url = f"{SITE_URL}{canonical_path}"
    schemas = [ORG_SCHEMA] + (extra_schemas or [])
    header_html = render_header(active_path or canonical_path, has_local_scope=has_local_scope)
    footer_html = render_footer()
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical_url}">
  <meta property="og:locale" content="en_GB">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="ScutariLabs Studio">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="stylesheet" href="/css/main.css">
  {render_json_ld(schemas)}
</head>
<body>
{header_html}
  <main>
{body_html}
  </main>
{footer_html}
  <script src="/js/app.js" defer></script>
</body>
</html>
"""
