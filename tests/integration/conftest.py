# conftest.py
import os
import json
import csv
import pytest
from datetime import datetime

# =========================
# RESULTS CONFIGURATION
# =========================
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "../../results/integration")
os.makedirs(RESULTS_DIR, exist_ok=True)

# =========================
# HOOK: capture each test result
# =========================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook executed after each phase of a test."""
    outcome = yield
    report = outcome.get_result()

    # Save only in the 'call' phase
    if report.when == "call":
        # Initialize the results list if it does not exist
        if not hasattr(item.session, "_integration_results"):
            item.session._integration_results = []

        # Start with the integration result if it exists
        result_data = getattr(item, "_integration_result", {}).copy()

        # Add nodeid and outcome for traceability
        result_data["nodeid"] = item.nodeid
        result_data["outcome"] = report.outcome  # "passed", "failed", or "skipped"

        # Append to session results
        item.session._integration_results.append(result_data)

# =========================
# HOOK: at the end of the session, generate JSON and CSV
# =========================
def pytest_sessionfinish(session, exitstatus):
    """At the end of the session, write all results to JSON and CSV."""
    results = getattr(session, "_integration_results", [])

    if not results:
        print("⚠️ No integration results found")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_file = os.path.join(RESULTS_DIR, f"integration_results_{timestamp}.json")
    csv_file = os.path.join(RESULTS_DIR, f"integration_results_{timestamp}.csv")

    # Write JSON
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Write CSV
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        if results:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            for row in results:
                writer.writerow(row)

    print(f"✅ Results saved to JSON: {json_file}")
    print(f"✅ Results saved to CSV:  {csv_file}")
