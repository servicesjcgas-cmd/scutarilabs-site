import hashlib
import json
import os

from site_src.pricing_config import (
    VAT_FOOTNOTE,
    build_tier_offers_schema,
)

SITE_URL = "https://scutarilabs.com"
DEMO_URL = "https://demo-gas.scutarilabs.workers.dev"
FRA_DEMO_URL = "https://demo-fra.scutarilabs.workers.dev/"
CONTACT_EMAIL = "admin@scutarilabs.com"
OG_IMAGE = f"{SITE_URL}/assets/og-compliance-engine-v2.png"
FORM_ACTION = f"https://formsubmit.co/{CONTACT_EMAIL}"
FORM_AJAX = f"https://formsubmit.co/ajax/{CONTACT_EMAIL}"

VAT_NOTE_HTML = f'<p class="vat-note">{VAT_FOOTNOTE}</p>'

DEMO_SANDBOX_NOTE = (
    '<p class="demo-note">Interactive sandboxes using sample data only — no installation required.</p>'
)
GAS_DEMO_ACCESS_NOTE = (
    '<p class="demo-note">Interactive Gas &amp; Heating sandbox — sample data only.</p>'
)
FRA_DEMO_ACCESS_NOTE = (
    '<p class="demo-note">Interactive Fire Risk Assessment sandbox — sample data only.</p>'
)

FOOTER_LEGAL_TEXT = (
    "© 2026 ScutariLabs Ltd. Registered in England &amp; Wales (Company No. 17615840), "
    "128 City Road, London, EC1V 2NX. Built for Gas Safe registered contractors and UK fire risk "
    "assessors. ScutariLabs aligns compliance workflows with published UK statutory guidance and "
    "does not claim official BSR, RSH, HSE, BSI, or Gas Safe Register endorsement."
)


def asset_version(filepath):
    if os.path.isfile(filepath):
        with open(filepath, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()[:8]
    return "v3"


ORG_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "ScutariLabs Ltd",
    "legalName": "ScutariLabs Ltd",
    "url": f"{SITE_URL}/",
    "identifier": "17615840",
    "email": "security@scutarilabs.com",
    "founder": {
        "@type": "Person",
        "name": "Stefan Carrington",
        "email": "stefan@scutarilabs.com",
    },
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
        "Offline field capture and cryptographically signed, tamper-evident records for UK Gas "
        "Safety contractors, Fire Risk Assessments (BS 9792:2025 housing & PAS 79-1:2020 non-housing), "
        "and statutory estate compliance."
    ),
    "provider": {
        "@type": "Organization",
        "name": "ScutariLabs Ltd",
        "url": f"{SITE_URL}/",
        "identifier": "17615840",
    },
    "offers": build_tier_offers_schema(SITE_URL)
    + [
        {
            "@type": "Offer",
            "name": "Estate Standard Implementation (Up to 1,000 units or 10 blocks/sites)",
            "price": "10950",
            "priceCurrency": "GBP",
            "description": "£10,950 milestone implementation plus £1,450/month ex-VAT for unified Gas Safety, FRA, Awaab's Law, and ACOP L8 workflows.",
            "url": f"{SITE_URL}/pricing#estate-suites",
        },
        {
            "@type": "Offer",
            "name": "Estate Portfolio Implementation (1,001–5,000 units or 11–25 blocks/sites)",
            "price": "14500",
            "priceCurrency": "GBP",
            "description": "£14,500 milestone implementation plus £1,895/month ex-VAT for full multi-module estate compliance and integrations configured on request.",
            "url": f"{SITE_URL}/pricing#estate-suites",
        },
    ],
}

NAV_ITEMS = [
    ("Compliance Engine", "/engine"),
    ("Industries", "/industries"),
    ("Live Demos", "/demo"),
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
    call_href = "#scope" if has_local_scope else "/pricing#scope"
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
        <a href="{call_href}" class="btn btn-secondary btn-sm btn-header-cta">Book a 20-minute call</a>
        <a href="/demo" class="btn btn-primary btn-sm btn-header-cta">Try the demo</a>
        <button class="mobile-toggle" type="button" aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="mobile-nav-drawer" data-mobile-toggle>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
            <line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/>
          </svg>
        </button>
      </div>
    </div>
    <div class="mobile-drawer" id="mobile-nav-drawer" data-mobile-drawer hidden>
      <ul>
        {"".join(mobile_links)}
      </ul>
      <div class="mobile-drawer-actions">
        <a href="/demo" class="btn btn-primary btn-block">Try the demo</a>
        <a href="{call_href}" class="btn btn-secondary btn-block">Book a 20-minute call</a>
      </div>
    </div>
  </header>"""


def render_footer():
    return f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <p class="footer-heading">Platform</p>
          <ul>
            <li><a href="/engine">Compliance Engine</a></li>
            <li><a href="/demo">Live Demos (Gas &amp; FRA)</a></li>
            <li><a href="/pricing">Pricing (GBP)</a></li>
            <li><a href="/security">Security &amp; Trust Center</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <p class="footer-heading">Industries</p>
          <ul>
            <li><a href="/industries/gas-heating">Gas Safety &amp; Heating</a></li>
            <li><a href="/industries/fire-risk-assessments">Fire Risk Assessments (FRA)</a></li>
            <li><a href="/industries/housing-associations">Housing Associations</a></li>
            <li><a href="/industries/block-management">BTR &amp; Block Management</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <p class="footer-heading">R&amp;D &amp; Resources</p>
          <ul>
            <li><a href="/labs">Labs</a></li>
            <li><a href="/blog">Engineering Blog</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <p class="footer-heading">Company &amp; Legal</p>
          <ul>
            <li><a href="/privacy">Privacy Policy</a></li>
            <li><a href="/terms">Terms of Service</a></li>
            <li><a href="/support">Support &amp; Policies</a></li>
            <li><a href="mailto:security@scutarilabs.com">Security Disclosure (security@scutarilabs.com)</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-legal">
        {FOOTER_LEGAL_TEXT}
      </div>
    </div>
  </footer>"""


def render_short_enquiry_form(
    *,
    section_id="scope",
    source_tag="[Lead: /]",
    subject_line="ScutariLabs 20-Minute Call Request",
    eyebrow="Direct Engineering Desk",
    heading="Book a 20-minute call",
    subtitle=(
        'Speak directly with Stefan Carrington (<a href="mailto:stefan@scutarilabs.com">stefan@scutarilabs.com</a>) at ScutariLabs Ltd. '
        "Leave your details and we will reply within 1 UK business day to arrange a 20-minute walkthrough."
    ),
    button_label="Book a 20-minute call &rarr;",
    direct_email="admin@scutarilabs.com",
    direct_email_label="Or email",
    section_class="section-subtle",
):
    slug = (
        section_id.strip()
        + "-"
        + "".join(c if c.isalnum() else "-" for c in source_tag.lower()).strip("-")
    )
    return f"""  <section class="{section_class}" id="{section_id}">
    <div class="container-narrow">
      <div class="section-head">
        <span class="eyebrow">{eyebrow}</span>
        <h2>{heading}</h2>
        <p>{subtitle}</p>
      </div>
      <div class="form-card">
        <form data-scutari-form data-ajax-endpoint="{FORM_AJAX}" action="{FORM_ACTION}" method="POST">
          <input type="hidden" name="source_page" value="{source_tag}">
          <input type="hidden" name="_subject" value="{subject_line} {source_tag}">
          <input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="selected_tier" value="" data-tier-hidden>
          <div class="hp-field" aria-hidden="true">
            <label for="hp-{slug}">Leave blank</label>
            <input type="text" id="hp-{slug}" name="_honey" tabindex="-1" autocomplete="off">
          </div>

          <p class="selected-tier-note" data-tier-banner hidden></p>

          <div class="form-grid">
            <div class="form-field">
              <label class="form-label" for="name-{slug}">Name</label>
              <input class="form-input" id="name-{slug}" name="name" type="text" autocomplete="name" required placeholder="Your full name">
            </div>
            <div class="form-field">
              <label class="form-label" for="company-{slug}">Company</label>
              <input class="form-input" id="company-{slug}" name="company" type="text" autocomplete="organization" required placeholder="Your company or organisation">
            </div>
            <div class="form-field">
              <label class="form-label" for="email-{slug}">Work Email</label>
              <input class="form-input" id="email-{slug}" name="email" type="email" autocomplete="email" required placeholder="name@company.co.uk">
            </div>
            <div class="form-field">
              <label class="form-label" for="phone-{slug}">Phone <span class="label-optional">(optional)</span></label>
              <input class="form-input" id="phone-{slug}" name="phone" type="tel" autocomplete="tel" placeholder="UK landline or mobile">
            </div>
          </div>

          <div class="cta-row">
            <button type="submit" class="btn btn-primary btn-lg">{button_label}</button>
            <span class="text-muted">{direct_email_label} <a href="mailto:{direct_email}">{direct_email}</a> directly.</span>
          </div>
          <div class="form-status" data-form-status role="status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </section>"""


def render_scoping_form(
    source_route,
    heading="Book a 20-minute call",
    subtitle=None,
):
    sub = subtitle or (
        'Speak directly with Stefan Carrington (<a href="mailto:stefan@scutarilabs.com">stefan@scutarilabs.com</a>) at ScutariLabs Ltd. '
        "Leave your details and we will reply within 1 UK business day to arrange your 20-minute walkthrough."
    )
    return render_short_enquiry_form(
        section_id="scope",
        source_tag=f"[Lead: {source_route}]",
        subject_line="ScutariLabs 20-Minute Call Request",
        eyebrow="Next Step",
        heading=heading,
        subtitle=sub,
        button_label="Book a 20-minute call &rarr;",
        direct_email="admin@scutarilabs.com",
        direct_email_label="Or email",
        section_class="section-subtle",
    )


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
  <a class="skip-link" href="#main-content">Skip to main content</a>
{header_html}
  <main id="main-content">
{body_html}
  </main>
{footer_html}
  <script src="/js/app.js?v={js_v}" defer></script>
</body>
</html>
"""
