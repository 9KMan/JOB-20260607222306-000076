#!/usr/bin/env python3
import asyncio
from src.workers.webhook_processor import WebhookProcessor
from src.services.etl import ETLService
from src.bigquery_client import BigQueryClient
from src.config import GCP_PROJECT_ID, GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE
from src.logging_config import logger

def main():
    logger.info('Starting pipeline execution')
    processor = WebhookProcessor()
    asyncio.run(processor.process_pending())
    bq = BigQueryClient(project_id=GCP_PROJECT_ID)
    etl = ETLService(bq)
    count = etl.run_etl(GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE)
    logger.info(f'Pipeline complete: {count} records processed')

if __name__ == '__main__':
    main()
