import os
import json
import markdown

os.makedirs('blog_content', exist_ok=True)
os.makedirs('blog', exist_ok=True)

with open('blog_template.html', 'r', encoding='utf-8') as f:
    template = f.read()

ARTICLE_CTA_HTML = """
<div style="margin: 32px 0; display: flex; gap: 16px; flex-wrap: wrap;">
  <a href="https://play.google.com/store/apps/details?id=com.scutarilabs.travelsafeai" target="_blank" rel="noopener noreferrer" aria-label="Get Travel Safe AI on Google Play" style="display: inline-flex; align-items: center; gap: 12px; padding: 10px 24px; background-color: #181818; border-radius: 9999px; text-decoration: none; transition: background-color 0.2s ease;" onmouseover="this.style.backgroundColor='#2a2a2a'" onmouseout="this.style.backgroundColor='#181818'">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="#ffffff" style="display: block; flex-shrink: 0;">
      <path d="M6 4l15 8-15 8V4z"/>
    </svg>
    <span style="display: flex; flex-direction: column; text-align: left; line-height: 1.1;">
      <span style="font-size: 11px; color: #cccccc; letter-spacing: 0.05em; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; text-transform: uppercase;">TRAVEL SAFE AI ON</span>
      <span style="font-size: 19px; color: #ffffff; font-weight: 700; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.15;">Google Play</span>
    </span>
  </a>
  <a href="https://play.google.com/store/apps/details?id=com.scutarilabs.roomclear&pcampaignid=web_share" target="_blank" rel="noopener noreferrer" aria-label="Download RoomClear on Google Play" style="display: inline-flex; align-items: center; gap: 12px; padding: 10px 24px; background-color: #181818; border-radius: 9999px; text-decoration: none; transition: background-color 0.2s ease;" onmouseover="this.style.backgroundColor='#2a2a2a'" onmouseout="this.style.backgroundColor='#181818'">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="#ffffff" style="display: block; flex-shrink: 0;">
      <path d="M6 4l15 8-15 8V4z"/>
    </svg>
    <span style="display: flex; flex-direction: column; text-align: left; line-height: 1.1;">
      <span style="font-size: 11px; color: #cccccc; letter-spacing: 0.05em; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; text-transform: uppercase;">ROOMCLEAR ON</span>
      <span style="font-size: 19px; color: #ffffff; font-weight: 700; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.15;">Google Play</span>
    </span>
  </a>
</div>

<div class="bento-card" style="margin-top: 40px; padding: 32px; background: #FFFFFF; border: 1px solid var(--border-hairline);">
  <h3 style="font-size: 1.25rem; margin-bottom: 8px; color: var(--text-primary);">Explore ScutariLabs</h3>
  <p style="font-size: 0.95rem; color: var(--text-secondary); line-height: 1.6; margin-bottom: 20px;">
    Air-gapped mobile applications and on-device machine intelligence SDKs engineered for absolute privacy. Zero cloud telemetry, volatile RAM processing.
  </p>
  <div style="display: flex; gap: 12px; flex-wrap: wrap;">
    <a href="/#apps" class="btn btn-outline btn-sm">Explore Travel Safe AI &amp; RoomClear &rarr;</a>
    <a href="/sdk.html" class="btn btn-primary btn-sm">Building a privacy-first Flutter app? Explore ScutariLabs SDKs &rarr;</a>
  </div>
</div>
"""

post_links = []

for filename in os.listdir('blog_content'):
    if filename.endswith('.md'):
        with open(f'blog_content/{filename}', 'r', encoding='utf-8') as f:
            text = f.read()

        parts = text.split('---')
        title = "Untitled"
        date = ""
        description = "Technical research and updates on zero-cloud mobile security and on-device AI by ScutariLabs."
        if len(parts) >= 3:
            frontmatter = parts[1]
            md_content = '---'.join(parts[2:])
            for line in frontmatter.split('\n'):
                if line.startswith('title:'):
                    title = line.replace('title:', '').strip().strip('"').strip("'")
                if line.startswith('date:'):
                    date = line.replace('date:', '').strip().strip('"').strip("'")
                if line.startswith('description:'):
                    description = line.replace('description:', '').strip().strip('"').strip("'")
        else:
            md_content = text

        html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
        schema_json = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "TechArticle",
  "headline": {json.dumps(title)},
  "datePublished": {json.dumps(date)},
  "author": {{
    "@type": "Organization",
    "name": "ScutariLabs Ltd",
    "url": "https://scutarilabs.com/"
  }},
  "publisher": {{
    "@type": "Organization",
    "name": "ScutariLabs Ltd",
    "url": "https://scutarilabs.com/"
  }},
  "description": {json.dumps(description)}
}}
</script>"""

        final_html = template.replace('{{TITLE}}', title).replace('{{DATE}}', date).replace('{{DESCRIPTION}}', description).replace('{{SCHEMA_JSON}}', schema_json).replace('{{CONTENT}}', html_content).replace('{{ARTICLE_CTA}}', ARTICLE_CTA_HTML)

        out_name = filename.replace('.md', '.html')
        with open(f'blog/{out_name}', 'w', encoding='utf-8') as f:
            f.write(final_html)

        post_links.append({'title': title, 'date': date, 'url': f'/blog/{out_name}'})
        print(f"Built: blog/{out_name}")

post_links.sort(key=lambda x: x['date'], reverse=True)

blog_index_schema = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "name": "ScutariLabs Research & Engineering Publications",
  "url": "https://scutarilabs.com/blog.html",
  "description": "Technical research publications on on-device machine intelligence, air-gapped security, and offline edge computing by ScutariLabs.",
  "publisher": {
    "@type": "Organization",
    "name": "ScutariLabs Ltd",
    "url": "https://scutarilabs.com/"
  }
}
</script>"""

index_html = template.replace('{{TITLE}}', 'Research & Engineering Publications').replace('{{DATE}}', 'All Articles').replace('{{DESCRIPTION}}', 'Technical research publications on on-device machine intelligence, air-gapped security, and offline edge computing by ScutariLabs.').replace('{{SCHEMA_JSON}}', blog_index_schema).replace('{{ARTICLE_CTA}}', '')
cards_html = '<div style="display: flex; flex-direction: column; gap: 20px; margin-top: 24px;">'
for post in post_links:
    cards_html += f'''<a href="{post["url"]}" class="bento-card" style="padding: 24px 28px; text-decoration: none; color: inherit; background: #FFFFFF;">
      <div style="font-size: 0.85rem; color: #0066CC; font-weight: 600; margin-bottom: 6px;">{post["date"]}</div>
      <h2 style="font-size: 1.35rem; color: #1D1D1F; margin-bottom: 8px;">{post["title"]}</h2>
      <div style="color: #6E6E73; font-size: 0.95rem; font-weight: 500;">Read publication &rarr;</div>
    </a>'''
cards_html += '</div>'

index_html = index_html.replace('{{CONTENT}}', cards_html)

with open('blog.html', 'w', encoding='utf-8') as f:
    f.write(index_html)

print("Built: blog.html (Apple Card Index page)")

# Safety Guard: Ensure critical static routes are preserved and never deleted
PROTECTED_STATIC_ROUTES = [
    'studio/index.html',
    'css/studio.css',
    'security/index.html',
    'security.html',
    'portfolio/index.html',
    'css/portfolio.css',
]

for route in PROTECTED_STATIC_ROUTES:
    if not os.path.isfile(route):
        raise SystemExit(f"CRITICAL ERROR: Protected static file '{route}' is missing. Build halted.")

print(f"Verified {len(PROTECTED_STATIC_ROUTES)} protected static routes intact: {', '.join(PROTECTED_STATIC_ROUTES)}")
