# AGENTS.md — `scutarilabs.com` Engineering & Product Directives (Phase 2)

> **Scope:** Authoritative operating manual for all autonomous coding agents working inside the `scutarilabs.com` repository.  
> **Rule of Precedence:** If legacy files, old comments, or prior blog posts conflict with this file, **`AGENTS.md` wins**. Never reintroduce deprecated pricing, removed verticals, competitor comparison tables, or external trackers.

---

## 1. Company Identity & Strategic Focus

- **Legal Entity:** ScutariLabs Ltd (Registered in England & Wales, Company No. `17615840`)
- **Founder & Director:** Stefan Carrington (`stefan@scutarilabs.com`)
- **Registered Office:** 128 City Road, London, EC1V 2NX
- **Primary Domain:** `https://scutarilabs.com` (apex canonical; `www.scutarilabs.com` and `getscutari.com` redirect 301 to apex)
- **Live Reference Demos:**
  - Gas Safety (primary): `https://demo-gas.scutarilabs.workers.dev` (*Interactive sandbox — sample data only.*)
  - Fire Risk Assessments (secondary): `https://demo-fra.scutarilabs.workers.dev/` (*Interactive sandbox — sample data only.*)
- **Security Contact:** `security@scutarilabs.com`
- **Brand Tagline:** **`Compliance. Verified.`** — *Offline field capture and cryptographically signed, tamper-evident records for UK Gas Safety (primary), Fire Risk Assessments (secondary), and statutory estate compliance.*

### Focused Product Hierarchy
1. **Flagship Product:** **ScutariLabs Studio Compliance Engine** — offline field capture, AM/PM dispatch, Ed25519 cryptographic signing, and UK-hosted isolated tenancy (with optional dedicated single-tenant hosting on Enterprise Fleet).
2. **Two Flagship Workstreams + Two Core Estate Verticals:**
   - **Gas Safety & Non-Domestic Plant Rooms** (`/industries/gas-heating`) — Primary workstream & live reference build (CP12, IGEM/G/11 GIUSP, 8-week plant room audits, CP17/CP42, AM/PM dispatch). Framed as built for Gas Safe registered contractors (never implying Gas Safe Register endorsement).
   - **Fire Risk Assessments (FRA) & Fire Safety** (`/industries/fire-risk-assessments`) — Secondary workstream & live reference build. Building Safety Act s.156 full written Type 1–4 FRAs aligned to **BS 9792:2025** for housing premises (which superseded PAS 79-2:2020) and **PAS 79-1:2020** for non-housing premises (never claim formal BSI compliance or accreditation), fire doors, compartmentation, remedial close-out, Residential PEEPs/BEEPs.
   - **Housing Associations & Social Landlords** (`/industries/housing-associations`) — Gas Safety, full written FRAs, Awaab's Law Phase 2 SLA clocks, BSA s.88 Golden Thread, optional ACOP L8 Water / EICR / Asbestos registers.
   - **BTR, PBSA & Block Managing Agents** (`/industries/block-management`) — s.156 written FRAs, 28-day BSR BAC packs, Residential PEEPs, communal gas & plant rooms, ACOP L8 Water, unlimited freeholder/RMC portals.
3. **Secondary R&D Proof (`/labs` ONLY, footer label `Labs`):** `Travel Safe AI`, `RoomClear`, `ScutariCore`, and `Scutari Audio Core`. Never place consumer apps or SDKs in the primary top navigation bar or in the global B2B page footer (link to `/labs` only).

---

## 2. Non-Negotiable Safety & Compliance Guardrails

### A. Google Play Organization Policy Preservation (ZERO TOLERANCE)
- **LOCKED `200 OK` PATHS (Never delete, rename, or 301-redirect):**
  - `/travel-safe-ai/privacy` (and legacy `/travelsafe-privacy.html`)
  - `/roomclear/privacy` (and legacy `/roomclear-privacy.html`)
  - `/privacy`, `/terms`, `/support`, `/.well-known/*`, `robots.txt`
- **Strict Policy Isolation:** `/travel-safe-ai/privacy` and `/roomclear/privacy` MUST remain standalone HTML pages explicitly stating **100% on-device processing, zero cloud servers, and zero personal data collected by ScutariLabs Ltd**. Never mention Cloudflare, Supabase, Stripe, or B2B portals inside mobile app privacy pages.
- **Consumer Carve-Out in `/terms`:** Preserve statutory consumer rights under the *Consumer Rights Act 2015* for `Travel Safe AI` and `RoomClear` (`RoomClear Pro` £1.99 7-day travel pass and yearly Pro unlock).

### B. Zero Outbound Telemetry Enforcement
- **BANNED:** Google Analytics, GTM, Meta/LinkedIn pixels, Hotjar, FullStory, Intercom, Cookiebot, external ad/reCAPTCHA scripts, or Google Fonts CDNs.
- **FONTS:** Clean system UI font stack + monospace stack.
- **FORMS:** Shorten all website enquiry forms to **Name, Company, Work Email, Phone (optional)** (plus hidden page/tier context and honeypot). Honest delivery verification — confirm `res.ok` AND explicit JSON confirmation (`data.ok === true || data.success === true || data.success === "true"`) before showing success; otherwise display an honest error with a pre-filled `mailto:admin@scutarilabs.com` fallback. Disclose `FormSubmit` in `/privacy` and `/security` while it handles web form delivery.
- **CTA HIERARCHY:** Primary CTA across pages is **`Try the demo`**; secondary CTA is **`Book a 20-minute call`** (scrolls to `#scope`).

### C. Regulatory Honesty & Positioning
- Never claim official endorsement or accreditation from BSR, RSH, HSE, BSI, or Gas Safe Register.
- Never fabricate ISO 27001, SOC 2, or Cyber Essentials badges.
- Always use **`tamper-evident`** (never `"tamper-proof"`). Label all dashboard mockups and JSON previews clearly as **`Sample data`**.
- **Compete on features, simplicity, and ownership — NOT price comparisons:** Zero competitor comparison tables, zero interactive savings calculators, zero competitor brand names in public HTML.
- Standard rollout promise everywhere: **`4 weeks (up to 28 working days)`** (Week 1 scope/CSV/domain; Weeks 2–3 config/templates/offline QA; Week 4 to Working Day 28 onboarding/sign-off/go-live). Never promise `"inside 7 days"` or `"2 weeks"`.
- VAT note wherever prices appear: *"All prices exclude UK VAT (20%). Add extra seats anytime with zero forced tier jumps."*

---

## 3. Single Source of Truth: Current GBP Pricing (`site_src/plans.json`)

All currencies are **GBP (£), ex-VAT (20% UK VAT)**.

### Path 1 — Commercial Compliance Tiers (Monthly Rolling 90-Day Pilot or Annual Prepay)
Two billing options:
- **Monthly Rolling:** 90-day initial pilot period, then 30-day rolling contract (no annual lock-in), plus a one-off White-Glove Onboarding & Data Migration Fee (£500 / £1,000 / £2,000).
- **Annual Prepay (Best Value — 2 Months Free + £0 Setup):** Pay 12 months upfront for the price of 10 AND 100% setup fee waived.

| Tier | Included Seats | Extra Seats (Flat Overage) | Monthly (Rolling) | One-Off Setup | Annual Prepay (2 Mo Free + £0 Setup) | Year-1 Savings | Portal & Tenancy |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Field Core** | 6 engineers + 2 office | +£35/eng · +£25/office | **£299/mo** | £500 | **£2,990/yr** (£249/mo equiv.) | **Save £1,098** | Per-job signed links · Isolated UK Tenancy |
| **Commercial Ops** *(Most Popular)* | 15 engineers + 4 office | +£29/eng · +£25/office | **£549/mo** | £1,000 | **£5,490/yr** (£458/mo equiv.) | **Save £2,098** | White-label landlord portal · Isolated UK Tenancy |
| **Enterprise Fleet** | 35 engineers + 8 office | +£25/eng · +£20/office | **£1,199/mo** | £2,000 | **£11,990/yr** (£999/mo equiv.) | **Save £4,398** | White-label portal · Optional Dedicated Single-Tenant UK Hosting |

### Path 2 — Multi-Module Estate Suites (Duty-Holders)
For Housing Associations, BTR/PBSA Operators & Block Managing Agents unifying Gas Safety, s.156 FRAs, Awaab's Law Phase 2, and ACOP L8 Water Hygiene. Setup billed `40% / 40% / 20%` on delivery milestones, followed by ongoing monthly operations on 30-day rolling notice. Includes isolated UK DB, portfolio RAG dashboards, unlimited free subcontractor certificate uploads, unlimited free stakeholder portals, and UK GDPR DPA + DPIA pack.

| Estate Tier | Portfolio Scale | Implementation Fee (40/40/20) | Monthly Fee | Year 1 | Year 2+ | 3-Year Total |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Estate Standard** | Up to 1,000 units or 10 blocks/sites | **£10,950** (`£4,380` / `£4,380` / `£2,190`) | **£1,450/month** | £28,350 | £17,400/yr | **£63,150** |
| **Estate Portfolio** | 1,001–5,000 units or 11–25 blocks/sites | **£14,500** (`£5,800` / `£5,800` / `£2,900`) | **£1,895/month** | £37,240 | £22,740/yr | **£82,720** |
| **Enterprise Custom** | 5,000+ units or 25+ sites | Scoped | Scoped | Scoped | Scoped | Scoped |

---

## 4. Active Sitemap & Redirects

### Active Routes (`200 OK`)
1. `/` — Flagship Homepage (`ScutariLabs Studio | Compliance. Verified.`)
2. `/engine` — Compliance Engine Architecture
3. `/industries` — Focused Industries Hub
4. `/industries/gas-heating` — Gas Safety & Non-Domestic Plant Rooms
5. `/industries/fire-risk-assessments` — Fire Risk Assessments (FRA) & Fire Safety
6. `/industries/housing-associations` — Housing Associations & Awaab's Law Phase 2
7. `/industries/block-management` — BTR, PBSA & Block Management
8. `/pricing` — Commercial Compliance Tiers (£299 / £549 / £1,199) & Multi-Module Estate Suite Pricing (GBP ex-VAT)
9. `/demo` — Live Gas & Plant Room Sandbox Guide
10. `/security` — Enterprise Security & Trust Center (sole authoritative `security/index.html`; never create root `security.html`)
11. `/labs` — R&D Proof (`Labs` in footer)
12. `/blog` & `/blog/*` — Engineering Blog
13. `/privacy`, `/terms`, `/support`, `/travel-safe-ai/privacy`, `/roomclear/privacy`, `404.html`

### Removed Verticals (`301` in `_redirects`, deleted from output)
- `/industries/martyns-law` & `/industries/martyns-law/` → `/industries`
- `/industries/care-healthcare` & `/industries/care-healthcare/` → `/industries`

---

## 5. Build, Hygiene & Verification Rules

- Run `python build.py` (or `python build_all.py`) with cache-busting `?v=<sha8>` on CSS/JS and root-relative `/assets/...` paths.
- Deployment via `.github/workflows/pages.yml` builds a clean `_site/` artifact and strictly excludes `/sales`, `site_src/`, `blog_content/`, `build*.py`, and `AGENTS.md` from the published website and `sitemap.xml`.
- Verify **0 hits** across generated non-blog HTML for removed verticals, old pricing, competitor names, `"tamper-proof"`, `"PAS 79-2"`, `"inside 7 days"`, `"2 weeks"` rollout promises, `"ScutariLabs Labs"`, and external trackers.
- Parse every `<script type="application/ld+json">` block with `json.loads()` → 0 errors.
- Commit cleanly on feature branches; never force-push or rewrite `main`.
