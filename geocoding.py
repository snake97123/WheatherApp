import requests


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
