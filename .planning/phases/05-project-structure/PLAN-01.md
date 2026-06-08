# Plan 5: Project Structure & Core Services

## Objective
Create the service layer, background workers, and complete project directory structure.

## Context
Build the business logic layer: data ingestion service, ETL service, tagging service.
Create workers for async processing: webhook processor, batch processor, scheduled ETL runner.

## Deliverables
Write the following files:

### file:src/services/__init__.py
Empty init.

### file:src/services/ingestion.py
```python
import httpx
from typing import Optional
from ..logging_config import logger

class IngestionService:
    def __init__(self, api_sources: list[str] = None):
        self.api_sources = api_sources or []

    async def fetch_from_api(self, url: str, headers: dict = None) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers or {}, timeout=30.0)
            response.raise_for_status()
            data = response.json()
            logger.info(f"Fetched {len(data)} records from {url}")
            return data

    async def fetch_all_apis(self) -> list[dict]:
        results = []
        for url in self.api_sources:
            try:
                data = await self.fetch_from_api(url)
                results.extend(data if isinstance(data, list) else [data])
            except Exception as e:
                logger.error(f"Failed to fetch {url}: {e}")
        return results
```

### file:src/services/etl.py
```python
from datetime import datetime
from ..bigquery_client import BigQueryClient
from ..logging_config import logger

class ETLService:
    def __init__(self, bq_client: BigQueryClient):
        self.bq = bq_client

    def transform_raw_data(self, records: list[dict]) -> list[dict]:
        transformed = []
        for record in records:
            text = record.get("text", "")
            transformed.append({
                "length_category": "short" if len(text) < 100 else "medium" if len(text) < 500 else "long",
                "word_count": len(text.split()),
                "char_count": len(text),
                **record
            })
        return transformed

    def run_etl(self, dataset: str, table: str, limit: int = 1000) -> int:
        query = f"""
        SELECT id, text, source, metadata, created_at
        FROM `{self.bq.project_id}.{dataset}.{table}`
        WHERE processed = FALSE
        LIMIT {limit}
        """
        records = self.bq.run_query(query)
        if not records:
            logger.info("No unprocessed records found")
            return 0
        
        transformed = self.transform_raw_data(records)
        self.bq.load_table(dataset, table, transformed)
        logger.info(f"ETL complete: {len(transformed)} records processed")
        return len(transformed)
```

### file:src/workers/__init__.py
Empty init.

### file:src/workers/webhook_processor.py
```python
import asyncio
from ..services.ingestion import IngestionService
from ..bigquery_client import BigQueryClient
from ..config import GCP_PROJECT_ID, GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE
from ..logging_config import logger

class WebhookProcessor:
    def __init__(self):
        self.bq = BigQueryClient(project_id=GCP_PROJECT_ID)
        self.ingestion = IngestionService()

    async def process_pending(self):
        logger.info("Webhook processor running...")
        try:
            records = await self.ingestion.fetch_all_apis()
            if records:
                self.bq.load_table(GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE, records)
                logger.info(f"Processed {len(records)} webhook records")
        except Exception as e:
            logger.error(f"Webhook processor error: {e}")

if __name__ == "__main__":
    processor = WebhookProcessor()
    asyncio.run(processor.process_pending())
```

### file:src/workers/scheduler.py
```python
import time
from ..services.etl import ETLService
from ..bigquery_client import BigQueryClient
from ..config import GCP_PROJECT_ID, GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE
from ..logging_config import logger

def run_scheduled_etl():
    logger.info("Starting scheduled ETL run")
    bq = BigQueryClient(project_id=GCP_PROJECT_ID)
    etl = ETLService(bq)
    count = etl.run_etl(GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE)
    logger.info(f"Scheduled ETL complete: {count} records processed")

if __name__ == "__main__":
    while True:
        run_scheduled_etl()
        time.sleep(12 * 3600)
```

## Notes
Commit with message "feat(PLAN-05): service layer and background workers".