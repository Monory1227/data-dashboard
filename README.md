# Data Dashboard

A Flask dashboard showing Lewisville weather history and SPY daily closing prices.

![Dashboard screenshot](screenshot.png)

## How it works
- `weather.py` and `market.py` fetch data from OpenWeatherMap and Alpha Vantage
- Readings are stored in SQLite
- `app.py` reads them and Chart.js draws the charts

## Run it
```
pip install -r requirements.txt
$env:OPENWEATHER_API_KEY = "your-key"
$env:ALPHAVANTAGE_API_KEY = "your-key"
python weather.py
python market.py
python app.py
```
Then open http://127.0.0.1:5000