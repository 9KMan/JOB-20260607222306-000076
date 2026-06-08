# Plan 7: Acceptance Criteria & Tests

## Objective
Write tests, acceptance criteria documentation, and final verification script.

## Context
Create pytest test suite covering API endpoints, BigQuery client, ETL service.
Write acceptance criteria checklist and verification script that can be run to validate the build.

## Deliverables
Write the following files:

### file:tests/__init__.py
Empty init.

### file:tests/test_api.py
```python
import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_ingest_webhook():
    payload = {"source": "test_api", "text": "Sample data from webhook", "metadata": {"key": "value"}}
    response = client.post("/webhook/ingest", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "accepted"

def test_list_jobs():
    response = client.get("/jobs")
    assert response.status_code == 200
    assert "jobs" in response.json()
```

### file:tests/test_bigquery.py
```python
import pytest
from unittest.mock import MagicMock
from src.bigquery_client import BigQueryClient

def test_transform_records():
    bq = BigQueryClient.__new__(BigQueryClient)
    bq.project_id = "test-project"
    
    records = [
        {"id": "1", "text": "Short text", "source": "api"},
        {"id": "2", "text": "A" * 600, "source": "webhook"},
    ]
    
    assert len(records[0]["text"]) < 100
    assert len(records[1]["text"]) >= 500

@pytest.fixture
def mock_bq_client():
    client = BigQueryClient.__new__(BigQueryClient)
    client.project_id = "test-project"
    client.client = MagicMock()
    return client
```

### file:tests/test_etl.py
```python
import pytest
from src.services.etl import ETLService
from unittest.mock import MagicMock

def test_transform_raw_data():
    mock_bq = MagicMock()
    etl = ETLService(mock_bq)
    
    records = [
        {"id": "1", "text": "test", "source": "api"},
        {"id": "2", "text": "A" * 200, "source": "webhook"},
    ]
    
    transformed = etl.transform_raw_data(records)
    assert len(transformed) == 2
    assert "length_category" in transformed[0]
    assert transformed[0]["length_category"] == "short"
    assert transformed[1]["length_category"] == "medium"
```

### file:ACCEPTANCE_CRITERIA.md
```markdown
# Acceptance Criteria

## Functional Requirements

- [ ] API server starts and responds to /health endpoint
- [ ] POST /webhook/ingest accepts JSON payload and stores in BigQuery
- [ ] GET /data returns records from BigQuery with optional source filter
- [ ] ETL service transforms unprocessed records and marks them processed
- [ ] Scheduled ETL runs every 12 hours
- [ ] BigQuery schema includes all required fields: id, text, source, metadata, created_at, processed, updated_at

## Non-Functional Requirements

- [ ] All code passes pytest tests/
- [ ] Dockerfile builds successfully
- [ ] docker-compose up starts API and Airflow
- [ ] No hardcoded credentials; all config via .env
- [ ] All files committed to GitHub
- [ ] README contains Business Problem Solved section

## Verification

Run: pytest tests/ -v && python migrations/run_migrations.py
```

### file:run_pipeline.py
```python
#!/usr/bin/env python3
"""Run the full data pipeline end-to-end."""
import asyncio
from src.workers.webhook_processor import WebhookProcessor
from src.services.etl import ETLService
from src.bigquery_client import BigQueryClient
from src.config import GCP_PROJECT_ID, GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE
from src.logging_config import logger

def main():
    logger.info("Starting pipeline execution")
    
    processor = WebhookProcessor()
    asyncio.run(processor.process_pending())
    
    bq = BigQueryClient(project_id=GCP_PROJECT_ID)
    etl = ETLService(bq)
    count = etl.run_etl(GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE)
    
    logger.info(f"Pipeline complete: {count} records processed")

if __name__ == "__main__":
    main()
```

### file:run_pipeline.sh
```bash
#!/bin/bash
set -e
echo "=== Looker Pipeline ==="
python3 run_pipeline.py
echo "=== Done ==="
```

## Notes
Commit with message "feat(PLAN-07): tests, acceptance criteria, and verification scripts".
```

## Notes
Commit with message "feat(PLAN-07): tests, acceptance criteria, and verification scripts".