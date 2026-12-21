import hashlib
import json
import os

SITE_URL = "https://scutarilabs.com"
DEMO_URL = "https://demo-gas.scutarilabs.workers.dev"
OG_IMAGE = f"{SITE_URL}/assets/og-compliance-engine-v2.png"
FORM_ACTION = "https://formsubmit.co/admin@scutarilabs.com"
FORM_AJAX = "https://formsubmit.co/ajax/admin@scutarilabs.com"

VAT_NOTE_HTML = (
    '<p class="vat-note">All prices in GBP. No VAT currently charged '
    '(below HMRC £90,000 threshold).</p>'
)

DEMO_SANDBOX_NOTE = '<p class="demo-note">Interactive sandbox — use sample data only.</p>'

FOOTER_LEGAL_TEXT = (
    "© 2026 ScutariLabs Ltd. Registered in England &amp; Wales (Company No. 17615840), "
    "128 City Road, London, EC1V 2NX. ScutariLabs aligns compliance workflows with published UK "
    "statutory guidance and does not claim official BSR, RSH, HSE, or Gas Safe Register endorsement."
)


def asset_version(filepath):
    if os.path.isfile(filepath):
        with open(filepath, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()[:8]
    return "v2"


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
        "Offline field capture and cryptographically signed records for UK Gas Safety, "
        "Fire Risk Assessments (FRA), and statutory estate compliance."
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
            "name": "Core Team (Up to 10 field staff + 5 free office seats)",
            "price": "459",
            "priceCurrency": "GBP",
            "description": "£0 setup, £459/month banded compliance SaaS for Gas Safety or Fire Risk Assessments.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Growth Team (11–15 field staff + 5 free office seats)",
            "price": "619",
            "priceCurrency": "GBP",
            "description": "£0 setup, £619/month banded compliance SaaS with AM/PM dispatch and renewal alerts.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Scale Operations (16–20 field staff + 5 free office seats)",
            "price": "769",
            "priceCurrency": "GBP",
            "description": "£0 setup, £769/month banded compliance SaaS with Xero/Sage webhooks and Priority UK SLA.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Estate Standard Implementation (Up to 1,000 units or 10 blocks/sites)",
            "price": "10950",
            "priceCurrency": "GBP",
            "description": "£10,950 milestone implementation plus £1,450/month for unified Gas Safety, FRA, Awaab's Law, and ACOP L8 workflows.",
            "url": f"{SITE_URL}/pricing",
        },
        {
            "@type": "Offer",
            "name": "Estate Portfolio Implementation (1,001–5,000 units or 11–25 blocks/sites)",
            "price": "14500",
            "priceCurrency": "GBP",
            "description": "£14,500 milestone implementation plus £1,895/month for full multi-module estate compliance and two-way sync.",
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


def render_favicon_links():
    return """  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">"""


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
            <li><a href="/industries/gas-heating">Gas Safety &amp; Heating</a></li>
            <li><a href="/industries/fire-risk-assessments">Fire Risk Assessments (FRA)</a></li>
            <li><a href="/industries/housing-associations">Housing Associations</a></li>
            <li><a href="/industries/block-management">BTR &amp; Block Management</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>R&amp;D &amp; Resources</h4>
          <ul>
            <li><a href="/labs">Labs</a></li>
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


def render_scoping_form(source_route, heading="Book a Scoping Call", subtitle=None, default_org=""):
    sub = subtitle or (
        "Share your statutory workflows and team or estate scale. "
        "We reply within 1 UK business day with an architecture outline and rollout plan."
    )
    org_options = [
        "Gas & Commercial Heating Contractor",
        "Fire Risk Assessment (FRA) Consultancy",
        "Housing Association / Social Landlord",
        "BTR / PBSA / Block Managing Agent",
        "In-House DLO / Regulated Estate",
    ]
    org_html = "".join(
        f'<option value="{opt}"{" selected" if opt == default_org else ""}>{opt}</option>'
        for opt in org_options
    )
    tag = f"[Lead: {source_route}]"
    hp_id = "hp-" + (source_route.strip("/").replace("/", "-") or "home")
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
            <label for="{hp_id}">Leave blank</label>
            <input type="text" id="{hp_id}" name="_honey" tabindex="-1" autocomplete="off">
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
              <label class="form-label" for="scope-scale">Target tier</label>
              <select class="form-select" id="scope-scale" name="target_tier" required>
                <option value="Core Team (Up to 10 field staff — £459/month, £0 setup)">Core Team — Up to 10 field staff (£459/month · £0 setup)</option>
                <option value="Growth Team (11–15 field staff — £619/month, £0 setup)">Growth Team — 11–15 field staff (£619/month · £0 setup)</option>
                <option value="Scale Operations (16–20 field staff — £769/month, £0 setup)">Scale Operations — 16–20 field staff (£769/month · £0 setup)</option>
                <option value="Estate Standard (Up to 1,000 units or 10 blocks — £10,950 + £1,450/month)">Estate Standard — Up to 1,000 units / 10 blocks (£10,950 + £1,450/month)</option>
                <option value="Estate Portfolio (1,001–5,000 units or 11–25 blocks — £14,500 + £1,895/month)">Estate Portfolio — 1,001–5,000 units / 11–25 blocks (£14,500 + £1,895/month)</option>
                <option value="Enterprise Custom (5,000+ units or 25+ sites — Scoped)">Enterprise Custom — 5,000+ units or 25+ sites (Scoped)</option>
              </select>
            </div>
            <div class="form-field form-field-full">
              <span class="form-label">Priority workflows</span>
              <div class="checkbox-grid">
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Gas Safety (CP12 / GIUSP / Plant Rooms)"> <span>Gas Safety (CP12, GIUSP, 8-Week Plant)</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Fire Risk Assessments (s.156 / PAS 79 / Fire Doors)"> <span>Fire Risk Assessments (s.156, PAS 79, Fire Doors)</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="Awaab's Law Phase 2 & Housing Compliance"> <span>Awaab&#39;s Law Phase 2 &amp; Housing Compliance</span></label>
                <label class="checkbox-item"><input type="checkbox" name="workflows[]" value="BSR 28-Day BAC, PEEPs & ACOP L8 Water"> <span>BSR 28-Day BAC, PEEPs &amp; ACOP L8 Water</span></label>
              </div>
            </div>
            <div class="form-field form-field-full">
              <label class="form-label" for="scope-notes">Scope &amp; rollout timeline</label>
              <textarea class="form-textarea" id="scope-notes" name="bottleneck" required placeholder="Briefly describe your site or unit count, current workflow bottlenecks, and target go-live window."></textarea>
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
    css_v = asset_version("css/main.css")
    js_v = asset_version("js/app.js")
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
{render_favicon_links()}
  <link rel="stylesheet" href="/css/main.css?v={css_v}">
  {render_json_ld(schemas)}
</head>
<body>
{header_html}
  <main>
{body_html}
  </main>
{footer_html}
  <script src="/js/app.js?v={js_v}" defer></script>
</body>
</html>
"""
