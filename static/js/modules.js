(function () {
  "use strict";

  const overviewGrid = document.getElementById("module-overview-grid");
  const readerWrapper = document.getElementById("module-reader-wrapper");
  const backBtn = document.getElementById("back-to-modules-btn");
  const progressBar = document.getElementById("module-progress-bar");
  const moduleCards = Array.from(document.querySelectorAll(".module-detail-stage"));
  const stepperPills = Array.from(document.querySelectorAll(".stepper-pill"));

  function updateProgressUI() {
    const totalDone = document.querySelectorAll(".module-detail-stage .mod-status-badge.badge-safe").length;
    const counter = document.getElementById("module-progress-count");
    if (counter) counter.textContent = String(totalDone);
    if (progressBar) {
      const total = Number(progressBar.dataset.total || 6);
      const pct = total > 0 ? Math.round((totalDone / total) * 100) : 0;
      progressBar.style.width = pct + "%";
    }
  }

  function showOverviewGrid() {
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();
    if (overviewGrid) overviewGrid.classList.remove("hidden");
    if (readerWrapper) readerWrapper.classList.add("hidden");
    moduleCards.forEach((c) => c.classList.add("hidden"));
    if (window.location.hash) {
      history.replaceState(null, "", window.location.pathname);
    }
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function openModuleBySlug(slug, updateHash = true) {
    const target = moduleCards.find((c) => c.dataset.slug === slug);
    if (!target) return;
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();

    if (overviewGrid) overviewGrid.classList.add("hidden");
    if (readerWrapper) readerWrapper.classList.remove("hidden");
    moduleCards.forEach((c) => c.classList.toggle("hidden", c !== target));
    stepperPills.forEach((pill) => pill.classList.toggle("active", pill.dataset.stepSlug === slug));

    if (updateHash) {
      history.replaceState(null, "", "#mod-" + slug);
    }
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  // Click card or Open button -> focused module stage
  document.querySelectorAll(".module-overview-card").forEach((card) => {
    card.addEventListener("click", (ev) => {
      if (ev.target.closest("a")) return;
      const slug = card.dataset.openSlug;
      if (slug) openModuleBySlug(slug);
    });
  });

  document.querySelectorAll(".open-module-btn").forEach((btn) => {
    btn.addEventListener("click", (ev) => {
      ev.stopPropagation();
      const slug = btn.dataset.slug;
      if (slug) openModuleBySlug(slug);
    });
  });

  stepperPills.forEach((pill) => {
    pill.addEventListener("click", () => {
      openModuleBySlug(pill.dataset.stepSlug);
    });
  });

  if (backBtn) backBtn.addEventListener("click", showOverviewGrid);
  document.querySelectorAll(".nav-grid-mod").forEach((btn) => {
    btn.addEventListener("click", showOverviewGrid);
  });

  document.querySelectorAll(".nav-prev-mod").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = btn.closest(".module-detail-stage");
      const idx = Number(card.dataset.index || 0);
      if (idx > 0) openModuleBySlug(moduleCards[idx - 1].dataset.slug);
    });
  });

  document.querySelectorAll(".nav-next-mod").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = btn.closest(".module-detail-stage");
      const idx = Number(card.dataset.index || 0);
      if (idx + 1 < moduleCards.length) openModuleBySlug(moduleCards[idx + 1].dataset.slug);
    });
  });

  // Voice narration per module
  document.querySelectorAll(".speak-module-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = btn.closest(".module-card");
      const title = card.querySelector("h2")?.textContent || "";
      const body = card.querySelector(".mod-spoken-text")?.innerText || "";
      window.CyberShield.speakText(title + ". " + body);
    });
  });

  // Checklist + Mini-quiz completion API
  document.querySelectorAll(".complete-module-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const card = btn.closest(".module-card");
      const moduleId = Number(card.dataset.moduleId);
      const checks = Array.from(card.querySelectorAll(".mod-check"));
      const allChecked = checks.length > 0 && checks.every((c) => c.checked);
      const selectedRadio = card.querySelector('input[type="radio"]:checked');
      const feedback = card.querySelector(".mod-feedback");
      feedback.textContent = "";

      if (!selectedRadio) {
        const div = document.createElement("div");
        div.className = "alert alert-warn";
        div.textContent = "Please choose an answer to the quick module check first.";
        feedback.appendChild(div);
        return;
      }

      const { status, data } = await window.CyberShield.postJson("/api/modules/complete", {
        module_id: moduleId,
        checklist_completed: allChecked,
        mini_quiz_answer: selectedRadio.value,
      });

      const alertDiv = document.createElement("div");
      if (status === 401) {
        alertDiv.className = "alert alert-warn";
        alertDiv.textContent = "Please sign in first to save module progress toward your Certificate.";
        feedback.appendChild(alertDiv);
        return;
      }

      if (data.passed) {
        alertDiv.className = "alert alert-success";
        let msg = data.message + " " + (data.explanation || "");
        if (data.new_badges && data.new_badges.length) {
          msg += " Badge unlocked: " + data.new_badges.join(", ") + "!";
        }
        alertDiv.textContent = msg;

        const badge = card.querySelector(".mod-status-badge");
        if (badge) {
          badge.className = "badge badge-safe mod-status-badge";
          badge.textContent = "Completed";
        }
        const ovBadge = document.querySelector('.overview-status-badge[data-mod-badge="' + moduleId + '"]');
        if (ovBadge) {
          ovBadge.className = "badge badge-safe overview-status-badge";
          ovBadge.textContent = "✓ Completed";
        }
        const pill = document.querySelector('.stepper-pill[data-step-id="' + moduleId + '"]');
        if (pill) pill.classList.add("done");

        updateProgressUI();
      } else {
        alertDiv.className = "alert alert-danger";
        alertDiv.textContent = (data.message || data.error || "Check failed.") + (data.explanation ? " " + data.explanation : "");
      }
      feedback.appendChild(alertDiv);
    });
  });

  // Initial state: sync progress bar and deep-link if #mod-<slug> is in URL
  updateProgressUI();
  if (window.location.hash && window.location.hash.startsWith("#mod-")) {
    const slug = window.location.hash.slice(5);
    openModuleBySlug(slug, false);
  }
})();
