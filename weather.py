import argparse

import requests


def main() -> None:
    parser = argparse.ArgumentParser()
    # ヘルプと引数不足のエラーで、入力欄を「都市名」と表示する。
    parser.add_argument("city", metavar="都市名")
    args = parser.parse_args()
    city = args.city

    coordinates = get_coordinates(city)

    if not coordinates:
        print(f"City not found: {city}")
        return

    latitude, longitude = coordinates
    weather = get_weather(latitude, longitude)
    print(
        f"{city}: {weather['temperature_2m']} °C, "
        f"weather code {weather['weather_code']}, "
        f"wind {weather['wind_speed_10m']} km/h"
    )


def get_coordinates(city: str) -> tuple[float, float] | None:
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {"name": city, "count": 1}

    response = requests.get(url, params=params, timeout=5)
    # HTTPエラーの検出・例外の発生
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]

    return latitude, longitude


def get_weather(latitude: float, longitude: float) -> dict[str, str | int | float]:
    """緯度・経度に対応する現在の天気情報を取得する。"""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,weather_code,wind_speed_10m",
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
    }

    response = requests.get(url, params=params, timeout=5)
    response.raise_for_status()

    return response.json()["current"]


if __name__ == "__main__":
    main()
