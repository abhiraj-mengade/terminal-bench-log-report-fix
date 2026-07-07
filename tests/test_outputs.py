import json
import re
from collections import Counter
from pathlib import Path

ACCESS_LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "criterion 1: /app/report.json was not created"
    with REPORT_PATH.open() as f:
        return json.load(f)


def expected_values():
    total = 0
    ips = set()
    paths = Counter()

    for line in ACCESS_LOG_PATH.read_text().splitlines():
        if not line.strip():
            continue
        total += 1
        ips.add(line.split()[0])
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_schema_matches_instruction():
    """Verifies criterion 1: /app/report.json exists and is a JSON object with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Verifies criterion 2: total_requests is an integer equal to the number of non-empty access-log lines."""
    report = load_report()
    assert isinstance(report["total_requests"], int)
    assert report["total_requests"] == expected_values()["total_requests"]


def test_unique_ips():
    """Verifies criterion 3: unique_ips is an integer equal to the number of distinct client IP addresses."""
    report = load_report()
    assert isinstance(report["unique_ips"], int)
    assert report["unique_ips"] == expected_values()["unique_ips"]


def test_top_path():
    """Verifies criterion 4: top_path is a string equal to the most frequently requested path."""
    report = load_report()
    assert isinstance(report["top_path"], str)
    assert report["top_path"] == expected_values()["top_path"]
