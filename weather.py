"""Fetch current temperature and wind speed from Open-Meteo."""

import argparse
import json
import math
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT_SECONDS = 10


class WeatherError(Exception):
    """The API request failed or the response was unusable."""


@dataclass(frozen=True)
class CurrentWeather:
    time: datetime
    temperature_c: float
    wind_speed_kmh: float


@dataclass(frozen=True)
class Forecast:
    latitude: float
    longitude: float
    current: CurrentWeather


def read_number(fields: Mapping[str, object], key: str) -> float:
    value = fields.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise WeatherError(f"Expected a number for {key}.")
    try:
        number = float(value)
    except OverflowError as exc:
        raise WeatherError(f"Number out of range for {key}.") from exc
    if not math.isfinite(number):
        raise WeatherError(f"Expected a finite number for {key}.")
    return number


def parse_forecast(payload: object) -> Forecast:
    if not isinstance(payload, dict):
        raise WeatherError("Expected a JSON object.")
    current = payload.get("current")
    if not isinstance(current, dict):
        raise WeatherError("Expected a current weather object.")
    raw_time = current.get("time")
    if not isinstance(raw_time, str):
        raise WeatherError("Expected a timestamp in current.time.")
    try:
        observed_at = datetime.fromisoformat(raw_time)
    except ValueError as exc:
        raise WeatherError("Invalid timestamp in current.time.") from exc

    return Forecast(
        latitude=read_number(payload, "latitude"),
        longitude=read_number(payload, "longitude"),
        current=CurrentWeather(
            time=observed_at,
            temperature_c=read_number(current, "temperature_2m"),
            wind_speed_kmh=read_number(current, "wind_speed_10m"),
        ),
    )


def fetch_forecast(latitude: float, longitude: float) -> Forecast:
    query = urlencode({
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "timezone": "GMT",
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
    })
    request = Request(f"{API_URL}?{query}", headers={"Accept": "application/json"})
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            payload: object = json.load(response)
    except HTTPError as exc:
        exc.close()
        raise WeatherError(f"Open-Meteo returned HTTP {exc.code}.") from exc
    except TimeoutError as exc:
        raise WeatherError("The Open-Meteo request timed out.") from exc
    except URLError as exc:
        if isinstance(exc.reason, TimeoutError):
            raise WeatherError("The Open-Meteo request timed out.") from exc
        raise WeatherError(f"Could not reach Open-Meteo ({exc.reason}).") from exc
    except (OSError, EOFError) as exc:
        raise WeatherError(f"Could not read the Open-Meteo response ({exc}).") from exc
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise WeatherError("Open-Meteo returned invalid JSON.") from exc
    return parse_forecast(payload)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("latitude", type=float, help="Latitude in degrees")
    parser.add_argument("longitude", type=float, help="Longitude in degrees")
    args = parser.parse_args(argv)
    if not -90 <= args.latitude <= 90:
        parser.error("latitude must be between -90 and 90")
    if not -180 <= args.longitude <= 180:
        parser.error("longitude must be between -180 and 180")

    try:
        forecast = fetch_forecast(args.latitude, args.longitude)
    except WeatherError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    current = forecast.current
    print(f"Weather near {forecast.latitude:.2f}, {forecast.longitude:.2f}")
    print(f"Time: {current.time:%Y-%m-%d %H:%M} UTC")
    print(f"Temperature: {current.temperature_c:g} °C")
    print(f"Wind speed: {current.wind_speed_kmh:g} km/h")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
