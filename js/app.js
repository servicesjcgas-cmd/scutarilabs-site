/* ScutariLabs Studio — Zero-Dependency Vanilla ES6 Interactivity */
(function () {
  "use strict";

  /* 1. Accessible Mobile Navigation Drawer */
  const toggleBtn = document.querySelector("[data-mobile-toggle]");
  const drawer = document.querySelector("[data-mobile-drawer]");
  if (toggleBtn && drawer) {
    const closeDrawer = () => {
      drawer.classList.remove("is-open");
      drawer.hidden = true;
      toggleBtn.setAttribute("aria-expanded", "false");
    };
    toggleBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      const open = !drawer.classList.contains("is-open");
      drawer.classList.toggle("is-open", open);
      drawer.hidden = !open;
      toggleBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    drawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", closeDrawer);
    });
    document.addEventListener("click", (e) => {
      if (!drawer.contains(e.target) && !toggleBtn.contains(e.target)) {
        closeDrawer();
      }
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeDrawer();
    });
  }

  /* 2. Accessible Statutory Module Tabs (/engine) */
  document.querySelectorAll("[data-tabs]").forEach((tabRoot) => {
    const tabs = Array.from(tabRoot.querySelectorAll('[role="tab"]'));
    const panels = Array.from(tabRoot.querySelectorAll('[role="tabpanel"]'));
    const activate = (tab) => {
      const targetId = tab.getAttribute("aria-controls");
      tabs.forEach((t) => {
        const selected = t === tab;
        t.setAttribute("aria-selected", selected ? "true" : "false");
        t.setAttribute("tabindex", selected ? "0" : "-1");
      });
      panels.forEach((p) => {
        p.hidden = p.id !== targetId;
      });
    };
    tabs.forEach((tab, idx) => {
      tab.addEventListener("click", () => activate(tab));
      tab.addEventListener("keydown", (e) => {
        if (e.key === "ArrowRight") {
          e.preventDefault();
          const next = tabs[(idx + 1) % tabs.length];
          activate(next);
          next.focus();
        } else if (e.key === "ArrowLeft") {
          e.preventDefault();
          const prev = tabs[(idx - 1 + tabs.length) % tabs.length];
          activate(prev);
          prev.focus();
        }
      });
    });
  });

  /* 3. Honest Lead / Procurement / SDK Inquiry Form Handler */
  document.querySelectorAll("form[data-scutari-form]").forEach((form) => {
    const statusBox = form.querySelector("[data-form-status]");
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalLabel = submitBtn ? submitBtn.textContent.trim() : "Submit";

    const buildMailtoHref = (payload) => {
      const source = payload.source_page || "[Enquiry]";
      const subject = encodeURIComponent("ScutariLabs Enquiry " + source);
      const lines = [];
      Object.keys(payload).forEach((k) => {
        if (k.startsWith("_") || !payload[k]) return;
        lines.push(k.replace(/_/g, " ") + ": " + payload[k]);
      });
      return "mailto:admin@scutarilabs.com?subject=" + subject + "&body=" + encodeURIComponent(lines.join("\n"));
    };

    const showFailure = (payload, reason) => {
      if (!statusBox) return;
      const mailto = buildMailtoHref(payload);
      statusBox.className = "form-status is-visible is-error";
      statusBox.textContent = "";

      const strong = document.createElement("strong");
      strong.textContent = "Unable to confirm automatic delivery. ";
      statusBox.appendChild(strong);

      const detail = document.createElement("span");
      detail.textContent =
        (reason ? reason + " " : "") +
        "To ensure your enquiry is not lost, click below to send your pre-filled details directly via email: ";
      statusBox.appendChild(detail);

      const link = document.createElement("a");
      link.href = mailto;
      link.style.fontWeight = "700";
      link.style.textDecoration = "underline";
      link.textContent = "Send pre-filled email to admin@scutarilabs.com →";
      statusBox.appendChild(link);
    };

    form.addEventListener("submit", async (e) => {
      e.preventDefault();

      // Honeypot check (hidden input with autocomplete="off")
      const honey = form.querySelector('input[name="_honey"]');
      if (honey && honey.value.trim() !== "") {
        return;
      }

      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }

      const raw = new FormData(form);
      const payload = {};
      const multi = {};
      raw.forEach((value, key) => {
        if (key === "_honey") return;
        const cleanKey = key.endsWith("[]") ? key.slice(0, -2) : key;
        if (key.endsWith("[]")) {
          if (!multi[cleanKey]) multi[cleanKey] = [];
          multi[cleanKey].push(String(value));
        } else {
          payload[cleanKey] = String(value).trim();
        }
      });
      Object.keys(multi).forEach((k) => {
        payload[k] = multi[k].join(", ");
      });
      if (payload.email) {
        payload._replyto = payload.email;
      }

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "Sending…";
      }
      if (statusBox) {
        statusBox.className = "form-status";
        statusBox.textContent = "";
      }

      const ajaxEndpoint =
        form.getAttribute("data-ajax-endpoint") || "https://formsubmit.co/ajax/admin@scutarilabs.com";

      try {
        const res = await fetch(ajaxEndpoint, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "application/json",
          },
          body: JSON.stringify(payload),
        });

        let data = null;
        try {
          data = await res.json();
        } catch (_parseErr) {
          data = null;
        }

        const confirmed =
          res.ok &&
          data !== null &&
          (data.ok === true || data.success === true || data.success === "true");

        if (!confirmed) {
          const reason =
            data && typeof data.message === "string" && data.message.trim()
              ? "(" + data.message.trim() + ")"
              : "(HTTP " + res.status + ")";
          showFailure(payload, reason);
          return;
        }

        if (statusBox) {
          statusBox.className = "form-status is-visible is-success";
          statusBox.innerHTML =
            '<strong>Enquiry delivered.</strong> Our UK engineering desk will respond within 1 business day. For urgent queries, email <a href="mailto:admin@scutarilabs.com">admin@scutarilabs.com</a>.';
        }
        form.reset();
      } catch (_err) {
        showFailure(payload, "(Network or CORS error)");
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = originalLabel;
        }
      }
    });
  });

  /* 4. Interactive Commercial Pricing Billing Toggle & Tier Pre-Selection */
  const TIER_LABELS = {
    field_core: "Field Core (£299/mo or £2,990/yr ex-VAT)",
    commercial_ops: "Commercial Ops (£549/mo or £5,490/yr ex-VAT)",
    enterprise_fleet: "Enterprise Fleet (£1,199/mo or £11,990/yr ex-VAT)",
    estate_standard: "Estate Standard (£10,950 setup + £1,450/mo ex-VAT)",
    estate_portfolio: "Estate Portfolio (£14,500 setup + £1,895/mo ex-VAT)",
    enterprise_custom: "Enterprise Custom (5,000+ units / 25+ sites)",
  };

  document.querySelectorAll("[data-select-tier]").forEach((cta) => {
    cta.addEventListener("click", () => {
      const tierId = cta.getAttribute("data-select-tier");
      const label = tierId && TIER_LABELS[tierId];
      if (!label) return;
      document.querySelectorAll("[data-tier-hidden]").forEach((input) => {
        input.value = label;
      });
      document.querySelectorAll("[data-tier-banner]").forEach((banner) => {
        banner.textContent = "Selected plan: " + label;
        banner.hidden = false;
      });
    });
  });

  const pricingWidgets = document.querySelectorAll("[data-pricing-widget]");
  if (pricingWidgets.length > 0) {
    const applyBillingMode = (widget, mode) => {
      const normalized = mode === "monthly" ? "monthly" : "annual";
      widget.setAttribute("data-billing-mode", normalized);

      widget.querySelectorAll(".billing-toggle-btn[data-billing-option]").forEach((btn) => {
        const active = btn.getAttribute("data-billing-option") === normalized;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-pressed", active ? "true" : "false");
      });

      widget.querySelectorAll("[data-billing-view]").forEach((el) => {
        el.hidden = el.getAttribute("data-billing-view") !== normalized;
      });

      widget.querySelectorAll("[data-select-tier]").forEach((cta) => {
        const label =
          normalized === "monthly"
            ? cta.getAttribute("data-cta-monthly")
            : cta.getAttribute("data-cta-annual");
        if (label) cta.textContent = label;
      });
    };

    pricingWidgets.forEach((widget) => {
      const initial = widget.getAttribute("data-billing-mode") || "annual";
      applyBillingMode(widget, initial);

      widget.querySelectorAll("[data-billing-option]").forEach((btn) => {
        btn.addEventListener("click", () => {
          applyBillingMode(widget, btn.getAttribute("data-billing-option"));
        });
      });
    });
  }
})();
