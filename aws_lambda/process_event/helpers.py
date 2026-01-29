"""
Helper functions: input validation, prompt building, JSON parsing
"""

import json
from typing import Dict, Any
from .config import REQUIRED_KEYS, PROMPT_PATH

def load_prompt() -> str:
    """Load prompt text from file"""
    with open(PROMPT_PATH, "r", encoding="utf-8") as f:
        return f.read()

def validate_input(event: Dict[str, Any]) -> str:
    """
    Ensure Lambda event contains 'input_text'.
    Compatible with API Gateway v2 HTTP events.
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

def build_prompt(user_input: str, prompt_text: str) -> str:
    """Build final prompt for Bedrock"""
    return f"{prompt_text}\n\nUser input:\n{user_input}"

def parse_json(response_text: str) -> Dict[str, Any]:
    """Parse JSON returned by model and validate required keys"""
    try:
        data = json.loads(response_text)
    except json.JSONDecodeError:
        raise ValueError(f"Invalid JSON returned by model: {response_text}")

    missing_keys = [key for key in REQUIRED_KEYS if key not in data]
    if missing_keys:
        raise ValueError(f"Model response missing required keys: {missing_keys}")

    return data
