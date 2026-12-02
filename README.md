# ai-py

An AI engineering practice log with Python projects.

## Daily log

| Day | Date | What I built |
| --- | --- | --- |
| 1 | 2026-12-02 | Built a typed Python CLI that fetches current weather from Open-Meteo, validates the JSON response, and converts it into dataclasses. Added error handling for invalid coordinates, timeouts, HTTP failures, and malformed responses. |

Add a row after each day with the date and a short note about what you built or learned.

## Run the weather script

Use Python 3.10 or later. The script uses the standard library and the public [Open-Meteo Forecast API](https://open-meteo.com/en/docs).

```sh
python3 weather.py 6.9271 79.8612
```

Pass latitude followed by longitude. The script prints the forecast grid location, timestamp in UTC, temperature in °C, and wind speed in km/h. Errors go to stderr. The script exits with status 2 for invalid arguments and status 1 for request or response failures.
