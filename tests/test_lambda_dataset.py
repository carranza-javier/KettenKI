# tests/test_lambda_dataset.py

import json
import requests
import csv
import time
from pathlib import Path

# ----------------------------
# CONFIGURATION
# ----------------------------
LAMBDA_ENDPOINT = "https://qt47i24c0b.execute-api.eu-central-1.amazonaws.com/process-event"
INPUT_JSON = Path("../dataset/inputs/all_inputs.json")
RESULTS_JSON = Path("./results/results.json")
RESULTS_CSV = Path("./results/results.csv")
CONFIDENCE_THRESHOLD = 0.7  # Threshold to flag low-confidence results

# Ensure results folder exists
RESULTS_JSON.parent.mkdir(parents=True, exist_ok=True)

# ----------------------------
# LOAD INPUTS
# ----------------------------
with INPUT_JSON.open("r", encoding="utf-8") as f:
    inputs = json.load(f)

print(f"Loaded {len(inputs)} inputs from {INPUT_JSON}")

# ----------------------------
# PROCESS EACH INPUT
# ----------------------------
all_results = []
start_time = time.time()

for idx, item in enumerate(inputs, start=1):
    input_id = item.get("event_id")
    input_text = item.get("input_text")
    expected_type = item.get("event_type")

    payload = {
        "input_text": input_text,
        "event_id": input_id
    }

    try:
        response = requests.post(LAMBDA_ENDPOINT, json=payload, timeout=15)
        response.raise_for_status()
        result = response.json()
        result["expected_event_type"] = expected_type  # Store expected type for comparison

        # Store expected type and original input
        result["expected_event_type"] = expected_type
        result["input_text"] = input_text

        # Compute low confidence flag
        event_data = result.get("event", {})
        conf_score = event_data.get("confidence_score")
        conf_score_fmt = f"{conf_score:.2f}" if conf_score is not None else "N/A"
        result["low_confidence_flag"] = (conf_score if conf_score is not None else 0.0) < CONFIDENCE_THRESHOLD

        all_results.append(result)

        print(f"[{idx}/{len(inputs)}] Processed input_id {input_id} - confidence {conf_score_fmt}")

    except requests.exceptions.RequestException as e:
        print(f"[{idx}/{len(inputs)}] ERROR processing input_id {input_id}: {e}")
        all_results.append({
            "event_id": input_id,
            "input_text": input_text,
            "expected_event_type": expected_type,
            "error": str(e),
            "low_confidence_flag": True
        })

end_time = time.time()
print(f"Processed {len(inputs)} inputs in {end_time - start_time:.2f} seconds.")

# ----------------------------
# SAVE RESULTS AS JSON
# ----------------------------
with RESULTS_JSON.open("w", encoding="utf-8") as f:
    json.dump(all_results, f, ensure_ascii=False, indent=2)

print(f"Results saved to {RESULTS_JSON}")

# ----------------------------
# SAVE SUMMARY AS CSV
# ----------------------------
csv_fields = [
    "event_id",
    "input_text",
    "expected_event_type",
    "event_type",
    "urgency",
    "confidence_score",
    "low_confidence_flag",
    "error"
]

with RESULTS_CSV.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=csv_fields)
    writer.writeheader()
    for res in all_results:
        event_data = res.get("event", {})  # <--- aquí accedemos al dict 'event'
        writer.writerow({
            "event_id": event_data.get("event_id"),
            "input_text": res.get("input_text"),
            "expected_event_type": res.get("expected_event_type"),
            "event_type": event_data.get("event_type"),
            "urgency": event_data.get("urgency"),
            "confidence_score": event_data.get("confidence_score"),
            "low_confidence_flag": res.get("low_confidence_flag"),
            "error": res.get("error", "")
        })


print(f"CSV summary saved to {RESULTS_CSV}")

# ----------------------------
# GENERATE METRICS
# ----------------------------
total = len(all_results)
low_confidence = sum(1 for r in all_results if r.get("low_confidence_flag"))
errors = sum(1 for r in all_results if r.get("error"))

event_type_distribution = {}
for r in all_results:
    etype = r.get("event_type", "UNKNOWN")
    event_type_distribution[etype] = event_type_distribution.get(etype, 0) + 1

avg_confidence = sum(r.get("confidence_score", 0.0) for r in all_results) / total

print("\n=== SUMMARY METRICS ===")
print(f"Total inputs processed: {total}")
print(f"Low-confidence results: {low_confidence}")
print(f"Errors: {errors}")
print(f"Average confidence_score: {avg_confidence:.2f}")
print("Event type distribution:")
for etype, count in event_type_distribution.items():
    print(f"  {etype}: {count}")
