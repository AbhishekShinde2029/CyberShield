(function () {
  "use strict";

  document.querySelectorAll(".speak-module-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = btn.closest(".module-card");
      const title = card.querySelector("h2")?.textContent || "";
      const body = card.querySelector(".mod-spoken-text")?.innerText || "";
      window.CyberShield.speakText(title + ". " + body);
    });
  });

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
        const totalDone = document.querySelectorAll(".mod-status-badge.badge-safe").length;
        const counter = document.getElementById("module-progress-count");
        if (counter) counter.textContent = String(totalDone);
      } else {
        alertDiv.className = "alert alert-danger";
        alertDiv.textContent = (data.message || data.error || "Check failed.") + (data.explanation ? " " + data.explanation : "");
      }
      feedback.appendChild(alertDiv);
    });
  });
})();
