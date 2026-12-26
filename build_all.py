# Master Site Generator & Verifier for ScutariLabs Studio Compliance Engine
import json
import os
import re
import subprocess

REQUIRED_OUTPUTS = [
    "index.html",
    "engine/index.html",
    "industries/index.html",
    "industries/gas-heating/index.html",
    "industries/fire-risk-assessments/index.html",
    "industries/housing-associations/index.html",
    "industries/block-management/index.html",
    "pricing/index.html",
    "demo/index.html",
    "security/index.html",
    "labs/index.html",
    "privacy/index.html",
    "terms/index.html",
    "support/index.html",
    "travel-safe-ai/privacy/index.html",
    "roomclear/privacy/index.html",
    "travelsafe-privacy.html",
    "roomclear-privacy.html",
    "404.html",
    "_redirects",
    "sitemap.xml",
    "robots.txt",
]

FORBIDDEN_OUTPUTS = [
    "security.html",
    "industries/martyns-law/index.html",
    "industries/care-healthcare/index.html",
    "blog_content/scutarilabs-studio-overcoming-bottlenecks.md",
]

FORBIDDEN_NON_BLOG_PATTERNS = [
    (r"tamper-proof|tamper proof", "tamper-proof wording"),
    (r"PAS\s*79-1/2", "outdated PAS 79-1/2 wording"),
    (r"inside 7 days", "7-day rollout conflict"),
    (r"\b2 weeks\b", "2-week rollout conflict"),
    (r"£399|£499|£649|£9,500|£1,195", "legacy pricing"),
    (r"Track B", "internal Track B jargon"),
    (r"email us to request demo login|Email for Demo Login Details", "gated login request copy"),
    (r"fonts\.googleapis\.com|googletagmanager\.com|google-analytics\.com|hotjar\.com|intercom\.io", "external tracker/font"),
    (r"ScutariLabs Labs", "deprecated ScutariLabs Labs wording"),
    (r"Shield\s*Portal", "deprecated ShieldPortal wording"),
    (r"buy\.stripe\.com/placeholder", "placeholder Stripe payment link"),
    (r"\bTODO\b|\bFIXME\b|lorem ipsum", "placeholder text"),
]

CORE_B2B_PAGES = [
    "index.html",
    "engine/index.html",
    "industries/index.html",
    "industries/gas-heating/index.html",
    "industries/fire-risk-assessments/index.html",
    "industries/housing-associations/index.html",
    "industries/block-management/index.html",
    "pricing/index.html",
    "demo/index.html",
    "security/index.html",
]


def verify_generated_site():
    errors = []

    # 1. Verify sitemap excludes /sales and removed legacy post
    sitemap = open("sitemap.xml", encoding="utf-8").read()
    if "/sales" in sitemap:
        errors.append("sitemap.xml contains /sales")
    if "scutarilabs-studio-overcoming-bottlenecks" in sitemap:
        errors.append("sitemap.xml still contains removed legacy agency blog post")

    # 2. Verify non-blog generated HTML for forbidden patterns & valid JSON-LD
    for dp, _, fn in os.walk("."):
        if any(seg in dp for seg in (".git", "sales", "site_src", "blog_content", "_posts", "_site")):
            continue
        for f in fn:
            if not f.endswith(".html"):
                continue
            path = os.path.normpath(os.path.join(dp, f))
            txt = open(path, encoding="utf-8").read()

            # Validate every JSON-LD block
            for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S):
                try:
                    json.loads(m.group(1))
                except Exception as exc:
                    errors.append(f"{path}: invalid JSON-LD ({exc})")

            if path.startswith("blog" + os.sep) or path in ("blog_template.html", "travelsafe-terms.html", "roomclear-terms.html"):
                continue

            for pat, label in FORBIDDEN_NON_BLOG_PATTERNS:
                if re.search(pat, txt, re.I):
                    errors.append(f"{path}: matched forbidden pattern ({label})")

    # 3. Verify Travel Safe AI and RoomClear never appear on core B2B pages
    for b2b_path in CORE_B2B_PAGES:
        txt = open(b2b_path, encoding="utf-8").read()
        if re.search(r"Travel Safe|RoomClear", txt, re.I):
            errors.append(f"{b2b_path}: consumer app reference leaked onto B2B page")

    # 3b. Verify Solo tier content stays strictly isolated to industries/gas-heating/index.html
    for dp, _, fn in os.walk("."):
        if any(seg in dp for seg in (".git", "sales", "site_src", "blog_content", "_posts", "_site")):
            continue
        for f in fn:
            if not f.endswith(".html"):
                continue
            path = os.path.normpath(os.path.join(dp, f))
            if path == os.path.normpath("industries/gas-heating/index.html"):
                continue
            txt = open(path, encoding="utf-8").read()
            if re.search(r"Solo Turnkey|Compliance Engine Solo|£695|£1,295|#solo|Single-Engineer Edition|2 active partner", txt, re.I):
                errors.append(f"{path}: Solo tier reference leaked outside industries/gas-heating/index.html")

    # 4. Verify strict Google Play policy isolation
    for policy_path in ("travel-safe-ai/privacy/index.html", "travelsafe-privacy.html", "roomclear/privacy/index.html", "roomclear-privacy.html"):
        txt = open(policy_path, encoding="utf-8").read()
        for forbidden_word in ("Cloudflare", "Supabase", "Stripe", "FormSubmit"):
            if re.search(forbidden_word, txt, re.I):
                errors.append(f"{policy_path}: B2B vendor '{forbidden_word}' leaked into standalone app privacy policy")

    if errors:
        raise SystemExit("VERIFICATION FAILED:\n- " + "\n- ".join(errors))


def main():
    print("ScutariLabs Studio master build executing...")
    subprocess.run(["python", "build.py"], check=True)
    missing = [p for p in REQUIRED_OUTPUTS if not os.path.isfile(p)]
    if missing:
        raise SystemExit(f"CRITICAL ERROR: Required built routes missing: {', '.join(missing)}")
    forbidden = [p for p in FORBIDDEN_OUTPUTS if os.path.exists(p)]
    if forbidden:
        raise SystemExit(f"CRITICAL ERROR: Forbidden legacy routes/files present: {', '.join(forbidden)}")
    verify_generated_site()
    print(f"Verified all {len(REQUIRED_OUTPUTS)} core, legal, Google Play, SEO, and safety checks.")


if __name__ == "__main__":
    main()
