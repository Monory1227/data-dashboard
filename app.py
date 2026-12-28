import sqlite3
from flask import Flask, render_template

app = Flask(__name__)

PAGE = """
<style>
  body { font-family: sans-serif; background: #f3f4f6; }
  main { max-width: 700px; margin: 40px auto; }
  .cards { display: flex; gap: 12px; margin-bottom: 12px; }
  .card { flex: 1; background: white; border-radius: 8px; padding: 16px; }
  .value { font-size: 1.6rem; font-weight: bold; }
</style>
<main>
  <h1>Lewisville Weather</h1>
  <div class="cards">
    <div class="card">Now<div class="value">{{ temps[-1] }}°F</div></div>
    <div class="card">High<div class="value">{{ high }}°F</div></div>
    <div class="card">Low<div class="value">{{ low }}°F</div></div>
    <div class="card">Average<div class="value">{{ average }}°F</div></div>
  </div>
  <div class="card"><canvas id="chart"></canvas></div>
</main>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script>
  new Chart(document.getElementById("chart"), {
    type: "line",
    data: {
      labels: {{ times | tojson }},
      datasets: [{ label: "Temperature (°F)", data: {{ temps | tojson }} }]
    }
  });
</script>
"""

@app.route("/")
def home():
    db = sqlite3.connect("dashboard.db")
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