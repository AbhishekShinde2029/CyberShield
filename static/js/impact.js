(function () {
  "use strict";

  const form = document.getElementById("feedback-form");
  const status = document.getElementById("fb-status");
  if (!form || !status) return;

  form.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const rating = Number(document.getElementById("fb-rating").value);
    const confidence = Number(document.getElementById("fb-conf").value);
    const comments = document.getElementById("fb-comments").value;

    const { ok, data } = await window.CyberShield.postJson("/api/feedback", {
      rating,
      confidence_after: confidence,
      comments,
    });
    status.innerHTML = "";
    const box = document.createElement("div");
    box.className = "alert " + (ok ? "alert-success" : "alert-danger");
    box.textContent = data.message || data.error || "Feedback error.";
    status.appendChild(box);
    if (ok) form.reset();
  });
})();
