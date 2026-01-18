import os
import json
import time
import logging
from aws_lambda.process_event import lambda_handler  # Ajusta la importación según tu estructura

# === CONFIG ===
DATASET_FILE = os.path.join(os.path.dirname(__file__), "..", "dataset", "inputs", "all_inputs.json")
REQUIRED_KEYS = ["event_id", "event_type", "timestamp"]

# === SETUP LOGGING ===
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# === LOAD DATASET ===
if not os.path.exists(DATASET_FILE):
    raise FileNotFoundError(f"Dataset JSON not found: {DATASET_FILE}")

with open(DATASET_FILE, "r", encoding="utf-8") as f:
    dataset = json.load(f)

# === TESTING LOOP ===
total = 0
passed = 0
failed = 0

for category, incidents in dataset.items():
    logger.info(f"=== Testing category: {category} ({len(incidents)} incidents) ===")
    for i, text in enumerate(incidents, start=1):
        total += 1
        logger.info(f"--- Incident {i} ---")
        start_time = time.time()
        try:
            # Prepare input for Lambda
            event_input = {"input_text": text}
            response = lambda_handler(event_input)

            # Parse Lambda body
            body = json.loads(response.get("body", "{}"))
            if response.get("statusCode") != 200:
                logger.warning(f"Lambda returned error: {body.get('error')}")
                failed += 1
                continue

            event_json = body.get("event", {})
            missing_keys = [k for k in REQUIRED_KEYS if k not in event_json]
            if missing_keys:
                logger.warning(f"Missing required keys in event JSON: {missing_keys}")
                failed += 1
                continue

            # Passed
            elapsed = int((time.time() - start_time) * 1000)
            logger.info(f"✅ Passed (Processing time: {elapsed} ms)")
            passed += 1

        except Exception as e:
            logger.exception(f"❌ Exception during processing incident: {e}")
            failed += 1

# === SUMMARY ===
logger.info("=== TEST SUMMARY ===")
logger.info(f"Total incidents tested: {total}")
logger.info(f"Passed: {passed}")
logger.info(f"Failed: {failed}")
