"""Fetch hourly weather from the Open-Meteo API and save it as CSV."""
import argparse
import csv
import sys
import time

import requests

URL = "https://api.open-meteo.com/v1/forecast"


def fetch_forecast(lat, lon, retries=3, timeout=10):
    """Call the API with a timeout and exponential backoff on failure."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,precipitation",
        "forecast_days": 1,
    }
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(URL, params=params, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Attempt {attempt}/{retries} failed: {e}", file=sys.stderr)
            if attempt == retries:
                raise
            time.sleep(2 ** attempt)


def to_rows(data):
    hourly = data["hourly"]
    return list(zip(hourly["time"], hourly["temperature_2m"], hourly["precipitation"]))


def save_csv(rows, path):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time", "temperature_c", "precipitation_mm"])
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description="Fetch hourly weather data.")
    parser.add_argument("--lat", type=float, default=51.51, help="Latitude")
    parser.add_argument("--lon", type=float, default=-0.13, help="Longitude")
    parser.add_argument("--out", default="weather.csv", help="Output CSV path")
    args = parser.parse_args()

    data = fetch_forecast(args.lat, args.lon)
    rows = to_rows(data)
    save_csv(rows, args.out)

    temps = [r[1] for r in rows]
    print(f"Saved {len(rows)} rows to {args.out}")
    print(f"Min: {min(temps)}°C | Max: {max(temps)}°C | Avg: {sum(temps)/len(temps):.1f}°C")


if __name__ == "__main__":
    main()