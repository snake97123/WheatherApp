import argparse

from forecast import get_weather
from geocoding import get_coordinates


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


if __name__ == "__main__":
    main()
