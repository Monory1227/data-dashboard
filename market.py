import os
import sqlite3  
import requests 

response = requests.get(
    "https://www.alphavantage.co/query",
    params={
        "function": "TIME_SERIES_DAILY",
        "symbol": "SPY",
        "apikey": os.environ["ALPHAVANTAGE_API_KEY"],
    },
    timeout=10,
)

response.raise_for_status() 
data = response.json() 

if "Time Series (Daily)" not in data:
    raise SystemExit(data)

db = sqlite3.connect("dashboard.db")
db.execute("CREATE TABLE IF NOT EXISTS prices (date TEXT PRIMARY KEY, close REAL)")
for dat, values in data["Time Series (Daily)"].items():
    db.execute(
        "INSERT OR REPLACE INTO prices (date, close) VALUES (?, ?)",
        (dat, values["4. close"]),
    )
db.commit()

for row in db.execute("SELECT * FROM prices ORDER BY date DESC LIMIT 5"):
    print(row)
db.close()