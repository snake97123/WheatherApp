import requests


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
