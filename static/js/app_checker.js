(function () {
  "use strict";

  const form = document.getElementById("app-checker-form");
  const out = document.getElementById("app-analysis-output");
  if (!form || !out) return;

  function applyPreset(p) {
    document.getElementById("app-name").value = p.app_name || "";
    document.getElementById("app-dev").value = p.developer || "";
    document.getElementById("app-category").value = p.category || "flashlight_utility";
    document.getElementById("app-source").value = p.download_source || "official_store";
    document.getElementById("app-privacy").value = p.privacy_policy || "missing";

    const perms = new Set(p.permissions || []);
    form.querySelectorAll('input[name="perm"]').forEach((cb) => {
      cb.checked = perms.has(cb.value);
    });
    const behs = new Set(p.behaviors || []);
    form.querySelectorAll('input[name="behavior"]').forEach((cb) => {
      cb.checked = behs.has(cb.value);
    });
  }

  function renderResult(data) {
    out.innerHTML = "";
    const h = document.createElement("h2");
    h.textContent = "Safety Assessment: " + data.app_name;
    out.appendChild(h);

    const badge = document.createElement("span");
    badge.className = "badge " + (
      data.risk_level === "high" ? "badge-danger" : data.risk_level === "medium" ? "badge-warn" : "badge-safe"
    );
    badge.textContent = data.classification + " (" + data.risk_score + "/100)";
    out.appendChild(badge);

    const track = document.createElement("div");
    track.className = "risk-meter-track";
    const fill = document.createElement("div");
    fill.className = "risk-meter-fill";
    fill.style.width = data.risk_score + "%";
    fill.style.background = data.risk_level === "high" ? "#b91c1c" : data.risk_level === "medium" ? "#d97706" : "#15803d";
    track.appendChild(fill);
    out.appendChild(track);

    const rec = document.createElement("div");
    rec.className = "alert " + (data.risk_level === "high" ? "alert-danger" : "alert-warn");
    rec.textContent = data.recommendation;
    out.appendChild(rec);

    if (data.findings && data.findings.length) {
      const fh = document.createElement("h3");
      fh.textContent = "Triggered Rules & Permission Findings";
      out.appendChild(fh);

      const ul = document.createElement("ul");
      data.findings.forEach((f) => {
        const li = document.createElement("li");
        const strong = document.createElement("strong");
        strong.textContent = "[" + f.severity.toUpperCase() + "] " + f.rule + ": ";
        li.appendChild(strong);
        li.appendChild(document.createTextNode(f.detail));
        ul.appendChild(li);
      });
      out.appendChild(ul);
    }

    const disc = document.createElement("div");
    disc.className = "alert";
    disc.style.fontSize = "0.85rem";
    disc.textContent = data.disclaimer;
    out.appendChild(disc);
  }

  async function runCheck() {
    const permissions = Array.from(form.querySelectorAll('input[name="perm"]:checked')).map((c) => c.value);
    const behaviors = Array.from(form.querySelectorAll('input[name="behavior"]:checked')).map((c) => c.value);

    const { ok, data } = await window.CyberShield.postJson("/api/app-checker/analyze", {
      app_name: document.getElementById("app-name").value,
      developer: document.getElementById("app-dev").value,
      category: document.getElementById("app-category").value,
      download_source: document.getElementById("app-source").value,
      privacy_policy: document.getElementById("app-privacy").value,
      permissions,
      behaviors,
    });
    if (!ok) {
      out.innerHTML = "";
      const err = document.createElement("div");
      err.className = "alert alert-danger";
      err.textContent = data.error || "Unable to analyze profile.";
      out.appendChild(err);
      return;
    }
    renderResult(data);
  }

  document.querySelectorAll(".preset-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const p = JSON.parse(btn.dataset.preset || "{}");
      applyPreset(p);
      runCheck();
    });
  });

  form.addEventListener("submit", (ev) => {
    ev.preventDefault();
    runCheck();
  });
})();
