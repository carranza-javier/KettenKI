"""
Logging configuration for KettenKI Lambda
Provides JSON-formatted logs for CloudWatch ingestion
and optional local logging.
"""

import logging
import sys
import json_log_formatter

# JSON formatter for structured logs
formatter = json_log_formatter.JSONFormatter(
    fmt="%(levelname)s %(name)s %(message)s"
)

# Create logger for the Lambda / project
logger = logging.getLogger("KettenKI")
logger.setLevel(logging.INFO)

# Avoid duplicate handlers if imported multiple times
if not logger.handlers:
    # Console handler (stdout) for Lambda and local testing
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Optional: local rotating file logs (uncomment if needed)
    # from logging.handlers import RotatingFileHandler
    # file_handler = RotatingFileHandler(
    #     "kettenki.log", maxBytes=10_000_000, backupCount=5
    # )
    # file_handler.setFormatter(formatter)
    # logger.addHandler(file_handler)

# Optional: avoid propagating to root logger (prevents duplicate messages)
logger.propagate = False
