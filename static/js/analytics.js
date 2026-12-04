(function () {
  "use strict";

  const dataNode = document.getElementById("analytics-data");
  const analytics = dataNode ? JSON.parse(dataNode.dataset.analytics || "{}") : {};

  function drawPrePostChart() {
    const canvas = document.getElementById("chart-pre-post");
    if (!canvas || !canvas.getContext) return;
    const ctx = canvas.getContext("2d");
    const w = canvas.width;
    const h = canvas.height;
    ctx.clearRect(0, 0, w, h);

    const pre = analytics.impact ? Number(analytics.impact.pre_avg || 0) : 0;
    const post = analytics.impact ? Number(analytics.impact.post_avg || 0) : 0;

    ctx.strokeStyle = "#cbd5e1";
    ctx.beginPath();
    ctx.moveTo(55, 25);
    ctx.lineTo(55, h - 40);
    ctx.lineTo(w - 20, h - 40);
    ctx.stroke();

    const maxH = h - 75;
    const bars = [
      { label: "Baseline Pre-Test", value: pre, color: "#d97706", x: 115 },
      { label: "Final Post-Test", value: post, color: "#15803d", x: 275 },
    ];

    ctx.font = "bold 13px system-ui, sans-serif";
    bars.forEach((b) => {
      const barH = (Math.min(100, Math.max(0, b.value)) / 100) * maxH;
      const y = h - 40 - barH;
      ctx.fillStyle = b.color;
      ctx.fillRect(b.x, y, 80, barH);
      ctx.fillStyle = "#0f2942";
      ctx.fillText(b.value + "%", b.x + 18, y - 8);
      ctx.fillText(b.label, b.x - 14, h - 18);
    });
  }

  function drawCategoryChart() {
    const canvas = document.getElementById("chart-categories");
    if (!canvas || !canvas.getContext) return;
    const ctx = canvas.getContext("2d");
    const w = canvas.width;
    const h = canvas.height;
    ctx.clearRect(0, 0, w, h);

    const cats = analytics.category_stats || [];
    ctx.font = "12px system-ui, sans-serif";
    if (!cats.length) {
      ctx.fillStyle = "#475569";
      ctx.fillText("No topic-level quiz attempts recorded yet.", 24, 110);
      return;
    }

    cats.slice(0, 6).forEach((c, idx) => {
      const y = 24 + idx * 34;
      const barW = (Math.min(100, Math.max(0, c.accuracy_pct)) / 100) * (w - 195);
      ctx.fillStyle = "#0f2942";
      ctx.fillText(c.category.replace(/_/g, " "), 12, y + 14);
      ctx.fillStyle = "#e2e8f0";
      ctx.fillRect(145, y, w - 195, 20);
      ctx.fillStyle = c.accuracy_pct < 60 ? "#b91c1c" : "#0e7490";
      ctx.fillRect(145, y, barW, 20);
      ctx.fillStyle = "#0f2942";
      ctx.fillText(c.accuracy_pct + "%", w - 42, y + 14);
    });
  }

  drawPrePostChart();
  drawCategoryChart();

  const campForm = document.getElementById("campaign-form");
  const campMsg = document.getElementById("campaign-msg");
  const tableBody = document.querySelector("#campaigns-table tbody");

  if (campForm) {
    campForm.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const { ok, data } = await window.CyberShield.postJson("/api/admin/campaigns", {
        campaign_name: document.getElementById("camp-name").value,
        location: document.getElementById("camp-loc").value,
        event_date: document.getElementById("camp-date").value,
        target_module: document.getElementById("camp-module").value,
        expected_participants: Number(document.getElementById("camp-expected").value || 30),
      });
      campMsg.innerHTML = "";
      const box = document.createElement("div");
      box.className = "alert " + (ok ? "alert-success" : "alert-danger");
      if (!ok) {
        box.textContent = data.error || "Could not create campaign.";
        campMsg.appendChild(box);
        return;
      }
      box.textContent = "Created campaign " + data.campaign_code + " (" + data.campaign_name + "). Refreshing list...";
      campMsg.appendChild(box);
      window.location.reload();
    });
  }

  if (tableBody) {
    tableBody.querySelectorAll(".record-att-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const cid = btn.dataset.cid;
        const { ok, data } = await window.CyberShield.postJson("/api/admin/campaigns/" + cid + "/attendance", {});
        if (ok) {
          const row = btn.closest("tr");
          const cell = row.querySelector(".camp-att-cell");
          if (cell) {
            const parts = cell.textContent.split("/");
            cell.textContent = data.recorded_attendance + " / " + (parts[1] ? parts[1].trim() : "");
          }
        }
      });
    });
  }

  const resetForm = document.getElementById("admin-reset-form");
  const resetOut = document.getElementById("admin-reset-output");
  if (resetForm && resetOut) {
    resetForm.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const email = document.getElementById("reset-learner-email").value;
      const { ok, data } = await window.CyberShield.postJson("/api/admin/reset-link", { email });
      resetOut.innerHTML = "";
      const box = document.createElement("div");
      box.className = "alert " + (ok ? "alert-success" : "alert-danger");
      if (!ok) {
        box.textContent = data.error || "Unable to generate reset link.";
        resetOut.appendChild(box);
        return;
      }
      const msg = document.createElement("div");
      msg.textContent = "One-time link valid for " + data.expires_minutes + " minutes for " + data.email + ":";
      const linkInput = document.createElement("input");
      linkInput.type = "text";
      linkInput.readOnly = true;
      linkInput.value = data.reset_url;
      linkInput.style.marginTop = "0.4rem";
      box.appendChild(msg);
      box.appendChild(linkInput);
      resetOut.appendChild(box);
    });
  }
})();
