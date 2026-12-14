import sqlite3
from flask import Flask, jsonify, request, send_file

app = Flask(__name__)
DB = "scores.db"

QUESTIONS = [
    {"q": "Which language styles a web page?", "options": ["HTML", "CSS", "Python", "SQL"], "answer": 1},
    {"q": "Which keyword creates a function in Python?", "options": ["func", "function", "def", "make"], "answer": 2},
    {"q": "Which HTML tag makes a link?", "options": ["<a>", "<p>", "<div>", "<img>"], "answer": 0},
    {"q": "Which SQL command reads data?", "options": ["INSERT", "DELETE", "UPDATE", "SELECT"], "answer": 3},
    {"q": "What does JavaScript mainly add to a page?", "options": ["Colours", "Behaviour", "Storage disks", "Internet"], "answer": 1},
]


def run_sql(sql, values=()):
    """Run one SQL statement and return any rows."""
    con = sqlite3.connect(DB)
    with con:
        rows = con.execute(sql, values).fetchall()
    con.close()
    return rows


run_sql("CREATE TABLE IF NOT EXISTS scores (id INTEGER PRIMARY KEY, name TEXT, score INTEGER)")


@app.get("/")
def home():
    return send_file("index.html")


@app.get("/style.css")
def style():
    return send_file("style.css")


@app.get("/script.js")
def script():
    return send_file("script.js")


@app.get("/questions")
def questions():
    # The correct answers stay on the server.
    return jsonify([{"q": x["q"], "options": x["options"]} for x in QUESTIONS])


@app.post("/submit")
def submit():
    data = request.get_json()
    name = data.get("name", "").strip()[:20] or "Player"
    score = sum(1 for q, a in zip(QUESTIONS, data.get("answers", [])) if q["answer"] == a)
    run_sql("INSERT INTO scores (name, score) VALUES (?, ?)", (name, score))
    top = run_sql("SELECT name, score FROM scores ORDER BY score DESC, id LIMIT 5")
    return jsonify({"score": score, "total": len(QUESTIONS), "top": top})


if __name__ == "__main__":
    app.run(debug=True)
