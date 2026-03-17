"""
Configuration constants for Lambda
"""

import os

# Bedrock model
MODEL_ID = os.getenv(
    "BEDROCK_MODEL_ID",
    "anthropic.claude-3-haiku-20240307-v1:0"
)

# Prompt file path
import os
PROMPT_PATH = os.path.join(
    os.path.dirname(__file__),
    "prompts",
    "event_parsing_prompt.txt"
)

# Logging level
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# Required keys in LLM output
REQUIRED_KEYS = ["event_id", "event_type"]

# LLM settings
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1024"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0"))

# Confidence threshold to flag low-confidence events
CONFIDENCE_THRESHOLD = 0.7
