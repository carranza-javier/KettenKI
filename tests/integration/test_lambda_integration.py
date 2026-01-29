"""
Integration tests for KettenKI Lambda (real Bedrock calls)
Uses all inputs from dataset/all_inputs.json.
Does not handle CSV/JSON: reporting is done in conftest.py
"""

import os
import json
import time
import pytest

from aws_lambda.process_event.lambda_function import lambda_handler, CONFIDENCE_THRESHOLD
from aws_lambda.process_event.logging_config import logger

# =========================
# CONFIGURATION
# =========================
REQUIRED_KEYS = ["event_id", "event_type", "timestamp"]
DATASET_FILE = os.path.join(os.path.dirname(__file__), "../../dataset/inputs/all_inputs.json")

# =========================
# HELPERS
# =========================
def load_dataset(file_path: str) -> list:
    """Load dataset JSON from file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset JSON not found: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def validate_event(event_json: dict, required_keys: list) -> list:
    """Return list of missing required keys."""
    return [key for key in required_keys if key not in event_json]

# =========================
# LOAD DATASET
# =========================
dataset = load_dataset(DATASET_FILE)

# =========================
# PARAMETRIZED TEST
# =========================
@pytest.mark.parametrize("input_case", dataset)
def test_lambda_integration(input_case, request):
    """
    Calls lambda_handler with real Bedrock responses.
    Validates status code, required keys, confidence_score, and low_confidence_flag.
    Stores results on request.node for conftest hook.
    """
    input_text = input_case.get("input_text", "")
    event_input = {"body": json.dumps({"input_text": input_text})}

    start_time = time.time()
    response = lambda_handler(event_input)
    elapsed_ms = int((time.time() - start_time) * 1000)

    body = json.loads(response.get("body", "{}"))
    event_json = body.get("event", {})

    # Save structured result for conftest hook
    request.node._integration_result = {
        "input_text": input_text,
        "expected_event_type": input_case.get("event_type", "Unknown"),
        "returned_event_type": event_json.get("event_type"),
        "status_code": response.get("statusCode"),
        "confidence_score": event_json.get("confidence_score"),
        "low_confidence_flag": body.get("low_confidence_flag"),
        "elapsed_ms": elapsed_ms
    }

    # ==== Assertions ====
    assert response.get("statusCode") == 200
    missing_keys = validate_event(event_json, REQUIRED_KEYS)
    assert not missing_keys, f"Missing keys: {missing_keys}"

    conf_score = event_json.get("confidence_score")
    assert 0 <= conf_score <= 1
    assert body.get("low_confidence_flag") == (conf_score < CONFIDENCE_THRESHOLD)

    logger.info("✅ Passed | %s | type=%s | conf=%.2f | low_flag=%s | %dms",
                input_text,
                event_json.get("event_type"),
                conf_score,
                body.get("low_confidence_flag"),
                elapsed_ms)
