# API Weather Fetcher

A small Python CLI that pulls hourly weather data from the free
[Open-Meteo API](https://open-meteo.com/) and saves it as CSV.

## Features
- Query parameters via `requests`
- Timeouts and retries with exponential backoff
- Clean error handling with `raise_for_status`
- CSV export plus a quick summary of the results

## Usage
bash
pip install -r requirements.txt
python fetch_weather.py --lat 48.85 --lon 2.35 --out paris.csv
```

Example output:

Saved 24 rows to paris.csv
Min: 8.1°C | Max: 14.3°C | Avg: 11.2°C


## Ideas for next steps
- Add multiple cities in one run
- Plot the data with matplotlib
- Cache responses to avoid repeat calls