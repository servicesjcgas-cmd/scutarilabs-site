"""Single source of truth loader and UI renderers for commercial pricing tiers."""

import html
import json
import os

_PLANS_PATH = os.path.join(os.path.dirname(__file__), "plans.json")

with open(_PLANS_PATH, "r", encoding="utf-8") as _f:
    PRICING_CONFIG = json.load(_f)

TIERS = PRICING_CONFIG["tiers"]
TIERS_BY_ID = {t["id"]: t for t in TIERS}
COMPARISON_MATRIX = PRICING_CONFIG["comparison_matrix"]
PRICING_FAQS = PRICING_CONFIG["faqs"]
VAT_FOOTNOTE = PRICING_CONFIG["vat_footnote"]
VAT_SHORT_NOTE = PRICING_CONFIG["vat_short_note"]

# Plan Seat & Feature Flag Constants (mirrored directly from plans.json)
PLAN_SEAT_LIMITS = {
    t["id"]: {
        "max_engineers": t["limits"]["max_engineers"],
        "max_office": t["limits"]["max_office"],
        "max_active_partners": t["limits"]["max_active_partners"],
        "overage_engineer_monthly": t["limits"]["overage_engineer_monthly"],
        "overage_office_monthly": t["limits"]["overage_office_monthly"],
        "white_label_portal": t["flags"]["white_label_portal"],
        "subcontractor_compliance_wallet": t["flags"]["subcontractor_compliance_wallet"],
        "custom_partner_approval_rules": t["flags"]["custom_partner_approval_rules"],
        "accounting_sync": t["flags"]["accounting_sync"],
        "api_webhooks": t["flags"]["api_webhooks"],
        "dedicated_single_tenant_option": t["flags"]["dedicated_single_tenant_option"],
    }
    for t in TIERS
}

# Build-time arithmetic invariants (fail fast if config ever drifts)
for _tier in TIERS:
    _expected_annual = _tier["monthly_price"] * 10
    _expected_savings = (_tier["monthly_price"] * 2) + _tier["setup_fee"]
    _expected_equiv = round(_expected_annual / 12)
    assert _tier["annual_total"] == _expected_annual, (
        f"Annual total mismatch for {_tier['id']}: {_tier['annual_total']} != {_expected_annual}"
    )
    assert _tier["year1_savings"] == _expected_savings, (
        f"Year-1 savings mismatch for {_tier['id']}: {_tier['year1_savings']} != {_expected_savings}"
    )
    assert _tier["annual_monthly_equiv"] == _expected_equiv, (
        f"Annual monthly equiv mismatch for {_tier['id']}: {_tier['annual_monthly_equiv']} != {_expected_equiv}"
    )


def fmt_gbp(amount):
    return f"£{amount:,}"


def build_tier_offers_schema(site_url):
    offers = []
    for t in TIERS:
        lim = t["limits"]
        offers.append(
            {
                "@type": "Offer",
                "name": (
                    f"{t['name']} (Up to {lim['max_engineers']} field engineers "
                    f"+ {lim['max_office']} office seats)"
                ),
                "price": str(t["monthly_price"]),
                "priceCurrency": "GBP",
                "description": (
                    f"{fmt_gbp(t['monthly_price'])}/month ex-VAT (+ {fmt_gbp(t['setup_fee'])} one-off setup, "
                    f"90-day pilot then 30-day rolling) or {fmt_gbp(t['annual_total'])}/year Annual Prepay "
                    f"(2 months free + £0 setup, save {fmt_gbp(t['year1_savings'])} in Year 1). {t['subtitle']}."
                ),
                "url": f"{site_url}/pricing",
            }
        )
    return offers


def build_scoping_tier_options_html():
    options = []
    for t in TIERS:
        lim = t["limits"]
        label = (
            f"{t['name']} — Up to {lim['max_engineers']} engineers + {lim['max_office']} office "
            f"({fmt_gbp(t['monthly_price'])}/mo or {fmt_gbp(t['annual_total'])}/yr Annual · ex-VAT)"
        )
        val = html.escape(
            f"{t['name']} ({fmt_gbp(t['monthly_price'])}/mo or {fmt_gbp(t['annual_total'])}/yr Annual, ex-VAT)"
        )
        options.append(f'<option value="{val}" data-tier-option="{t["id"]}">{html.escape(label)}</option>')
    options.extend(
        [
            '<option value="Estate Standard (Up to 1,000 units or 10 blocks — £10,950 + £1,450/mo ex-VAT)">'
            "Estate Standard — Up to 1,000 units / 10 blocks (£10,950 + £1,450/mo ex-VAT)</option>",
            '<option value="Estate Portfolio (1,001–5,000 units or 11–25 blocks — £14,500 + £1,895/mo ex-VAT)">'
            "Estate Portfolio — 1,001–5,000 units / 11–25 blocks (£14,500 + £1,895/mo ex-VAT)</option>",
            '<option value="Enterprise Custom (5,000+ units or 25+ sites — Scoped)">'
            "Enterprise Custom — 5,000+ units or 25+ sites (Scoped)</option>",
        ]
    )
    return "\n                ".join(options)


def render_pricing_section_body(
    *,
    show_full_features=True,
    cta_href="#scope",
    section_instance_id="commercial-pricing",
):
    """Render the interactive Annual/Monthly billing toggle + 3-column commercial pricing grid."""
    cards_html = []
    for t in TIERS:
        lim = t["limits"]
        is_featured = t["highlighted"]
        card_cls = "card pricing-card card-featured" if is_featured else "card pricing-card"
        badge_cls = "badge badge-blue" if is_featured else "badge"
        btn_cls = "btn btn-primary btn-block" if is_featured else "btn btn-secondary btn-block"

        if show_full_features:
            feature_items = []
            for idx, feat in enumerate(t["features"]):
                if idx == 0 and feat.startswith("Everything in "):
                    feature_items.append(f'<li class="check-list-lead">{html.escape(feat)}</li>')
                else:
                    feature_items.append(f"<li>{html.escape(feat)}</li>")
            features_block = f'<ul class="check-list">{"".join(feature_items)}</ul>'
        else:
            # Compact highlight list for industry pages
            compact_items = [
                f"<li>{html.escape(f)}</li>" for f in t["features"][:4]
            ]
            features_block = f'<ul class="check-list">{"".join(compact_items)}</ul>'

        cards_html.append(
            f"""        <article class="{card_cls}" data-tier-card="{t['id']}">
          <div class="pricing-card-head">
            <span class="{badge_cls}">{html.escape(t['badge'])}</span>
            <span class="badge badge-green pricing-savings-pill" data-billing-view="annual">Save {fmt_gbp(t['year1_savings'])} in Yr 1</span>
          </div>
          <h3 class="mt-12">{html.escape(t['name'])}</h3>
          <p class="pricing-subtitle">{html.escape(t['subtitle'])}</p>

          <div class="pricing-figure" data-billing-view="annual">
            <div class="price-row">
              <span class="price-amount">{fmt_gbp(t['annual_monthly_equiv'])}</span><span class="price-unit">/mo equiv.</span>
            </div>
            <div class="price-meta">
              <strong>{fmt_gbp(t['annual_total'])} / year</strong> billed annually ·
              <span class="setup-waived"><s>{fmt_gbp(t['setup_fee'])}</s> <strong>£0 Setup</strong></span>
            </div>
          </div>

          <div class="pricing-figure" data-billing-view="monthly" hidden>
            <div class="price-row">
              <span class="price-amount">{fmt_gbp(t['monthly_price'])}</span><span class="price-unit">/mo</span>
            </div>
            <div class="price-meta">
              + <strong>{fmt_gbp(t['setup_fee'])}</strong> one-off onboarding &amp; data migration · 90-day pilot, then 30-day rolling
            </div>
          </div>

          <div class="seat-box" aria-label="Included seats and flat overage rates">
            <div class="seat-box-primary">
              Includes <strong>{lim['max_engineers']} Engineers</strong> + <strong>{lim['max_office']} Office Seats</strong>
            </div>
            <div class="seat-box-overage">
              Extra: <strong>+{fmt_gbp(lim['overage_engineer_monthly'])}/eng</strong> · <strong>+{fmt_gbp(lim['overage_office_monthly'])}/office</strong>
            </div>
          </div>

          {features_block}

          <div class="card-footer">
            <a href="{cta_href}" class="{btn_cls}" data-select-tier="{t['id']}" data-cta-annual="{html.escape(t['cta']['annual'])}" data-cta-monthly="{html.escape(t['cta']['monthly'])}">{html.escape(t['cta']['annual'])}</a>
          </div>
        </article>"""
        )

    monthly_nudge = html.escape(PRICING_CONFIG["billing_modes"]["monthly"]["nudge"])
    annual_summary = html.escape(PRICING_CONFIG["billing_modes"]["annual"]["summary"])
    footnote = html.escape(VAT_FOOTNOTE)

    return f"""      <div class="pricing-widget" data-pricing-widget="{section_instance_id}" data-billing-mode="annual">
        <div class="billing-toggle-bar">
          <div class="billing-toggle" role="group" aria-label="Select billing cadence">
            <button type="button" class="billing-toggle-btn is-active" data-billing-option="annual" aria-pressed="true">
              <span>Annual Prepay</span>
              <span class="billing-pill-tag">2 Months Free + £0 Setup</span>
            </button>
            <button type="button" class="billing-toggle-btn" data-billing-option="monthly" aria-pressed="false">
              <span>Monthly Rolling</span>
              <span class="billing-pill-tag billing-pill-tag-muted">90-Day Pilot</span>
            </button>
          </div>
          <p class="billing-context-note" data-billing-view="annual">{annual_summary}</p>
          <p class="billing-context-note billing-nudge" data-billing-view="monthly" hidden>
            <strong>Tip:</strong> {monthly_nudge}
            <button type="button" class="link-btn" data-billing-option="annual">Switch to Annual Prepay &rarr;</button>
          </p>
        </div>

        <div class="grid-3 pricing-grid">
{"".join(cards_html)}
        </div>

        <p class="vat-note">{footnote}</p>
      </div>"""


def _render_matrix_cell(value, is_featured=False):
    cls = "td-featured" if is_featured else ""
    if value == "Included":
        inner = '<span class="matrix-check" aria-label="Included">✓</span> Included'
    elif value == "—":
        inner = '<span class="matrix-dash" aria-label="Not included">—</span>'
    elif value == "Optional Dedicated Single-Tenant UK Hosting":
        inner = '<span class="badge badge-blue">Optional Dedicated Single-Tenant UK</span>'
    elif value == "Isolated UK Tenancy":
        inner = '<span class="matrix-tag">Isolated UK Tenancy</span>'
    elif value == "White-label landlord portfolio portal":
        inner = '<span class="matrix-check" aria-label="Included">✓</span> <strong>White-label landlord portfolio portal</strong>'
    else:
        inner = html.escape(value)
    return f'<td class="{cls}">{inner}</td>' if cls else f"<td>{inner}</td>"


def render_comparison_matrix_html():
    rows_html = []
    for group in COMPARISON_MATRIX:
        rows_html.append(
            f'            <tr class="tr-category"><th colspan="4" scope="colgroup">{html.escape(group["category"])}</th></tr>'
        )
        for row in group["rows"]:
            rows_html.append(
                "            <tr>"
                f'<td class="td-strong">{html.escape(row["feature"])}</td>'
                f'{_render_matrix_cell(row["field_core"], False)}'
                f'{_render_matrix_cell(row["commercial_ops"], True)}'
                f'{_render_matrix_cell(row["enterprise_fleet"], False)}'
                "</tr>"
            )

    return f"""      <div class="table-wrap">
        <table class="comparison-table">
          <thead>
            <tr>
              <th scope="col">Capability</th>
              <th scope="col">Field Core<br><span class="th-sub">£299/mo · £2,990/yr</span></th>
              <th scope="col" class="th-featured">Commercial Ops <span class="badge badge-blue">Most Popular</span><br><span class="th-sub">£549/mo · £5,490/yr</span></th>
              <th scope="col">Enterprise Fleet<br><span class="th-sub">£1,199/mo · £11,990/yr</span></th>
            </tr>
          </thead>
          <tbody>
{chr(10).join(rows_html)}
          </tbody>
        </table>
      </div>"""


def render_pricing_faqs_html():
    items = []
    for faq in PRICING_FAQS:
        items.append(
            f"""        <details class="faq-item">
          <summary>{html.escape(faq['question'])}</summary>
          <div class="faq-body">{html.escape(faq['answer'])}</div>
        </details>"""
        )
    return "\n".join(items)
