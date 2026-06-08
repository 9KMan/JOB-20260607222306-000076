"""Webhook handler for validating and normalizing payloads."""

from datetime import datetime
from typing import Optional


class WebhookHandler:
    """Handler for webhook payload validation and normalization."""

    REQUIRED_KEYS = {'id', 'text', 'source'}

    def validate_payload(self, payload: dict) -> bool:
        """Validate that a webhook payload contains required keys.

        Args:
            payload: The payload dictionary to validate.

        Returns:
            True if valid, False otherwise.
        """
        return all(key in payload for key in self.REQUIRED_KEYS)

    def normalize_record(self, payload: dict) -> dict:
        """Normalize a webhook payload into a standard record format.

        Args:
            payload: The payload dictionary to normalize.

        Returns:
            Normalized record with standard field names.
        """
        return {
            'id': payload.get('id'),
            'text': payload.get('text', ''),
            'source': payload.get('source', 'unknown'),
            'metadata': payload.get('metadata', {}),
            'created_at': payload.get('created_at', datetime.utcnow().isoformat()),
            'processed': False
        }