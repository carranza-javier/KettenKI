"""
Unit tests for KettenKI Lambda (100% local, no AWS calls)
Validates realistic input_text, event structure, confidence score,
low_confidence_flag, and correct event types.
Follows SOLID principles: helpers separated, dependency patching, and clear tests.
"""

import json
import pytest
from unittest.mock import patch

from aws_lambda.process_event.lambda_function import lambda_handler, CONFIDENCE_THRESHOLD
from aws_lambda.process_event.logging_config import logger
from aws_lambda.process_event.bedrock_client import BedrockClient

# =========================
# CONFIGURATION
# =========================
REQUIRED_KEYS = ["event_id", "event_type", "timestamp"]

# Realistic test cases covering all four event types
REALISTIC_TEST_CASES = [
    {
        "input_text": "Shipment of 500 winter jackets to Berlin delayed 3 days due to customs inspection.",
        "expected_event_type": "LogisticsDisruption",
        "mock_confidence": 0.9
    },
    {
        "input_text": "Supplier in Turkey reports factory fire; 30% of yoga mats will be delayed.",
        "expected_event_type": "SupplierIncident",
        "mock_confidence": 0.85
    },
    {
        "input_text": "Shipment needs rerouting ASAP, not sure where",
        "expected_event_type": "Rerouting",
        "mock_confidence": 0.8
    },
    {
        "input_text": "VIP client requests same-day shipment of 50 laptops for executive meeting.",
        "expected_event_type": "UrgentOrder",
        "mock_confidence": 0.65
    }
]

# =========================
# HELPERS
# =========================
def validate_event(event_json: dict, required_keys: list) -> list:
    """Return list of missing required keys."""
    return [key for key in required_keys if key not in event_json]

def build_mock_response(input_case: dict) -> str:
    """
    Return a JSON string simulating Bedrock response.
    Confidence score can be customized for testing low_confidence_flag.
    """
    response_dict = {
        "event_id": "mock-id-123",
        "event_type": input_case["expected_event_type"],
        "affected_goods": [],
        "locations": [],
        "urgency": "Medium",
        "risk_score": 50,
        "estimated_business_impact": "Medium",
        "recommended_actions": [],
        "confidence_score": input_case["mock_confidence"],
        "summary": input_case["input_text"],
        "additional_notes": "",
        "timestamp": "2026-01-26T00:00:00Z"
    }
    return json.dumps(response_dict)

# =========================
# UNIT TESTS
# =========================
@pytest.mark.parametrize("test_case", REALISTIC_TEST_CASES)
def test_lambda_handler_structure_and_event_type(test_case, request):
    """
    Test that lambda_handler produces correct structure and correct event_type.
    Also stores results in request.node._unit_result for reporting.
    """
    with patch.object(BedrockClient, "call_model", side_effect=lambda *a, **kw: build_mock_response(test_case)):
        event_input = {"body": json.dumps({"input_text": test_case["input_text"]})}
        response = lambda_handler(event_input)
        body = json.loads(response["body"])
        event_json = body.get("event", {})

        # Store result for reporting
        request.node._unit_result = {
            "input_text": test_case["input_text"],
            "expected_event_type": test_case["expected_event_type"],
            "returned_event_type": event_json.get("event_type"),
            "status_code": response.get("statusCode"),
            "confidence_score": event_json.get("confidence_score"),
            "low_confidence_flag": body.get("low_confidence_flag")
        }

        # ==== Assertions ====
        assert response.get("statusCode") == 200
        missing = validate_event(event_json, REQUIRED_KEYS)
        assert not missing, f"Missing keys in event: {missing}"

        assert event_json.get("event_type") == test_case["expected_event_type"], \
            f"Event type mismatch. Expected {test_case['expected_event_type']}"

        conf_score = event_json.get("confidence_score")
        assert isinstance(conf_score, float)
        assert 0 <= conf_score <= 1

        low_conf_flag = body.get("low_confidence_flag")
        expected_flag = conf_score < CONFIDENCE_THRESHOLD
        assert low_conf_flag == expected_flag, f"Low confidence flag mismatch for score {conf_score}"

        # Log info
        logger.info("✅ Test passed for input: %s | EventType: %s | Confidence: %.2f | LowFlag: %s",
                    test_case["input_text"],
                    test_case["expected_event_type"],
                    conf_score,
                    low_conf_flag)

# =========================
# LOW CONFIDENCE FLAG EDGE TESTS
# =========================
@pytest.mark.parametrize("conf_score,expected_flag", [
    (0.95, False),
    (0.7, False),
    (0.69, True),
    (0.0, True)
])
def test_low_confidence_flag_edges(conf_score, expected_flag, request):
    """Verify low_confidence_flag correctly handles boundary values."""
    mock_case = {
        "input_text": "Dummy input for edge test",
        "expected_event_type": "LogisticsDisruption",
        "mock_confidence": conf_score
    }
    with patch.object(BedrockClient, "call_model", side_effect=lambda *a, **kw: build_mock_response(mock_case)):
        event_input = {"body": json.dumps({"input_text": mock_case["input_text"]})}
        response = lambda_handler(event_input)
        body = json.loads(response["body"])

        # Store result for reporting
        request.node._unit_result = {
            "input_text": mock_case["input_text"],
            "expected_event_type": mock_case["expected_event_type"],
            "returned_event_type": body.get("event", {}).get("event_type"),
            "status_code": response.get("statusCode"),
            "confidence_score": conf_score,
            "low_confidence_flag": body.get("low_confidence_flag")
        }

        assert body["low_confidence_flag"] == expected_flag, \
            f"Low confidence flag mismatch for score {conf_score}"
