
import os
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

DB_PATH = Path(__file__).parent / "dashboard.db"


def get_weather(db, now):
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={"q": "Lewisville,TX,US", "units": "imperial",
                "appid": os.environ["OPENWEATHER_API_KEY"]},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()
    db.execute("INSERT INTO weather VALUES (?, ?, ?)",
               (now.strftime("%Y-%m-%dT%H:%M:%S"), data["main"]["temp"],
                data["weather"][0]["description"]))


def get_market(db, now):
    response = requests.get(
        "https://www.alphavantage.co/query",
        params={"function": "TIME_SERIES_DAILY", "symbol": "SPY",
                "apikey": os.environ["ALPHAVANTAGE_API_KEY"]},
        timeout=10,
    )
    response.raise_for_status()
    for date, values in response.json()["Time Series (Daily)"].items():
        db.execute("INSERT OR REPLACE INTO prices VALUES (?, ?)",
                   (date, float(values["4. close"])))


def refresh():
    """Fetch new data only if the last try is old enough."""
    now = datetime.now(ZoneInfo("America/Chicago")).replace(tzinfo=None)
    db = sqlite3.connect(DB_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS weather (time TEXT, temp REAL, description TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS prices (date TEXT PRIMARY KEY, close REAL)")
    db.execute("CREATE TABLE IF NOT EXISTS fetches (name TEXT PRIMARY KEY, time TEXT)")

    for name, fetch, wait in [("weather", get_weather, timedelta(hours=1)),
                              ("market", get_market, timedelta(hours=12))]:
        last = db.execute("SELECT time FROM fetches WHERE name = ?", (name,)).fetchone()
        if last and now - datetime.fromisoformat(last[0]) < wait:
            continue
        # Record the try first, so a failing site isn't asked on every visit
        db.execute("INSERT OR REPLACE INTO fetches VALUES (?, ?)", (name, now.isoformat()))
        db.commit()
        try:
            fetch(db, now)
            db.commit()
        except Exception as error:
            # Print only the error type: the full message can contain your key
            print(f"{name} fetch failed: {type(error).__name__}")

    db.close()