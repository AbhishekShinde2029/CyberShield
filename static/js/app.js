(function () {
  "use strict";

  const csrfMeta = document.querySelector('meta[name="csrf-token"]');
  const CSRF_TOKEN = csrfMeta ? csrfMeta.getAttribute("content") : "";

  window.CyberShield = {
    csrfToken: CSRF_TOKEN,
    async postJson(url, payload) {
      const resp = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRF-Token": CSRF_TOKEN,
        },
        body: JSON.stringify(payload || {}),
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok && !data.error) {
        data.error = "Request failed (" + resp.status + ")";
      }
      return { ok: resp.ok, status: resp.status, data };
    },
    speakText(text) {
      if (!("speechSynthesis" in window)) {
        alert("Voice narration is not supported in this browser.");
        return;
      }
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      const langAttr = document.body.dataset.lang || "en";
      const langMap = { en: "en-IN", hi: "hi-IN", kn: "kn-IN" };
      utter.lang = langMap[langAttr] || "en-IN";
      utter.rate = 0.95;
      const stopBtn = document.getElementById("btn-stop-read");
      if (stopBtn) stopBtn.classList.remove("hidden");
      utter.onend = () => {
        if (stopBtn) stopBtn.classList.add("hidden");
      };
      window.speechSynthesis.speak(utter);
    },
  };

  // Accessibility toggles persisted in localStorage
  const largeBtn = document.getElementById("btn-large-text");
  const contrastBtn = document.getElementById("btn-high-contrast");
  const readBtn = document.getElementById("btn-read-page");
  const stopBtn = document.getElementById("btn-stop-read");

  function syncA11y() {
    const isLarge = localStorage.getItem("cs_large_text") === "1";
    const isContrast = localStorage.getItem("cs_high_contrast") === "1";
    document.body.classList.toggle("a11y-large", isLarge);
    document.body.classList.toggle("a11y-contrast", isContrast);
    if (largeBtn) largeBtn.setAttribute("aria-pressed", String(isLarge));
    if (contrastBtn) contrastBtn.setAttribute("aria-pressed", String(isContrast));
  }
  syncA11y();

  if (largeBtn) {
    largeBtn.addEventListener("click", () => {
      const next = localStorage.getItem("cs_large_text") !== "1";
      localStorage.setItem("cs_large_text", next ? "1" : "0");
      syncA11y();
    });
  }

  if (contrastBtn) {
    contrastBtn.addEventListener("click", () => {
      const next = localStorage.getItem("cs_high_contrast") !== "1";
      localStorage.setItem("cs_high_contrast", next ? "1" : "0");
      syncA11y();
    });
  }

  if (readBtn) {
    readBtn.addEventListener("click", () => {
      const main = document.getElementById("main-content");
      if (main) window.CyberShield.speakText(main.innerText.slice(0, 2200));
    });
  }

  if (stopBtn) {
    stopBtn.addEventListener("click", () => {
      if ("speechSynthesis" in window) window.speechSynthesis.cancel();
      stopBtn.classList.add("hidden");
    });
  }

  // Cyber Safety Assistant widget
  const toggleBtn = document.getElementById("assistant-toggle");
  const panel = document.getElementById("assistant-panel");
  const closeBtn = document.getElementById("assistant-close");
  const form = document.getElementById("assistant-form");
  const input = document.getElementById("assistant-input");
  const msgBox = document.getElementById("assistant-messages");

  function appendAssistantMsg(text, isUser) {
    if (!msgBox) return;
    const div = document.createElement("div");
    div.className = "assistant-msg" + (isUser ? " user" : "");
    div.textContent = text;
    msgBox.appendChild(div);
    msgBox.scrollTop = msgBox.scrollHeight;
  }

  async function askAssistant(questionText) {
    const q = questionText.trim();
    if (!q) return;
    appendAssistantMsg(q, true);
    if (input) input.value = "";
    const { data } = await window.CyberShield.postJson("/api/assistant", { question: q });
    appendAssistantMsg(data.answer || data.error || "Please call 1930 for urgent help.", false);
  }

  if (toggleBtn && panel) {
    toggleBtn.addEventListener("click", () => {
      const isOpen = panel.classList.toggle("open");
      toggleBtn.setAttribute("aria-expanded", String(isOpen));
      if (isOpen && input) input.focus();
    });
  }
  if (closeBtn && panel && toggleBtn) {
    closeBtn.addEventListener("click", () => {
      panel.classList.remove("open");
      toggleBtn.setAttribute("aria-expanded", "false");
    });
  }
  if (form && input) {
    form.addEventListener("submit", (ev) => {
      ev.preventDefault();
      askAssistant(input.value);
    });
  }
  document.querySelectorAll(".faq-quick").forEach((btn) => {
    btn.addEventListener("click", () => askAssistant(btn.dataset.q || ""));
  });
})();
