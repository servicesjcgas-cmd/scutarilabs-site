# Master Site Generator for ScutariLabs Studio Compliance Engine
import os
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
]


def main():
    print("ScutariLabs Studio master build executing...")
    subprocess.run(["python", "build.py"], check=True)
    missing = [p for p in REQUIRED_OUTPUTS if not os.path.isfile(p)]
    if missing:
        raise SystemExit(f"CRITICAL ERROR: Required built routes missing: {', '.join(missing)}")
    forbidden = [p for p in FORBIDDEN_OUTPUTS if os.path.exists(p)]
    if forbidden:
        raise SystemExit(f"CRITICAL ERROR: Forbidden legacy routes present: {', '.join(forbidden)}")
    print(f"Verified all {len(REQUIRED_OUTPUTS)} core, legal, Google Play, and SEO routes intact.")


if __name__ == "__main__":
    main()
