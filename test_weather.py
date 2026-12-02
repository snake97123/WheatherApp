import subprocess
import sys
from pathlib import Path


def test_prints_city() -> None:
    script = Path(__file__).with_name("weather.py")
    result = subprocess.run(
        [sys.executable, str(script), "Tokyo"],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert result.stdout == "Tokyo\n"


def test_reports_missing_city() -> None:
    script = Path(__file__).with_name("weather.py")
    result = subprocess.run(
        [sys.executable, str(script)], 
        check=False, 
        capture_output=True, 
        text=True
    )

    assert result.returncode == 2
    assert result.stdout == ""
    assert "都市名" in result.stderr
