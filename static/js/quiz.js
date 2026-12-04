(function () {
  "use strict";

  const cfgForm = document.getElementById("quiz-config-form");
  const activeBox = document.getElementById("quiz-active-box");
  const activeTitle = document.getElementById("quiz-active-title");
  const timerBadge = document.getElementById("quiz-timer-badge");
  const timerEl = document.getElementById("quiz-timer");
  const qForm = document.getElementById("quiz-questions-form");
  const resBox = document.getElementById("quiz-results-box");
  if (!cfgForm || !qForm) return;

  let activeToken = null;
  let timerHandle = null;

  function stopTimer() {
    if (timerHandle) {
      clearInterval(timerHandle);
      timerHandle = null;
    }
  }

  function startTimer(seconds) {
    stopTimer();
    if (!seconds || seconds <= 0) {
      timerBadge.classList.add("hidden");
      return;
    }
    let rem = seconds;
    timerBadge.classList.remove("hidden");
    const render = () => {
      const m = String(Math.floor(rem / 60)).padStart(2, "0");
      const s = String(rem % 60).padStart(2, "0");
      timerEl.textContent = m + ":" + s;
    };
    render();
    timerHandle = setInterval(() => {
      rem -= 1;
      render();
      if (rem <= 0) {
        stopTimer();
        submitQuiz();
      }
    }, 1000);
  }

  async function submitQuiz() {
    stopTimer();
    const answers = {};
    qForm.querySelectorAll("fieldset[data-qid]").forEach((fs) => {
      const qid = fs.dataset.qid;
      const checked = fs.querySelector('input[type="radio"]:checked');
      if (checked) answers[qid] = checked.value;
    });

    const { ok, data } = await window.CyberShield.postJson("/api/quiz/submit", {
      quiz_token: activeToken,
      answers,
    });
    if (!ok) {
      resBox.classList.remove("hidden");
      resBox.innerHTML = "";
      const err = document.createElement("div");
      err.className = "alert alert-danger";
      err.textContent = data.error || "Failed to grade quiz.";
      resBox.appendChild(err);
      return;
    }

    activeBox.classList.add("hidden");
    resBox.classList.remove("hidden");
    resBox.innerHTML = "";

    const h = document.createElement("h2");
    h.textContent = "Assessment Score: " + data.score + " / " + data.total_questions + " (" + data.percentage + "%)";
    resBox.appendChild(h);

    if (data.pre_post_comparison) {
      const cmp = document.createElement("div");
      cmp.className = "alert alert-success";
      const c = data.pre_post_comparison;
      cmp.textContent = "Baseline Pre-Test Avg: " + c.pre_avg + "% → Post-Test Avg: " + c.post_avg + "% (" +
        (c.percentage_point_increase >= 0 ? "+" : "") + c.percentage_point_increase + " pp" +
        (c.relative_improvement_pct !== null ? ", " + c.relative_improvement_pct + "% relative improvement" : "") + ")";
      resBox.appendChild(cmp);
    }

    if (data.new_badges && data.new_badges.length) {
      const bDiv = document.createElement("div");
      bDiv.className = "alert alert-info";
      bDiv.textContent = "Badges Unlocked: " + data.new_badges.join(", ");
      resBox.appendChild(bDiv);
    }

    const th = document.createElement("h3");
    th.textContent = "Topic-Wise Breakdown";
    resBox.appendChild(th);
    const topicGrid = document.createElement("div");
    topicGrid.className = "grid-3";
    Object.entries(data.topic_breakdown || {}).forEach(([cat, counts]) => {
      const card = document.createElement("div");
      card.className = "card";
      const pct = counts.total ? Math.round((counts.correct / counts.total) * 100) : 0;
      const title = document.createElement("strong");
      title.textContent = cat.replace(/_/g, " ").toUpperCase();
      const val = document.createElement("p");
      val.textContent = counts.correct + " / " + counts.total + " (" + pct + "%)";
      card.appendChild(title);
      card.appendChild(val);
      topicGrid.appendChild(card);
    });
    resBox.appendChild(topicGrid);

    const rh = document.createElement("h3");
    rh.style.marginTop = "1.2rem";
    rh.textContent = "Question Review & Explanations";
    resBox.appendChild(rh);

    (data.review || []).forEach((item, idx) => {
      const box = document.createElement("div");
      box.className = "alert " + (item.is_correct ? "alert-success" : "alert-danger");
      const qLine = document.createElement("strong");
      qLine.textContent = "Q" + (idx + 1) + ". " + item.question_text;
      box.appendChild(qLine);

      const ansLine = document.createElement("p");
      ansLine.style.margin = "0.3rem 0";
      ansLine.textContent = "Your answer: " + item.chosen_text + " | Correct answer: " + item.correct_text;
      box.appendChild(ansLine);

      const expLine = document.createElement("small");
      expLine.textContent = "Explanation: " + item.explanation;
      box.appendChild(expLine);
      resBox.appendChild(box);
    });

    if (data.cert_status && data.cert_status.eligible && data.cert_status.certificate) {
      const certLink = document.createElement("a");
      certLink.href = "/certificate";
      certLink.className = "btn btn-success";
      certLink.textContent = "🎓 Certificate Unlocked! View & Print Now";
      resBox.appendChild(certLink);
    }
  }

  cfgForm.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const quizType = document.getElementById("quiz-type").value;
    const difficulty = document.getElementById("quiz-difficulty").value;
    const category = document.getElementById("quiz-category").value;
    const limit = Number(document.getElementById("quiz-limit").value);

    const { ok, data } = await window.CyberShield.postJson("/api/quiz/start", {
      quiz_type: quizType,
      difficulty,
      category,
      limit,
    });
    if (!ok || !data.questions || !data.questions.length) {
      resBox.classList.remove("hidden");
      resBox.innerHTML = "";
      const warn = document.createElement("div");
      warn.className = "alert alert-warn";
      warn.textContent = data.error || "No matching questions found for this filter. Try 'All Topics' or 'Mixed Difficulty'.";
      resBox.appendChild(warn);
      return;
    }

    activeToken = data.quiz_token;
    resBox.classList.add("hidden");
    activeBox.classList.remove("hidden");
    activeTitle.textContent = quizType.replace("_", " ").toUpperCase() + " (" + data.questions.length + " Questions)";

    qForm.innerHTML = "";
    data.questions.forEach((q, idx) => {
      const fs = document.createElement("fieldset");
      fs.dataset.qid = String(q.question_id);
      fs.style.border = "1px solid var(--border)";
      fs.style.borderRadius = "10px";
      fs.style.padding = "0.9rem";
      fs.style.marginBottom = "0.9rem";

      const leg = document.createElement("legend");
      leg.innerHTML = "";
      leg.textContent = "Q" + (idx + 1) + " [" + q.category + " · " + q.difficulty + "]";
      leg.style.fontWeight = "700";
      fs.appendChild(leg);

      const p = document.createElement("p");
      p.style.marginTop = "0";
      p.textContent = q.question_text;
      fs.appendChild(p);

      (q.options || []).forEach((opt) => {
        const lbl = document.createElement("label");
        lbl.style.display = "block";
        lbl.style.fontWeight = "400";
        lbl.style.marginBottom = "0.35rem";
        lbl.style.cursor = "pointer";
        const radio = document.createElement("input");
        radio.type = "radio";
        radio.name = "q-" + q.question_id;
        radio.value = opt.key;
        lbl.appendChild(radio);
        lbl.appendChild(document.createTextNode(" " + opt.text));
        fs.appendChild(lbl);
      });
      qForm.appendChild(fs);
    });

    const submitBtn = document.createElement("button");
    submitBtn.type = "submit";
    submitBtn.className = "btn btn-success";
    submitBtn.textContent = "Submit Assessment & See Explanations";
    qForm.appendChild(submitBtn);

    startTimer(data.time_limit_seconds);
  });

  qForm.addEventListener("submit", (ev) => {
    ev.preventDefault();
    submitQuiz();
  });
})();
