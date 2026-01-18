# tests/test_lambda_dataset_validation.py

import os
import json
import pandas as pd
from tqdm import tqdm

# ---------------------------
# Configuration
# ---------------------------
REFERENCE_DIR = "../dataset/references/"  # reference JSONs
OUTPUT_DIR = "./results/"                 # Lambda outputs
METRICS_CSV = "./results/validation_metrics.csv"

# ---------------------------
# Helper function to compare outputs
# ---------------------------
def compare_json(reference, output):
    """
    Compare key fields between reference and Lambda output.
    Returns a dict with comparison results.
    """
    result = {}
    
    # Event type match
    result["event_type_match"] = reference.get("event_type") == output.get("event_type")
    
    # Confidence score
    result["confidence_score_ref"] = reference.get("confidence_score", 0.0)
    result["confidence_score_out"] = output.get("confidence_score", 0.0)
    
    # Match percentage of keys present in reference
    keys_to_check = ["event_type", "urgency", "locations", "affected_goods", "risk_score"]
    matches = sum(reference.get(k) == output.get(k) for k in keys_to_check)
    result["keys_match_percent"] = matches / len(keys_to_check) * 100
    
    return result

# ---------------------------
# Iterate over all results and compare
# ---------------------------
all_metrics = []

for output_file in tqdm(os.listdir(OUTPUT_DIR), desc="Validating outputs"):
    if not output_file.endswith(".json"):
        continue
    
    # Load Lambda output
    output_path = os.path.join(OUTPUT_DIR, output_file)
    with open(output_path, "r", encoding="utf-8") as f:
        output_data = json.load(f)
    
    # Determine corresponding reference file
    reference_file = os.path.join(REFERENCE_DIR, "_".join(output_file.split("_")[1:]))
    if not os.path.exists(reference_file):
        print(f"Reference not found for {output_file}")
        continue
    
    with open(reference_file, "r", encoding="utf-8") as f:
        reference_data = json.load(f)
    
    # Compare output with reference
    metrics = compare_json(reference_data, output_data)
    metrics["file"] = output_file
    metrics["event_type_ref"] = reference_data.get("event_type")
    metrics["event_type_out"] = output_data.get("event_type")
    
    all_metrics.append(metrics)

# ---------------------------
# Save metrics to CSV
# ---------------------------
df_metrics = pd.DataFrame(all_metrics)
df_metrics.to_csv(METRICS_CSV, index=False)
print(f"Validation metrics saved to {METRICS_CSV}")

# ---------------------------
# Summary statistics
# ---------------------------
if not df_metrics.empty:
    print("\n=== Summary ===")
    print(f"Total outputs validated: {len(df_metrics)}")
    print(f"Event type match rate: {df_metrics['event_type_match'].mean()*100:.2f}%")
    print(f"Average confidence score (output): {df_metrics['confidence_score_out'].mean():.2f}")
    print(f"Average keys match percent: {df_metrics['keys_match_percent'].mean():.2f}%")
