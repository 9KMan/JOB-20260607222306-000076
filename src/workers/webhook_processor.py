"""Webhook processor for handling incoming data."""

from src.services.ingestion import IngestionService
from src.gcp_auth import get_bigquery_client


class WebhookProcessor:
    """Processor for webhook and API ingestion data."""

    def __init__(self):
        """Initialize WebhookProcessor with BigQuery and ingestion services."""
        self.bq = get_bigquery_client()
        self.ingestion = IngestionService()

    async def process_pending(self):
        """Fetch pending data from APIs and load into BigQuery."""
        records = await self.ingestion.fetch_all_apis()
        if records:
            self.bq.load_table('raw_data', 'webhook_data', records)