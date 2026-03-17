"""
Encapsulates Amazon Bedrock client logic
"""

import json
import logging
import boto3
from botocore.exceptions import BotoCoreError, ClientError
from .config import MODEL_ID, MAX_TOKENS, TEMPERATURE

logger = logging.getLogger(__name__)

class BedrockClient:
    """Encapsulates interaction with Amazon Bedrock LLM"""

    def __init__(self, model_id: str = MODEL_ID):
        self.model_id = model_id
        self._client = None  # not instantiated until first real call

    def _get_client(self):
        """Lazily instantiate the Bedrock client on first use."""
        if self._client is None:
            self._client = boto3.client("bedrock-runtime")
        return self._client

    def call_model(self, prompt: str) -> str:
        """Call Bedrock model and return raw text response"""
        try:
            response = self._get_client().invoke_model(
                modelId=self.model_id,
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
                                {"type": "text", "text": prompt}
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