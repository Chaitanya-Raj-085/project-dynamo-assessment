from pathlib import Path
import json


def test_report_exists():
    """The agent produced /app/report.json."""
    assert Path("/app/report.json").exists()


def test_report_schema():
    """report.json contains the required keys."""
    data = json.loads(Path("/app/report.json").read_text())

    assert set(data.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values():
    """report.json contains the correct summary values."""
    data = json.loads(Path("/app/report.json").read_text())

    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"