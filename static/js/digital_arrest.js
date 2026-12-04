(function () {
  "use strict";

  const app = document.getElementById("digital-arrest-app");
  if (!app) return;

  const startNode = app.dataset.startNode || "call_incoming";
  let currentNodeId = startNode;
  let path = [];

  const badgeEl = document.getElementById("sim-badge");
  const speakerEl = document.getElementById("sim-speaker");
  const titleEl = document.getElementById("sim-title");
  const dialogueEl = document.getElementById("sim-dialogue");
  const choicesEl = document.getElementById("sim-choices");
  const outcomeEl = document.getElementById("sim-outcome");
  const speakBtn = document.getElementById("sim-speak-btn");
  const restartBtn = document.getElementById("sim-restart-btn");
  const initialData = document.getElementById("sim-initial-data");
  const initialChoicesHTML = choicesEl.innerHTML;

  function renderOutcome(node) {
    choicesEl.classList.add("hidden");
    outcomeEl.classList.remove("hidden");
    outcomeEl.innerHTML = "";

    const panel = document.createElement("div");
    const isGood = node.score >= 80;
    panel.className = "alert " + (isGood ? "alert-success" : "alert-danger");

    const h = document.createElement("h3");
    h.style.marginTop = "0";
    h.textContent = node.title + " (Decision Score: " + node.score + "/100)";
    panel.appendChild(h);

    const p = document.createElement("p");
    p.textContent = node.summary;
    panel.appendChild(p);

    const whyTitle = document.createElement("strong");
    whyTitle.textContent = "Why Safe Action Matters:";
    panel.appendChild(whyTitle);

    const ul1 = document.createElement("ul");
    (node.why_safe || []).forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      ul1.appendChild(li);
    });
    panel.appendChild(ul1);

    const nextTitle = document.createElement("strong");
    nextTitle.textContent = "Recommended Next Steps:";
    panel.appendChild(nextTitle);

    const ul2 = document.createElement("ul");
    (node.next_steps || []).forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      ul2.appendChild(li);
    });
    panel.appendChild(ul2);

    outcomeEl.appendChild(panel);
  }

  function bindChoiceButtons() {
    choicesEl.querySelectorAll(".sim-choice-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const choiceId = btn.dataset.choiceId;
        const { data } = await window.CyberShield.postJson("/api/digital-arrest/step", {
          node_id: currentNodeId,
          choice_id: choiceId,
          path,
        });
        if (data.error) return;

        currentNodeId = data.node_id;
        path = data.path || [];
        const node = data.node;

        if (node.terminal) {
          titleEl.textContent = node.title;
          dialogueEl.textContent = node.summary;
          renderOutcome(node);
          return;
        }

        badgeEl.textContent = node.badge || "ACTIVE SIMULATION";
        speakerEl.textContent = node.speaker || "";
        titleEl.textContent = node.title || "";
        dialogueEl.textContent = node.dialogue || "";
        choicesEl.innerHTML = "";
        (node.choices || []).forEach((ch) => {
          const b = document.createElement("button");
          b.type = "button";
          b.className = "choice-btn sim-choice-btn";
          b.dataset.choiceId = ch.id;
          b.textContent = ch.label;
          choicesEl.appendChild(b);
        });
        bindChoiceButtons();
      });
    });
  }

  bindChoiceButtons();

  if (speakBtn) {
    speakBtn.addEventListener("click", () => {
      window.CyberShield.speakText(dialogueEl.textContent || "");
    });
  }

  if (restartBtn && initialData) {
    restartBtn.addEventListener("click", () => {
      currentNodeId = startNode;
      path = [];
      badgeEl.textContent = initialData.dataset.badge || "";
      speakerEl.textContent = initialData.dataset.speaker || "";
      titleEl.textContent = initialData.dataset.title || "";
      dialogueEl.textContent = initialData.dataset.dialogue || "";
      outcomeEl.classList.add("hidden");
      outcomeEl.innerHTML = "";
      choicesEl.classList.remove("hidden");
      choicesEl.innerHTML = initialChoicesHTML;
      bindChoiceButtons();
    });
  }
})();
