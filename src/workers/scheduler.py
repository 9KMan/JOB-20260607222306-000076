"""Background scheduler for ETL tasks."""

import time
import logging
from src.gcp_auth import get_bigquery_client
from src.services.etl import ETLService

logger = logging.getLogger(__name__)


async def run_scheduled_etl():
    """Run ETL pipeline on a scheduled interval (12 hours)."""
    logger.info("Starting scheduled ETL job")
    bq = get_bigquery_client()
    etl = ETLService(bq)

    while True:
        etl.run_etl('processed_data', 'transformed_records')
        time.sleep(43200)