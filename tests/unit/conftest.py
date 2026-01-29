# conftest.py
import os
import csv
import json
import pytest
from datetime import datetime

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "../../results/unit")
os.makedirs(RESULTS_DIR, exist_ok=True)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture each unit test result"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        # Initialize session list
        if not hasattr(item.session, "_unit_results"):
            item.session._unit_results = []

        # Start with the test result dict if exists
        unit_result = getattr(item, "_unit_result", {}).copy()
        # Add nodeid, outcome, duration, and longrepr if failed
        unit_result.update({
            "nodeid": item.nodeid,
            "outcome": report.outcome,
            "duration_s": round(report.duration, 4),
            "longrepr": str(report.longrepr) if report.failed else ""
        })
        item.session._unit_results.append(unit_result)

def pytest_sessionfinish(session, exitstatus):
    """At the end of the session, write all unit results to JSON and CSV"""
    results = getattr(session, "_unit_results", [])

    if not results:
        print("⚠️ No unit test results found")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_file = os.path.join(RESULTS_DIR, f"unit_test_results_{timestamp}.json")
    csv_file = os.path.join(RESULTS_DIR, f"unit_test_results_{timestamp}.csv")

    # JSON
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    # CSV
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        if results:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)

    print(f"✅ Unit test results saved to JSON: {json_file}")
    print(f"✅ Unit test results saved to CSV:  {csv_file}")
