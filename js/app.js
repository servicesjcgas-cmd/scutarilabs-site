/* ScutariLabs Studio — Zero-Dependency Vanilla ES6 Interactivity */
(function () {
  "use strict";

  /* 1. Accessible Mobile Navigation Drawer */
  const toggleBtn = document.querySelector("[data-mobile-toggle]");
  const drawer = document.querySelector("[data-mobile-drawer]");
  if (toggleBtn && drawer) {
    const closeDrawer = () => {
      drawer.classList.remove("is-open");
      toggleBtn.setAttribute("aria-expanded", "false");
    };
    toggleBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      const open = drawer.classList.toggle("is-open");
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

  /* 2. Accessible 5-Tab Statutory Module Explorer (/engine) */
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

  /* 3. Option 1 Banded SaaS Savings Calculator (/pricing) */
  const calc = document.querySelector("[data-pricing-calc]");
  if (calc) {
    const engInput = calc.querySelector("#calc-engineers");
    const offInput = calc.querySelector("#calc-office");
    const engOut = calc.querySelector("#calc-engineers-val");
    const offOut = calc.querySelector("#calc-office-val");
    const tierOut = calc.querySelector("#calc-tier-name");
    const scutariMoOut = calc.querySelector("#calc-scutari-mo");
    const scutari3YrOut = calc.querySelector("#calc-scutari-3yr");
    const tradifyOut = calc.querySelector("#calc-save-tradify");
    const joblogicOut = calc.querySelector("#calc-save-joblogic");
    const commusoftOut = calc.querySelector("#calc-save-commusoft");
    const tradifySub = calc.querySelector("#calc-sub-tradify");
    const joblogicSub = calc.querySelector("#calc-sub-joblogic");
    const commusoftSub = calc.querySelector("#calc-sub-commusoft");

    const fmtGBP = (n) => "£" + Math.round(n).toLocaleString("en-GB");

    const updateCalc = () => {
      const eng = parseInt(engInput.value, 10) || 10;
      const off = parseInt(offInput.value, 10) || 2;
      engOut.textContent = eng + (eng === 1 ? " field engineer" : " field engineers");
      offOut.textContent = off + (off === 1 ? " office seat" : " office seats");

      let tierName = "Core Team";
      let baseMo = 399;
      if (eng >= 16) {
        tierName = "Scale Operations";
        baseMo = 649;
      } else if (eng >= 11) {
        tierName = "Growth Team";
        baseMo = 499;
      }

      const extraOffice = Math.max(0, off - 5);
      const scutariMo = baseMo + extraOffice * 25;
      const scutari3Yr = scutariMo * 36;
      const seats = eng + off;

      const rivals = [
        { rate: 44, out: tradifyOut, sub: tradifySub },
        { rate: 49, out: joblogicOut, sub: joblogicSub },
        { rate: 59, out: commusoftOut, sub: commusoftSub },
      ];

      tierOut.textContent = tierName + (extraOffice > 0 ? " + " + extraOffice + " extra seat(s)" : " (5 office seats free)");
      scutariMoOut.textContent = fmtGBP(scutariMo) + "/mo";
      scutari3YrOut.textContent = fmtGBP(scutari3Yr) + " over 3 yrs (£0 setup)";

      rivals.forEach((r) => {
        const rivalMo = seats * r.rate;
        const rival3Yr = rivalMo * 36;
        const saveMo = rivalMo - scutariMo;
        const save3Yr = rival3Yr - scutari3Yr;
        const pct = rival3Yr > 0 ? ((save3Yr / rival3Yr) * 100).toFixed(1) : "0.0";
        if (save3Yr > 0) {
          r.out.textContent = "Save " + fmtGBP(save3Yr);
          r.sub.textContent = fmtGBP(saveMo) + "/mo (" + pct + "%) vs " + fmtGBP(rivalMo) + "/mo";
        } else {
          r.out.textContent = fmtGBP(rivalMo) + "/mo";
          r.sub.textContent = "Rival total " + fmtGBP(rival3Yr) + " over 3 yrs";
        }
      });
    };

    engInput.addEventListener("input", updateCalc);
    offInput.addEventListener("input", updateCalc);
    updateCalc();
  }

  /* 4. Accessible Lead / Procurement / SDK Inquiry Form Handler */
  document.querySelectorAll("form[data-scutari-form]").forEach((form) => {
    const statusBox = form.querySelector("[data-form-status]");
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalLabel = submitBtn ? submitBtn.textContent : "Submit";

    form.addEventListener("submit", async (e) => {
      e.preventDefault();

      // Honeypot silent drop
      const honey = form.querySelector('input[name="_honey"]');
      if (honey && honey.value.trim() !== "") {
        if (statusBox) {
          statusBox.className = "form-status is-visible is-success";
          statusBox.textContent = "Thank you — your enquiry has been recorded.";
        }
        form.reset();
        return;
      }

      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "Sending enquiry…";
      }
      if (statusBox) {
        statusBox.className = "form-status";
        statusBox.textContent = "";
      }

      const ajaxEndpoint = form.getAttribute("data-ajax-endpoint") || "https://formsubmit.co/ajax/admin@scutarilabs.com";
      const formData = new FormData(form);

      try {
        const res = await fetch(ajaxEndpoint, {
          method: "POST",
          headers: { Accept: "application/json" },
          body: formData,
        });
        if (!res.ok) throw new Error("HTTP " + res.status);
        if (statusBox) {
          statusBox.className = "form-status is-visible is-success";
          statusBox.innerHTML =
            "<strong>Enquiry received.</strong> Our UK engineering desk will respond within 1 business day. For urgent queries, email <a href=\"mailto:admin@scutarilabs.com\">admin@scutarilabs.com</a>.";
        }
        form.reset();
      } catch (_err) {
        const source = form.querySelector('input[name="source_page"]')?.value || "[Lead]";
        const subject = encodeURIComponent("ScutariLabs Enquiry " + source);
        if (statusBox) {
          statusBox.className = "form-status is-visible is-error";
          statusBox.innerHTML =
            'We could not submit the form automatically right now. Please email your brief directly to <a href="mailto:admin@scutarilabs.com?subject=' +
            subject +
            '">admin@scutarilabs.com</a> and we will respond within 1 business day.';
        }
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = originalLabel;
        }
      }
    });
  });
})();
