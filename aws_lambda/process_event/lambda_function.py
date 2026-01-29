"""
Lambda handler
"""

import time
import uuid
import json
from datetime import datetime, timezone

from .helpers import validate_input, load_prompt, build_prompt, parse_json
from .bedrock_client import BedrockClient
from .config import CONFIDENCE_THRESHOLD
from .logging_config import logger


# Load prompt once at cold start
PROMPT_TEXT = load_prompt()
BEDROCK = BedrockClient()

def lambda_handler(event, context=None):
    start_time = time.time()
    try:
        user_input = validate_input(event)
        logger.info("Received input_text: %s", user_input)
        prompt = build_prompt(user_input, PROMPT_TEXT)
        logger.info("Prompt built (length=%d)", len(prompt))

        # Call Bedrock model
        model_response = BEDROCK.call_model(prompt)
        event_json = parse_json(model_response)

        # Set unique event_id
        event_json["event_id"] = str(uuid.uuid4())
        logger.info("Generated event_id: %s", event_json["event_id"])
        event_json["timestamp"] = datetime.now(timezone.utc).isoformat()

        # Compute processing time
        processing_time_ms = int((time.time() - start_time) * 1000)
        logger.info("Processing time: %d ms for event_id %s", processing_time_ms, event_json["event_id"])

        # Flag low confidence
        conf_score = event_json.get("confidence_score", 0.0)
        low_conf_flag = conf_score < CONFIDENCE_THRESHOLD
        logger.info("Confidence score: %.2f, low_confidence_flag: %s", conf_score, low_conf_flag)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "event": event_json,
                "model": BEDROCK.model_id,
                "processing_time_ms": processing_time_ms,
                "low_confidence_flag": low_conf_flag,
                "input_text": user_input
            })
        }

    except ValueError as ve:
        logger.warning("Client error: %s", ve)
        return {"statusCode": 400, "body": json.dumps({"error": str(ve)})}

    except RuntimeError as re:
        logger.error("Model call failed: %s", re)
        return {"statusCode": 502, "body": json.dumps({"error": "Failed to get response from model"})}

    except Exception:
        logger.exception("Unexpected error in Lambda")
        return {"statusCode": 500, "body": json.dumps({"error": "Internal server error"})}


# =========================
# LOCAL TEST
# =========================
if __name__ == "__main__":
    sample_input = {
        "body": json.dumps({
            "input_text": "There is a delay at port due to customs clearance issues."
        })
    }
    response = lambda_handler(sample_input)
    print(json.dumps(json.loads(response["body"]), indent=2))
