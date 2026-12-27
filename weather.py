import os
import sqlite3
from datetime import datetime
import requests

response = requests.get(
    "https://api.openweathermap.org/data/2.5/weather",
    params={
        "q": "Lewisville,TX,US",
        "units": "imperial",
        "appid": os.environ["OPENWEATHER_API_KEY"],
    },
    timeout=10,
)
response.raise_for_status()
data = response.json()

print(f"{data['name']}: {data['main']['temp']}°F, {data['weather'][0]['description']}")


db = sqlite3.connect("dashboard.db")
db.execute("""
    CREATE TABLE IF NOT EXISTS weather (
        time TEXT,
        temp REAL,
        description TEXT
    )
""")
db.execute("INSERT INTO weather (time, temp, description) VALUES (?, ?, ?)",
    (datetime.now().isoformat(timespec="seconds"),
     data["main"]["temp"],
     data["weather"][0]["description"]))

db.commit()

for row in db.execute("SELECT * FROM weather ORDER BY time DESC LIMIT 5"):
    print(row)