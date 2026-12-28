import sqlite3
from flask import Flask, render_template
from collect import DB_PATH, refresh

app = Flask(__name__)

@app.route("/")
def home():
    refresh()
    db = sqlite3.connect(DB_PATH)
    rows = db.execute("SELECT time, temp FROM weather ORDER BY time").fetchall()
    high, low, average = db.execute(
        "SELECT MAX(temp), MIN(temp), ROUND(AVG(temp), 2) FROM weather"
    ).fetchone()
    prices = db.execute("SELECT date, close FROM prices ORDER BY date").fetchall()
    db.close()

    times = [row[0][5:16].replace("T", " ") for row in rows]
    temps = [row[1] for row in rows]
    return render_template("index.html", times=times, temps=temps,
                           high=high, low=low, average=average,
                           dates=[row[0] for row in prices],
                           closes=[row[1] for row in prices])

if __name__ == "__main__":
    app.run(debug=True)