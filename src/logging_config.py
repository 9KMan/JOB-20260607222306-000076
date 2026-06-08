"""Logging configuration for Looker Studio Data Pipeline."""
import logging
import sys
from pythonjsonlogger import jsonlogger


class JsonFormatter(jsonlogger.JsonFormatter):
    """Custom JSON formatter for structured logging."""

    def add_fields(self, log_record, record, message_dict):
        super().add_fields(log_record, record, message_dict)
        log_record["level"] = record.levelname
        log_record["logger"] = record.name


def setup_logging():
    """Set up logging with JSON formatter and stdout handler."""
    logger = logging.getLogger("looker_studio_pipeline")
    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter("%(message)s"))
    logger.addHandler(handler)

    return logger