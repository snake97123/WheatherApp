import argparse
import requests

def main() -> None:
    parser = argparse.ArgumentParser()
    # ヘルプと引数不足のエラーで、入力欄を「都市名」と表示する。
    parser.add_argument("city", metavar="都市名")
    args = parser.parse_args()
    city = args.city

    coordinates = get_coordinates(city)


def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1
    }

    response = requests.get(url, params=params, timeout=5)
    # HTTPエラーの検出・例外の発生
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]

    return latitude, longitude

if __name__ == "__main__":
    main()