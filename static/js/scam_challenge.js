(function () {
  "use strict";

  const answered = new Map();
  const scoreEl = document.getElementById("scam-score");
  const attemptedEl = document.getElementById("scam-attempted");

  function refreshScore() {
    let correct = 0;
    answered.forEach((v) => {
      if (v) correct += 1;
    });
    if (scoreEl) scoreEl.textContent = String(correct);
    if (attemptedEl) attemptedEl.textContent = String(answered.size);
  }

  document.querySelectorAll(".scam-choice").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const card = btn.closest(".scam-card");
      const id = card.dataset.id;
      const choice = btn.dataset.choice;
      const resultBox = card.querySelector(".scam-result");

      const { data } = await window.CyberShield.postJson("/api/scam-challenge/evaluate", { id, choice });
      if (data.error) return;

      answered.set(id, Boolean(data.is_correct));
      refreshScore();

      resultBox.innerHTML = "";
      const box = document.createElement("div");
      box.className = "alert " + (data.is_correct ? "alert-success" : "alert-danger");

      const heading = document.createElement("strong");
      heading.textContent = (data.is_correct ? "Correct! " : "Review Red Flags — ") +
        "Classification: " + data.correct_label;
      box.appendChild(heading);

      const ul = document.createElement("ul");
      ul.style.margin = "0.45rem 0";
      (data.red_flags || []).forEach((flag) => {
        const li = document.createElement("li");
        li.textContent = flag;
        ul.appendChild(li);
      });
      box.appendChild(ul);

      const take = document.createElement("p");
      take.style.margin = "0";
      take.textContent = "Takeaway: " + data.takeaway;
      box.appendChild(take);

      resultBox.appendChild(box);
    });
  });
})();
