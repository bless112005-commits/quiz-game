const get = id => document.getElementById(id);
let questions = [];
let answers = [];

get("startBtn").onclick = async () => {
  questions = await (await fetch("/questions")).json();
  get("start").hidden = true;
  get("quiz").hidden = false;
  showQuestion();
};

function showQuestion() {
  const i = answers.length;
  get("progress").textContent = `Question ${i + 1} of ${questions.length}`;
  get("question").textContent = questions[i].q;
  get("options").innerHTML = "";
  questions[i].options.forEach((text, choice) => {
    const button = document.createElement("button");
    button.textContent = text;
    button.onclick = () => {
      answers.push(choice);
      answers.length < questions.length ? showQuestion() : finish();
    };
    get("options").appendChild(button);
  });
}

async function finish() {
  const response = await fetch("/submit", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: get("name").value, answers })
  });
  const data = await response.json();
  get("quiz").hidden = true;
  get("result").hidden = false;
  get("score").textContent = `You scored ${data.score} out of ${data.total}`;
  data.top.forEach(([name, score]) => {
    const item = document.createElement("li");
    item.textContent = `${name}: ${score}`;
    get("board").appendChild(item);
  });
}
