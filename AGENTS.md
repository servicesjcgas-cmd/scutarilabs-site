# AGENTS.md — `scutarilabs.com` Engineering & Product Directives

> **Scope:** Authoritative operating manual for all autonomous coding agents (Google Antigravity, Cline, etc.) working inside the `scutarilabs.com` repository.  
> **Rule of Precedence:** If legacy files, old comments, or prior blog posts conflict with this file, **`AGENTS.md` wins**. Never reintroduce deprecated pricing, scrapped apps, or external trackers.

---

## 1. Company Identity & Strategic Architecture

- **Legal Entity:** ScutariLabs Ltd (Registered in England & Wales, Company No. `17615840`)
- **Registered Office:** 128 City Road, London, EC1V 2NX
- **Primary Domain:** `https://scutarilabs.com` (apex canonical; `www.scutarilabs.com` and `getscutari.com` redirect 301 to apex)
- **Live Reference Demo:** `https://demo-gas.scutarilabs.workers.dev` (ungated Gas & Non-Domestic Plant Room Portal)
- **Security Contact:** `security@scutarilabs.com`

### Product Hierarchy (Inversion Rule)
1. **Flagship Product (Primary Funnel):** **ScutariLabs Studio Compliance Engine** — modular, tamper-evident UK statutory compliance infrastructure (offline-resilient field capture, AM/PM dispatch, Ed25519 cryptographic signing, isolated single-tenant databases).
2. **Primary Conversion Wedge:** Lead with the live **Gas & Plant Room Reference Build** to convert both **10–20 engineer regulated contractors** (Banded SaaS) and **Track B UK Statutory Duty-Holders** (Housing Associations, Multi-Site Enhanced Martyn's Law Estates, BTR/PBSA Block Managing Agents, Care Home & Healthcare Groups).
3. **Secondary R&D Proof (`/labs` ONLY):** Consolidate `Travel Safe AI`, `RoomClear`, `ScutariCore`, and `Scutari Audio Core` under `/labs` as verifiable zero-cloud cryptography & edge-AI R&D. Never place consumer apps or SDKs in the primary top navigation bar.

---

## 2. Non-Negotiable Safety & Compliance Guardrails

### A. Google Play Organization Policy Preservation (ZERO TOLERANCE)
ScutariLabs Ltd operates two live production apps on the Google Play Store: **`Travel Safe AI`** and **`RoomClear`**. Automated Google Play crawlers check registered policy URLs; breaking them risks immediate account suspension.

- **LOCKED `200 OK` PATHS (Never delete, rename, or 301-redirect):**
  - `/travel-safe-ai/privacy` (and any existing variant path registered in Play Console)
  - `/roomclear/privacy` (and any existing variant path registered in Play Console)
  - `/privacy`
  - `/terms`
  - `/support`
  - `/.well-known/*` (e.g., `assetlinks.json`), `robots.txt`, and any Search Console verification files
- **Strict Policy Isolation:**
  - `/travel-safe-ai/privacy` and `/roomclear/privacy` MUST remain standalone HTML pages explicitly stating **100% on-device processing, zero cloud servers, and zero personal data collected by ScutariLabs Ltd**.
  - NEVER merge mobile app privacy disclosures into the B2B web/portal `/privacy` page (which references Cloudflare, Supabase, Stripe, and web lead forms).
- **Exact Live Play Store Product & Tier Names:**
  - `Travel Safe AI` / `Travel Safe AI Pro`
  - `RoomClear` / `RoomClear Pro` (`£1.99` 7-day travel pass and yearly Pro unlock)

### B. Zero Outbound Telemetry Enforcement
"Zero outbound third-party telemetry" is a flagship IT procurement guarantee on `/security`. The marketing site itself must pass a browser DevTools Network audit cleanly:
- **BANNED:** Google Analytics, GTM, Meta/LinkedIn pixels, Hotjar, FullStory, Intercom, Cookiebot, external ad/reCAPTCHA scripts, or unpinned third-party JS CDNs.
- **FONTS:** Use the clean system UI font stack OR self-host WOFF2 font files locally under `/assets/fonts/`. Do NOT call `fonts.googleapis.com` or `fonts.gstatic.com`.
- **FORMS:** Route all intake forms strictly to ScutariLabs' own Cloudflare Worker / email endpoint with a hidden honeypot field—no third-party form SaaS embeds.

### C. Regulatory Honesty & Legal Disclaimers
- Never claim official endorsement, accreditation, or approval from the **Home Office**, **SIA**, **Building Safety Regulator (BSR)**, **Regulator of Social Housing (RSH)**, **CQC**, **HSE**, or **Gas Safe Register**.
- Always state clearly that workflows are structured around published UK statutory guidance and that legal statutory responsibility remains with the client organisation.
- Never fabricate ISO 27001, SOC 2, or Cyber Essentials badges. Publish real architectural controls candidly.
- Include the mandatory VAT note wherever prices appear: *"All fees are stated in GBP. ScutariLabs Ltd is currently below the £90,000 HMRC VAT registration threshold, so no VAT is currently added to invoices."*

### D. Banned Legacy Strings (Automated QA Must Fail If Found)
Zero occurrences of the following may appear in generated production HTML (excluding archived historical `/blog` posts if explicitly dated and exempt):
- **Deprecated Pricing:** `£1,750`, `£3,750`, `£350/mo`, `£4,295`, `£4,500`, `£149`, `£179`, `£199`, `£249`, `£269`, `£285`, `£289`, `£319`, `£339`, `£439`, `£469`, `£6,500`, `£695`, or any `$` USD SDK commercial prices.
- **Retired/Renamed Apps & Tiers:** `Stillnet`, `Offline Auto Invoice`, `ReceiptLocal`, `SafeDrive`, `DashVault`, `Clean Room`, `Netscanner`, `Scutari Pro`, `14-day pass`, `lifetime pro unlock`.
- **Retired Competitor Anchor:** `Gas Engineer Software` (do NOT benchmark against £30/u budget cert apps; benchmark strictly against commercial peers below).

---

## 3. Single Source of Truth: Locked Option 1 Pricing (GBP)

All pricing cards, comparison tables, FAQs, form dropdowns, and JSON-LD `Offer` schemas MUST match these exact verified figures.

### Path 1 — Banded Compliance SaaS (`£0` Setup · 12-Month Term, 30-Day Rolling After)
- **Standard Inclusions:** `£0` upfront setup, white-label domain (`portal.yourorganisation.co.uk`), isolated single-tenant database, bundled hosting & daily backups, CSV asset import, live team onboarding, offline field capture, Ed25519 cryptographic signing, **5 free internal office seats** (`£25/mo` per extra internal seat), **unlimited free read-only landlord/freeholder/auditor portals**.

| Tier | Field Staff | Monthly Fee | Year 1 Total | 3-Year Total | Core Scope |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Core Team** | Up to 10 | **£399/mo** | £4,788 | **£14,364** | 1 statutory workflow (Gas CP12/GIUSP/Plant, FRA, or L8 Water) |
| **Growth Team** *(Most Popular)* | 11–15 | **£499/mo** | £5,988 | **£17,964** | Core + AM/PM Dispatch Board & automated renewal alerts |
| **Scale Operations** | 16–20 | **£649/mo** | £7,788 | **£23,364** | Growth + Xero/Sage & webhook sync + Priority UK SLA + quarterly tuning |

### Verified Commercial Competitor Table (Ex. VAT, Late 2026 UK)
Benchmark **exclusively** against **Tradify Plus (`£44/u/mo`)**, **Joblogic Standard (`£49/u/mo`, billed annually)**, and **Commusoft Entry (`£59/u/mo`, 12-mo binding)**:
- **Value of 5 Free Office Seats:** `£220–£295/mo` (`£7,920–£10,620` over 3 years). Extra office seats at `£25/mo` save `43.2%–57.6%`.
- **10 Eng + 2 Office (12 seats · Core `£399/mo` · `£14,364` 3-yr):**
  - Tradify Plus: `£528/mo` (`£19,008` 3-yr · Save `£129/mo` / `£4,644` / `24.4%`)
  - Joblogic Std: `£588/mo` (`£21,168` 3-yr · Save `£189/mo` / `£6,804` / `32.1%`)
  - Commusoft: `£708/mo` (`£25,488` 3-yr · Save `£309/mo` / `£11,124` / `43.6%`)
- **10 Eng + 5 Office (15 seats · Core `£399/mo` · `£14,364` 3-yr):**
  - Tradify Plus: `£660/mo` (`£23,760` 3-yr · Save `£261/mo` / `£9,396` / `39.5%`)
  - Joblogic Std: `£735/mo` (`£26,460` 3-yr · Save `£336/mo` / `£12,096` / `45.7%`)
  - Commusoft: `£885/mo` (`£31,860` 3-yr · Save `£486/mo` / `£17,496` / `54.9%`)
- **15 Eng + 3 Office (18 seats · Growth `£499/mo` · `£17,964` 3-yr):**
  - Tradify Plus: `£792/mo` (`£28,512` 3-yr · Save `£293/mo` / `£10,548` / `37.0%`)
  - Joblogic Std: `£882/mo` (`£31,752` 3-yr · Save `£383/mo` / `£13,788` / `43.4%`)
  - Commusoft: `£1,062/mo` (`£38,232` 3-yr · Save `£563/mo` / `£20,268` / `53.0%`)
- **16 Eng + 4 Office (20 seats · Scale `£649/mo` · `£23,364` 3-yr):**
  - Tradify Plus: `£880/mo` (`£31,680` 3-yr · Save `£231/mo` / `£8,316` / `26.2%`)
  - Joblogic Std: `£980/mo` (`£35,280` 3-yr · Save `£331/mo` / `£11,916` / `33.8%`)
  - Commusoft: `£1,180/mo` (`£42,480` 3-yr · Save `£531/mo` / `£19,116` / `45.0%`)
- **20 Eng + 5 Office (25 seats · Scale `£649/mo` · `£23,364` 3-yr):**
  - Tradify Plus: `£1,100/mo` (`£39,600` 3-yr · Save `£451/mo` / `£16,236` / `41.0%`)
  - Joblogic Std: `£1,225/mo` (`£44,100` 3-yr · Save `£576/mo` / `£20,736` / `47.0%`)
  - Commusoft: `£1,475/mo` (`£53,100` 3-yr · Save `£826/mo` / `£29,736` / `56.0%`)

### Path 2 — Multi-Module Estate Suites (Track B Duty-Holders)
- **Billing & Terms:** Setup billed `40%` kickoff / `40%` build / `20%` handover; 12-month operating term, 30-day rolling after. Includes isolated DB, portfolio RAG dashboards, **unlimited free subcontractor certificate uploads**, unlimited free read-only stakeholder portals, and UK GDPR DPA + DPIA procurement pack.

| Estate Tier | Portfolio Scale | Implementation Fee | Monthly Fee | Year 1 | Year 2+ | 3-Year Total |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Estate Standard** | Up to 1,000 units or 10 sites/blocks/venues/homes | **£9,500** (`£3,800`/`£3,800`/`£1,900`) | **£1,195/mo** | £23,840 | £14,340/yr | **£52,520** |
| **Estate Portfolio** *(Recommended)* | 1,001–5,000 units or 11–25 sites | **£14,500** (`£5,800`/`£5,800`/`£2,900`) | **£1,895/mo** | £37,240 | £22,740/yr | **£82,720** |
| **Enterprise Custom** | 5,000+ units or 25+ sites | Scoped | Custom SLA | Scoped | Scoped | Scoped |

- **Track B Market Benchmarks:** True Compliance (`£33,285–£35,000/yr` = `£99,855–£105,000` over 3 yrs -> Estate Portfolio saves `17%–21%`); RiskBase360 (`~£1/flat/mo` fire-only = `£90,000` over 3 yrs for 2,500 flats); Radar Healthcare (`~£4,500/mo` = `£162,000` over 3 yrs -> saves `48.9%–67.6%`).

---

## 4. Information Architecture & Redirect Map

### Active Core Routes (All Return `200 OK`, Clean Directory `index.html`)
1. `/` — Flagship Homepage (Gas Portal anchor + Track B blueprints + Option 1 preview)
2. `/engine` — Compliance Engine Architecture (4 layers, offline capture, dispatch, Ed25519, 5 statutory modules)
3. `/industries` — Industries Hub (Gas Reference Build + 4 Track B estate blueprints + FRA/Water consultancy callout)
4. `/industries/gas-heating` — Flagship Live Reference Build + Option 1 Banded SaaS
5. `/industries/housing-associations` — Awaab's Law Phase 2, Big Six & Building Safety Act s.88 Golden Thread
6. `/industries/martyns-law` — Multi-Site Enhanced (800+) & Standard (200–799) Estates (incl. candid single-venue disclaimer)
7. `/industries/block-management` — BTR, PBSA & Block Managing Agents (28-day BAC, Residential PEEPs, s.156 FRAs)
8. `/industries/care-healthcare` — Care Home Groups & Private Healthcare (CQC Safe Environments, HTM 04-01, sleeping-risk FRAs)
9. `/pricing` — Full Option 1 Commercial Pricing, Competitor Tables, Interactive Vanilla-JS Calculator & FAQs
10. `/demo` — 60-Second Guided Live Demo Wrapper linking to `https://demo-gas.scutarilabs.workers.dev`
11. `/security` — Enterprise Security & Trust Center (Ed25519 manifest sample, UK GDPR sub-processors, `#procurement-pack` form)
12. `/labs` — R&D Proof (`ScutariCore`, `Scutari Audio Core`, `Travel Safe AI`, `RoomClear`, `#sdk-inquiry` form)
13. `/blog` & `/blog/*` — Preserved Engineering Blog (inherit new shared header/footer)
14. `/privacy`, `/terms`, `/support`, `/travel-safe-ai/privacy`, `/roomclear/privacy` — Legal & Google Play Policy Pages

### Mandatory Permanent Redirects (`_redirects` in Build Root)
```text
/studio                 /                   301
/studio/                /                   301
/studio/*               /engine             301
/travel-safe-ai         /labs#apps          301
/travel-safe-ai/        /labs#apps          301
/roomclear              /labs#apps          301
/roomclear/             /labs#apps          301
/scutaricore            /labs#sdks          301
/scutaricore/           /labs#sdks          301
/scutari-audio-core     /labs#sdks          301
/sdk                    /labs#sdks          301
/sdks                   /labs#sdks          301
/apps                   /labs#apps          301
/products               /labs               301
/commercial-license     /labs#sdk-inquiry   301
/licensing              /labs#sdk-inquiry   301
/stillnet               /labs               301
/offline-auto-invoice   /labs               301
/safedrive              /labs               301
/dashvault              /labs               301
```
*(CRITICAL: Ensure `/travel-safe-ai/privacy` and `/roomclear/privacy` are real static HTML files and are NEVER intercepted by `/travel-safe-ai` or `/roomclear` redirect rules.)*

---

## 5. Design System & Component Standards

### Aesthetic Direction
Bright, clean, Apple-inspired minimalist B2B engineering aesthetic. No dark cyber backgrounds, no neon gradients, no generic stock photos.

### CSS Design Tokens (`tokens.css` or root variables)
- `--bg-primary: #FFFFFF`
- `--bg-subtle: #F8FAFC`
- `--text-primary: #0F172A`
- `--text-secondary: #334155`
- `--text-muted: #64748B`
- `--border-hairline: #E2E8F0`
- `--accent-primary: #1D4ED8` (`--accent-hover: #1E40AF`)
- `--status-verified: #059669` (Ed25519 seals & compliant RAG indicators only)
- `--status-alert: #D97706` (Awaab's Law SLA countdown mockups only)
- `--font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif` (or self-hosted `Inter` WOFF2)
- `--font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace`

### Layout & Responsive Rules
- **Max Content Width:** `1200px` centred container with generous vertical section rhythm (`64px–96px` desktop padding, `48px` mobile).
- **Sticky Header (72px):** Left = `ScutariLabs` wordmark + `STUDIO` pill; Centre = strictly **5 links** (`Compliance Engine`, `Industries`, `Live Demo`, `Security`, `Pricing`); Right = 1 solid CTA (`Book Scoping Call`) + accessible mobile drawer toggle.
- **UI Mockups:** Render all portal previews (Gas CP12/GIUSP cards, AM/PM dispatch board, Awaab's Law 24-hour case card, Multi-Site Martyn's Law dashboard, Ed25519 JSON manifest, ZIP audit tree) as crisp, semantic HTML/CSS components—lightweight, responsive, and sharp on retina displays.
- **Tables on Mobile:** Wrap EVERY `<table>` inside `<div class="table-wrap" style="overflow-x: auto;">` so 375px–412px mobile screens never suffer horizontal page overflow.
- **Vanilla JS Only:** Any interactivity (mobile menu drawer, `/engine` 5-tab module switcher, `/pricing` Option 1 calculator, form submission) MUST be written in clean, zero-dependency vanilla ES6 JS—no React/Next/bundler bloat unless already present in the repo.

---

## 6. Build Pipeline (`build.py`), SEO & Form Architecture

### Static-Site Generator (`build.py`) Requirements
- **Idempotent Clean Builds with Preservation:** When rebuilding output (`dist/` or site root), preserve `/.well-known/*`, Play Store policy HTML files, and `/blog` posts cleanly.
- **Single Shared Layout Template:** Inject header, footer, canonical link, `en_GB` OpenGraph/Twitter tags (`/assets/og-compliance-engine-v2.png` at `1200×630`), and JSON-LD blocks from one centralised template/metadata registry so nav or pricing updates propagate automatically.
- **Structured Data (JSON-LD):**
  - Every page includes the `Organization` schema (`ScutariLabs Ltd`, No. `17615840`, London EC1V 2NX, `security@scutarilabs.com`).
  - `/` and `/pricing` include the full `SoftwareApplication` schema listing all 5 Option 1 GBP `Offer` objects (`399`, `499`, `649`, `9500`, `14500`, `priceCurrency: "GBP"`).
- **Auto-Generated Artifacts:** Output fresh `sitemap.xml` (all 12 core routes + `/blog/*` + legal pages) and `robots.txt` on every build.

### Lead & Procurement Form Standards
- Reuse the repository's existing Cloudflare Worker / email submission handler (discover it in Phase 0; do NOT hardcode credentials or invent dead endpoints).
- Every form MUST include:
  - Hidden `source_page` field tagging the exact route (e.g., `[Lead: /industries/housing-associations]`, `[Procurement Pack: /security]`, `[SDK Inquiry: /labs]`).
  - Hidden honeypot input (`aria-hidden="true"`, `tabindex="-1"`) for spam filtering.
  - Inline accessible validation, loading state, and clear confirmation message (plus fallback `mailto:` guidance if network submission fails).

---

## 7. Editorial & UK Statutory Copywriting Rules

- **Locale:** Strict **UK English (`en-GB`)** across all copy, headings, labels, and metadata (`organisation`, `customise`, `colour`, `programme`, `licence` noun / `license` verb, `£` GBP, UK dates `30 November 2026`).
- **Tone:** Direct, grounded, executive B2B engineering—concrete operational specifics over marketing fluff. Write for Operations Directors, Heads of Compliance, DPOs, and IT Procurement Leads.
- **Statutory Precision (Late 2026 Accuracy):**
  - **Awaab's Law Phase 2:** In force across England since **30 November 2026** (24-hour emergency calendar clock, 10-working-day investigation, 3-working-day written tenant summary, 5-working-day safety works, 12-week preventative/decant). Phase 3 expected 2027.
  - **Building Safety Act 2022:** Section 88 Golden Thread, Section 156 full written Fire Risk Assessments (Fire Safety Order 2005), 28-calendar-day **Building Assessment Certificate (BAC)** direction clock (updated BSR criteria published December 2026).
  - **Residential PEEPs Regulations 2025:** In force since **6 April 2026** (PCFRAs, explicit resident consent, annual BEEPs, Fire & Rescue Authority sharing).
  - **Martyn's Law (Terrorism (Protection of Premises) Act 2025):** Home Office Section 27 statutory guidance live; **SIA Section 12 regulatory guidance published 15 December 2026** ahead of expected **Spring 2027 commencement** (Standard Tier 200–799, Enhanced Tier 800+, named Senior Individual, 72-hour typical SIA inspection notice, Security of Information).
  - **Gas & Water Safety:** Gas Safety (Installation & Use) Regulations 1998 (CP12), IGEM/G/11 (GIUSP ID/AR notices), 8-week non-domestic plant room audits, CP17/CP42 commercial heating/catering, HSE ACOP L8 / HSG274, and **HTM 04-01** / emerging UK-wide **SHTM 04-01** healthcare water safety & TMV D08 scald checks.

---

## 8. Agent Operating Protocol

1. **Git Safety First:** Always verify `git status`, create a backup tag (`pre-compliance-pivot-2026-12`) if one does not exist, and perform all rework on a feature branch (`rework-compliance-engine`). Never force-push or rewrite `main` history.
2. **Audit Before Editing:** Inspect existing files (`build.py`, CSS, templates, form handlers, Play Store privacy pages) and output a brief implementation plan before modifying code.
3. **Phased, Atomic Commits:** Commit cleanly per phase:
   - `chore: design tokens, shared layout, and build.py pipeline`
   - `feat: rebuild homepage, engine, pricing, demo, security, and labs`
   - `feat: add industries hub and 5 UK statutory vertical pages`
   - `chore: add _redirects, sitemap.xml, JSON-LD, and QA verification`
4. **Never Silently Swallow Failures:** If an existing form endpoint, image asset, or Play Store policy path is missing or ambiguous, flag it explicitly in the final report rather than faking a working state.
5. **Keep Context Synced:** Update `CONTEXT.md` / `SPEC.md` (if present) at the end of the build so future sessions reflect Option 1 pricing and the new sitemap.

---

## 9. Automated Verification & Definition of Done

A build is **NOT complete** until every check below executes locally and passes with zero errors:

1. **Clean Build Execution:**
   ```bash
   python build.py
   ```
   Must exit `0` with zero missing-template warnings.

2. **Route & Google Play Preservation Audit:**
   Verify every required output `index.html` exists in the build directory:
   - Core 12 routes (`/`, `/engine`, `/industries`, `/industries/gas-heating`, `/industries/housing-associations`, `/industries/martyns-law`, `/industries/block-management`, `/industries/care-healthcare`, `/pricing`, `/demo`, `/security`, `/labs`)
   - Locked legal & Play Store routes (`/privacy`, `/terms`, `/support`, `/travel-safe-ai/privacy`, `/roomclear/privacy`)
   - Root files (`_redirects`, `sitemap.xml`, `robots.txt`)

3. **Banned Legacy String & Telemetry Grep:**
   Run a Python/grep scan over all generated non-blog HTML files verifying **0 hits** for:
   - Banned pricing/apps: `£1,750`, `£3,750`, `£4,295`, `£4,500`, `£6,500`, `Stillnet`, `SafeDrive`, `DashVault`, `Scutari Pro`, `14-day pass`, `lifetime pro unlock`, `Gas Engineer Software`
   - External trackers/CDNs: `googletagmanager`, `google-analytics`, `doubleclick`, `hotjar`, `facebook.net`, `fonts.googleapis.com`

4. **JSON-LD & Internal Link Integrity Check:**
   - Parse every `<script type="application/ld+json">` block across all generated HTML with `json.loads()` -> must return 0 syntax errors.
   - Verify every internal `href="/..."` resolves to an existing built file, anchor, or valid `_redirects` rule -> 0 broken internal links.

5. **Visual & Responsive Spot-Check:**
   - Serve the built folder locally (`python -m http.server`) and inspect `/`, `/pricing`, `/industries`, `/industries/housing-associations`, `/security`, and `/labs` at both desktop (`1440px`) and mobile (`390px`) widths.
   - Confirm zero horizontal body overflow on mobile, clean table horizontal scrolling, working mobile navigation drawer, working `/engine` tabs, and working `/pricing` calculator.

6. **Final Handoff Summary:**
   Report exact files created/modified, full verification pass/fail output, and manual post-deploy actions remaining for the founder (Cloudflare Dashboard bulk redirects for `www` & `getscutari.com`, Cloudflare cache purge, live mobile form test, and Google Search Console sitemap submission).