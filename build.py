import html
import os

import markdown

from site_src.layout import DEMO_SANDBOX_NOTE, DEMO_URL, FRA_DEMO_URL, SITE_URL, render_page
from site_src.pages_core import (
    build_demo,
    build_engine,
    build_home,
    build_labs,
    build_pricing,
    build_security,
)
from site_src.pages_industries import (
    build_block_management,
    build_fra,
    build_gas_heating,
    build_housing,
    build_industries_hub,
)
from site_src.pages_legal import (
    build_404,
    build_privacy,
    build_roomclear_privacy,
    build_support,
    build_terms,
    build_travelsafe_privacy,
)

BUILD_DATE = "2026-12-25"

REDIRECTS_CONTENT = """# ScutariLabs Permanent 301 Redirects
# NOTE: /travel-safe-ai/privacy and /roomclear/privacy are real static HTML files and are NEVER redirected.

/studio                         /                   301
/studio/                        /                   301
/studio/*                       /engine             301

/industries/martyns-law         /industries         301
/industries/martyns-law/        /industries         301
/industries/care-healthcare     /industries         301
/industries/care-healthcare/    /industries         301

/travel-safe-ai                 /labs#apps          301
/travel-safe-ai/                /labs#apps          301
/travelsafe.html                /labs#apps          301
/roomclear                      /labs#apps          301
/roomclear/                     /labs#apps          301
/roomclear.html                 /labs#apps          301

/scutaricore                    /labs#sdks          301
/scutaricore/                   /labs#sdks          301
/scutari-audio-core             /labs#sdks          301
/sdk                            /labs#sdks          301
/sdk/                           /labs#sdks          301
/sdk.html                       /labs#sdks          301
/sdk/scutaricore                /labs#sdks          301
/sdk/scutaricore/               /labs#sdks          301
/sdks                           /labs#sdks          301

/apps                           /labs#apps          301
/products                       /labs               301
/commercial-license             /labs#sdk-inquiry   301
/commercial-licensing.html      /labs#sdk-inquiry   301
/licensing                      /labs#sdk-inquiry   301

/stillnet                       /labs               301
/offline-auto-invoice           /labs               301
/safedrive                      /labs               301
/dashvault                      /labs               301

/portfolio                      /industries         301
/portfolio/                     /industries         301
/portfolio.html                 /industries         301
/security.html                  /security           301
/blog/scutarilabs-studio-overcoming-bottlenecks.html /engine 301
"""

ROBOTS_CONTENT = """User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Googlebot
Allow: /

User-agent: *
Allow: /

Sitemap: https://scutarilabs.com/sitemap.xml
"""

PROTECTED_PRESERVED_FILES = [
    "travelsafe-privacy.html",
    "roomclear-privacy.html",
    "travelsafe-terms.html",
    "roomclear-terms.html",
    "CNAME",
    ".nojekyll",
]


def write_file(path, content):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"Built: {path}")


def render_redirect_stub(target_path, title="Redirecting… | ScutariLabs Studio"):
    target_url = f"{SITE_URL}{target_path}"
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{target_url}">
  <meta http-equiv="refresh" content="0;url={target_path}">
  <link rel="icon" href="/favicon.ico" sizes="any">
</head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; padding: 48px 24px; color: #0F172A; background: #FFFFFF;">
  <p>This page has moved to <a href="{target_path}" style="color: #1D4ED8;">{target_url}</a>.</p>
</body>
</html>
"""


def build_blog():
    os.makedirs("blog_content", exist_ok=True)
    os.makedirs("blog", exist_ok=True)

    article_cta = f"""
      <div class="callout callout-blue mt-32">
        <p class="callout-title">Explore ScutariLabs Studio Compliance Engine</p>
        <p class="mt-12">Simple offline field capture, AM/PM dispatch, and tamper-evident records for UK Gas Safety contractors and Fire Risk Assessments (FRA).</p>
        <div class="cta-row mt-16">
          <a href="{DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Try the demo (Gas) &rarr;</a>
          <a href="{FRA_DEMO_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-sm">Try the FRA demo &rarr;</a>
          <a href="/pricing#scope" class="btn btn-secondary btn-sm">Book a 20-minute call</a>
        </div>
        {DEMO_SANDBOX_NOTE}
      </div>"""

    posts = []
    for filename in sorted(os.listdir("blog_content")):
        if not filename.endswith(".md"):
            continue
        with open(os.path.join("blog_content", filename), "r", encoding="utf-8") as f:
            raw = f.read()

        parts = raw.split("---")
        title = filename.replace(".md", "").replace("-", " ")
        pub_date = BUILD_DATE
        description = "Engineering research and technical publications from ScutariLabs Ltd."
        if len(parts) >= 3:
            frontmatter = parts[1]
            md_body = "---".join(parts[2:])
            for line in frontmatter.splitlines():
                if line.startswith("title:"):
                    title = line.split(":", 1)[1].strip().strip('"').strip("'")
                elif line.startswith("date:"):
                    pub_date = line.split(":", 1)[1].strip().strip('"').strip("'")
                elif line.startswith("description:"):
                    description = line.split(":", 1)[1].strip().strip('"').strip("'")
        else:
            md_body = raw

        # Strip leading markdown H1 when present so each blog article renders a single <h1>
        stripped_lines = md_body.lstrip().splitlines()
        if stripped_lines and stripped_lines[0].startswith("# "):
            md_body = "\n".join(stripped_lines[1:]).lstrip()

        html_body = markdown.markdown(md_body, extensions=["tables", "fenced_code"])
        out_name = filename.replace(".md", ".html")
        canonical = f"/blog/{out_name}"
        article_schema = {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": title,
            "datePublished": pub_date,
            "description": description,
            "url": f"{SITE_URL}{canonical}",
            "author": {"@type": "Organization", "name": "ScutariLabs Ltd", "url": f"{SITE_URL}/"},
            "publisher": {"@type": "Organization", "name": "ScutariLabs Ltd", "url": f"{SITE_URL}/"},
        }
        body_html = f"""  <section class="section">
    <div class="container-narrow prose">
      <a href="/blog" class="text-muted">&larr; Back to Engineering Blog</a>
      <h1 class="mt-16">{html.escape(title)}</h1>
      <p class="text-muted mt-12">Published {html.escape(pub_date)} · ScutariLabs Engineering</p>
      <div class="mt-32">
        {html_body}
      </div>
      {article_cta}
    </div>
  </section>"""

        page_html = render_page(
            title=f"{html.escape(title)} | ScutariLabs Engineering Blog",
            description=html.escape(description),
            canonical_path=canonical,
            body_html=body_html,
            active_path="/blog",
            has_local_scope=False,
            extra_schemas=[article_schema],
        )
        write_file(os.path.join("blog", out_name), page_html)
        posts.append({"title": title, "date": pub_date, "url": canonical, "description": description})

    posts.sort(key=lambda p: p["date"], reverse=True)

    cards = []
    for p in posts:
        cards.append(
            f"""        <a class="card" href="{p['url']}" style="color: inherit;">
          <span class="text-muted mono">{html.escape(p['date'])}</span>
          <h2 class="card-h3 mt-12">{html.escape(p['title'])}</h2>
          <p class="mt-12">{html.escape(p['description'])}</p>
          <div class="card-footer"><span style="color: var(--accent-primary); font-weight: 600;">Read publication &rarr;</span></div>
        </a>"""
        )

    index_body = f"""  <section class="hero">
    <div class="container">
      <div class="hero-narrow">
        <span class="eyebrow">Engineering Publications</span>
        <h1>Engineering Blog</h1>
        <p class="lead">Technical publications covering offline cryptography, zero-cloud architectures, and UK statutory compliance engineering.</p>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <div class="grid-2">
        {"".join(cards)}
      </div>
    </div>
  </section>"""

    collection_schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "ScutariLabs Engineering Blog",
        "url": f"{SITE_URL}/blog",
        "publisher": {"@type": "Organization", "name": "ScutariLabs Ltd", "url": f"{SITE_URL}/"},
    }
    blog_index_html = render_page(
        title="Engineering Blog | ScutariLabs Studio",
        description="Technical research and engineering publications on offline cryptography, zero-cloud systems, and UK compliance engineering by ScutariLabs Ltd.",
        canonical_path="/blog",
        body_html=index_body,
        active_path="/blog",
        has_local_scope=False,
        extra_schemas=[collection_schema],
    )
    write_file("blog/index.html", blog_index_html)
    write_file("blog.html", blog_index_html)
    return posts


def build_sitemap(blog_posts):
    core_urls = [
        ("/", "1.0"),
        ("/engine", "0.95"),
        ("/industries", "0.95"),
        ("/industries/gas-heating", "0.95"),
        ("/industries/fire-risk-assessments", "0.95"),
        ("/industries/housing-associations", "0.90"),
        ("/industries/block-management", "0.90"),
        ("/pricing", "0.95"),
        ("/demo", "0.90"),
        ("/security", "0.90"),
        ("/labs", "0.85"),
        ("/blog", "0.80"),
        ("/privacy", "0.60"),
        ("/terms", "0.60"),
        ("/support", "0.60"),
        ("/travel-safe-ai/privacy", "0.50"),
        ("/roomclear/privacy", "0.50"),
    ]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, prio in core_urls:
        lines.append(
            f"  <url><loc>{SITE_URL}{path}</loc><lastmod>{BUILD_DATE}</lastmod><priority>{prio}</priority></url>"
        )
    for post in blog_posts:
        lastmod = post["date"] if len(post["date"]) == 10 else BUILD_DATE
        lines.append(
            f"  <url><loc>{SITE_URL}{post['url']}</loc><lastmod>{lastmod}</lastmod><priority>0.70</priority></url>"
        )
    lines.append("</urlset>\n")
    write_file("sitemap.xml", "\n".join(lines))


def verify_preserved_files():
    missing = [p for p in PROTECTED_PRESERVED_FILES if not os.path.isfile(p)]
    if missing:
        raise SystemExit(f"CRITICAL ERROR: Preserved file(s) missing: {', '.join(missing)}")


def main():
    verify_preserved_files()

    # Ensure conflicting root security.html never exists (GitHub Pages prefers .html over /security/index.html)
    if os.path.exists("security.html"):
        os.remove("security.html")

    # 1. Core active routes
    routes = {
        "index.html": build_home(),
        "engine/index.html": build_engine(),
        "industries/index.html": build_industries_hub(),
        "industries/gas-heating/index.html": build_gas_heating(),
        "industries/fire-risk-assessments/index.html": build_fra(),
        "industries/housing-associations/index.html": build_housing(),
        "industries/block-management/index.html": build_block_management(),
        "pricing/index.html": build_pricing(),
        "demo/index.html": build_demo(),
        "security/index.html": build_security(),
        "labs/index.html": build_labs(),
        "404.html": build_404(),
    }

    # 2. Legal, Support & Standalone Google Play Privacy Policies (clean + legacy .html mirrors)
    privacy_html = build_privacy()
    terms_html = build_terms()
    support_html = build_support()
    tsai_privacy_html = build_travelsafe_privacy()
    rc_privacy_html = build_roomclear_privacy()
    routes.update(
        {
            "privacy/index.html": privacy_html,
            "privacy.html": privacy_html,
            "terms/index.html": terms_html,
            "terms.html": terms_html,
            "support/index.html": support_html,
            "contact.html": support_html,
            "travel-safe-ai/privacy/index.html": tsai_privacy_html,
            "travelsafe-privacy.html": tsai_privacy_html,
            "roomclear/privacy/index.html": rc_privacy_html,
            "roomclear-privacy.html": rc_privacy_html,
        }
    )

    # 3. GitHub Pages static redirect stubs for legacy non-vertical routes (NEVER create security.html or removed vertical dirs)
    redirect_stubs = {
        "studio/index.html": "/",
        "travel-safe-ai/index.html": "/labs#apps",
        "travelsafe.html": "/labs#apps",
        "roomclear/index.html": "/labs#apps",
        "roomclear.html": "/labs#apps",
        "sdk/index.html": "/labs#sdks",
        "sdk.html": "/labs#sdks",
        "sdk/scutaricore/index.html": "/labs#sdks",
        "scutaricore/index.html": "/labs#sdks",
        "scutari-audio-core/index.html": "/labs#sdks",
        "sdks/index.html": "/labs#sdks",
        "apps/index.html": "/labs#apps",
        "products/index.html": "/labs",
        "commercial-licensing.html": "/labs#sdk-inquiry",
        "commercial-license/index.html": "/labs#sdk-inquiry",
        "licensing/index.html": "/labs#sdk-inquiry",
        "portfolio/index.html": "/industries",
        "portfolio.html": "/industries",
        "blog/scutarilabs-studio-overcoming-bottlenecks.html": "/engine",
    }
    for stub_path, target in redirect_stubs.items():
        routes[stub_path] = render_redirect_stub(target)

    for out_path, html_content in routes.items():
        write_file(out_path, html_content)

    # 4. Blog posts + index
    blog_posts = build_blog()

    # 5. Redirects, Sitemap, Robots
    write_file("_redirects", REDIRECTS_CONTENT)
    write_file("robots.txt", ROBOTS_CONTENT)
    build_sitemap(blog_posts)

    verify_preserved_files()
    print(f"Build complete: {len(routes)} core/legal routes + {len(blog_posts)} blog posts verified.")


if __name__ == "__main__":
    main()
