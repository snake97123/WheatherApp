import subprocess
import sys
from collections.abc import Callable
from functools import partial
from pathlib import Path
from unittest.mock import Mock

import pytest
import requests

from weather import get_coordinates, get_weather, main


def test_get_coordinates_returns_first_result(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    response = Mock(spec=requests.Response)
    response.json.return_value = {
        "results": [
            {"latitude": 35.6895, "longitude": 139.6917},
            {"latitude": 36.0, "longitude": 140.0},
        ]
    }
    get = Mock(return_value=response)
    monkeypatch.setattr("weather.requests.get", get)

    assert get_coordinates("Tokyo") == (35.6895, 139.6917)
    get.assert_called_once_with(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": "Tokyo", "count": 1},
        timeout=5,
    )


@pytest.mark.parametrize(
    "payload", [{"results": []}, {}], ids=["empty-results", "missing-results"]
)
def test_get_coordinates_returns_none_without_results(
    monkeypatch: pytest.MonkeyPatch,
    payload: dict[str, list[dict[str, float]]],
) -> None:
    response = Mock(spec=requests.Response)
    response.json.return_value = payload
    monkeypatch.setattr("weather.requests.get", Mock(return_value=response))

    assert get_coordinates("Unknown city") is None


def test_get_weather_returns_current_conditions(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    current = {"temperature_2m": 20.5, "weather_code": 0, "wind_speed_10m": 8.0}
    response = Mock(spec=requests.Response)
    response.json.return_value = {"current": current}
    get = Mock(return_value=response)
    monkeypatch.setattr("weather.requests.get", get)

    assert get_weather(35.6895, 139.6917) == current
    get.assert_called_once_with(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": 35.6895,
            "longitude": 139.6917,
            "current": "temperature_2m,weather_code,wind_speed_10m",
            "temperature_unit": "celsius",
            "wind_speed_unit": "kmh",
        },
        timeout=5,
    )


@pytest.fixture(params=["coordinates", "weather"])
def fetch(request: pytest.FixtureRequest) -> Callable[[], object]:
    if request.param == "coordinates":
        return partial(get_coordinates, "Tokyo")
    return partial(get_weather, 35.6895, 139.6917)


def test_propagates_http_error(
    monkeypatch: pytest.MonkeyPatch, fetch: Callable[[], object]
) -> None:
    response = Mock(spec=requests.Response)
    response.raise_for_status.side_effect = requests.HTTPError()
    monkeypatch.setattr("weather.requests.get", Mock(return_value=response))

    with pytest.raises(requests.HTTPError):
        fetch()

    response.json.assert_not_called()


def test_propagates_timeout(
    monkeypatch: pytest.MonkeyPatch, fetch: Callable[[], object]
) -> None:
    monkeypatch.setattr("weather.requests.get", Mock(side_effect=requests.Timeout))

    with pytest.raises(requests.Timeout):
        fetch()


def test_prints_current_weather(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    coordinates = (35.6895, 139.6917)
    lookup = Mock(return_value=coordinates)
    forecast = Mock(
        return_value={"temperature_2m": 20.5, "weather_code": 0, "wind_speed_10m": 8.0}
    )
    monkeypatch.setattr(sys, "argv", ["weather.py", "Tokyo"])
    monkeypatch.setattr("weather.get_coordinates", lookup)
    monkeypatch.setattr("weather.get_weather", forecast)

    main()

    lookup.assert_called_once_with("Tokyo")
    forecast.assert_called_once_with(*coordinates)
    assert capsys.readouterr().out == "Tokyo: 20.5 °C, weather code 0, wind 8.0 km/h\n"


def test_reports_missing_city() -> None:
    script = Path(__file__).with_name("weather.py")
    result = subprocess.run(
        [sys.executable, str(script)],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 2
    assert result.stdout == ""
    assert "都市名" in result.stderr
