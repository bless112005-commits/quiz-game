# Tech Quiz

A small quiz game with a saved leaderboard.

**Built with:** HTML, CSS, JavaScript, Python (Flask) and SQL (SQLite)

## Run it
    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000

## How it works
JavaScript asks Flask for the questions, then sends your answers back.
Python checks them, saves the score with SQL and returns the top 5.
