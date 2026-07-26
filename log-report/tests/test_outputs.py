import json
from pathlib import Path

def test_report_exists():
    """Success criterion 1: create /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"

def test_report_shape():
    """Success criterion 2: write valid JSON with the required fields."""
    data = json.loads(Path("/app/report.json").read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data) == {"total_requests", "unique_ips", "top_path"}, "unexpected report keys"

def test_report_values():
    """Success criterion 3: summarize the access log correctly."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }, "report values do not match the access log"
