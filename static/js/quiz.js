let totalQuestions = 0;
let correctAnswers = 0;

async function loadQuiz() {
  const quizBox = document.getElementById("quiz-box");
  if (!quizBox) return;

  const res = await fetch("http://127.0.0.1:8000/quiz");
  const quiz = await res.json();

  totalQuestions = quiz.length;
  updateScore();

  quizBox.innerHTML = "";

  quiz.forEach(q => {
    const qDiv = document.createElement("div");
    qDiv.className = "question-block";

    const qTitle = document.createElement("div");
    qTitle.className = "question";
    qTitle.innerText = q.question;
    qDiv.appendChild(qTitle);

    q.options.forEach(opt => {
      const btn = document.createElement("div");
      btn.className = "option";
      btn.innerText = opt;

      btn.onclick = async () => {
        if (qDiv.classList.contains("answered")) return;
        qDiv.classList.add("answered");

        const checkRes = await fetch(`http://127.0.0.1:8000/quiz/check/${q.id}/${encodeURIComponent(opt)}`, {
          method: "POST"
        });
        const result = await checkRes.json();

        if (result.correct) {
          btn.classList.add("correct");
          correctAnswers++;
        } else {
          btn.classList.add("wrong");
          [...qDiv.querySelectorAll(".option")].forEach(o => {
            if (o.innerText === result.answer) o.classList.add("correct");
          });
        }

        updateScore();
      };

      qDiv.appendChild(btn);
    });

    quizBox.appendChild(qDiv);
  });
}

// Update score display
function updateScore() {
  const scoreEl = document.getElementById("score");
  scoreEl.innerText = `✅ Score: ${correctAnswers} / ${totalQuestions}`;
}

// Save results to server
document.getElementById("save-btn").addEventListener("click", async () => {
  const payload = {
    score: correctAnswers,
    total: totalQuestions,
    timestamp: new Date().toISOString()
  };

  const res = await fetch("http://127.0.0.1:8000/quiz/save", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });

  const result = await res.json();
  alert("Results saved: " + JSON.stringify(result));
});

if (document.getElementById("quiz-box")) {
  loadQuiz();
}
