import os
import json
import time
import logging
import uuid

from typing import Any, Dict

import boto3
from botocore.exceptions import BotoCoreError, ClientError

# =========================
# CONFIG
# =========================
MODEL_ID = os.getenv(
    "BEDROCK_MODEL_ID",
    "anthropic.claude-3-haiku-20240307-v1:0"
)

PROMPT_PATH = os.path.join(
    os.path.dirname(__file__),
    "prompts",
    "event_parsing_prompt.txt"
)

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

REQUIRED_KEYS = ["event_id", "event_type"]

MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1024"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0"))

# =========================
# LOGGING
# =========================
logging.basicConfig(level=LOG_LEVEL)
logger = logging.getLogger(__name__)

# =========================
# LOAD PROMPT
# =========================
if not os.path.exists(PROMPT_PATH):
    raise FileNotFoundError(f"Prompt file not found: {PROMPT_PATH}")

with open(PROMPT_PATH, "r", encoding="utf-8") as f:
    PROMPT_TEXT = f.read()

# =========================
# BEDROCK CLIENT
# =========================
BEDROCK_CLIENT = boto3.client("bedrock-runtime")

# =========================
# HELPERS
# =========================
def build_prompt(user_input: str) -> str:
    """
    Build final prompt text.
    Claude 3 uses Messages API, but the content is still plain text.
    """
    return f"{PROMPT_TEXT}\n\nUser input:\n{user_input}"

def call_bedrock(prompt: str) -> str:
    """
    Call Claude 3 Haiku via Amazon Bedrock (Messages API).
    Returns the raw text response from the model.
    """
    try:
        response = BEDROCK_CLIENT.invoke_model(
            modelId=MODEL_ID,
            contentType="application/json",
            accept="application/json",
            body=json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": MAX_TOKENS,
                "temperature": TEMPERATURE,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ]
                    }
                ]
            })
        )

        response_body = json.loads(response["body"].read())
        return response_body["content"][0]["text"]

    except (BotoCoreError, ClientError) as e:
        logger.exception("Error calling Bedrock model")
        raise RuntimeError("Bedrock model call failed") from e

def parse_json(response_text: str) -> Dict[str, Any]:
    """
    Parse model output as JSON and validate required keys.
    """
    try:
        data = json.loads(response_text)
    except json.JSONDecodeError:
        logger.error("Invalid JSON returned by model: %s", response_text)
        raise ValueError("Model returned invalid JSON")

    missing_keys = [key for key in REQUIRED_KEYS if key not in data]
    if missing_keys:
        logger.error("Missing required keys in model response: %s", missing_keys)
        raise ValueError(f"Model response missing required keys: {missing_keys}")

    return data

def validate_input(event: Dict[str, Any]) -> str:
    """
    Ensure Lambda event contains input_text.
    Compatible con HTTP API Gateway v2.
    """
    body_str = event.get("body", "")
    if not body_str:
        raise ValueError("Missing 'body' in event")
    
    try:
        body = json.loads(body_str)
    except json.JSONDecodeError:
        raise ValueError("Body is not valid JSON")
    
    user_input = body.get("input_text", "").strip()
    if not user_input:
        raise ValueError("Missing 'input_text' in body")
    return user_input

# =========================
# LAMBDA HANDLER
# =========================
def lambda_handler(event: Dict[str, Any], context: Any = None) -> Dict[str, Any]:
    start_time = time.time()

    try:
        user_input = validate_input(event)
        prompt = build_prompt(user_input)

        model_response = call_bedrock(prompt)
        event_json = parse_json(model_response)

        # SET EVENT UUID
        event_json["event_id"] = str(uuid.uuid4())


        # FORCE CURRENT TIMESTAMP
        from datetime import datetime, timezone
        event_json["timestamp"] = datetime.now(timezone.utc).isoformat()

        processing_time_ms = int((time.time() - start_time) * 1000)
        logger.info("Processing time: %d ms", processing_time_ms)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "event": event_json,
                "model": MODEL_ID,
                "processing_time_ms": processing_time_ms
            })
        }

    except ValueError as ve:
        logger.warning("Client error: %s", ve)
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(ve)})
        }

    except RuntimeError as re:
        logger.error("Model call failed: %s", re)
        return {
            "statusCode": 502,
            "body": json.dumps({"error": "Failed to get response from model"})
        }

    except Exception:
        logger.exception("Unexpected error in Lambda")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Internal server error"})
        }

# =========================
# LOCAL TEST
# =========================
if __name__ == "__main__":
    sample_input = {
        "input_text": "There is a delay at port due to customs clearance issues."
    }

    response = lambda_handler(sample_input)
    print(json.dumps(response, indent=2))
