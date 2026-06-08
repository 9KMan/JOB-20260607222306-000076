# Plan 4: Data Model & Database

## Objective
Create BigQuery schema, migrations, and data models for the pipeline.

## Context
Define the BigQuery schema for: raw_data table, jobs table, data_tags table. 
Schema with: id (STRING), text (STRING), source (STRING), metadata (STRING), created_at (TIMESTAMP), processed (BOOL), updated_at (TIMESTAMP).

## Deliverables
Write the following files:

### file:migrations/001_create_raw_data.sql
```sql
CREATE TABLE IF NOT EXISTS `{GCP_PROJECT_ID}.{GCP_BIGQUERY_DATASET}.raw_data` (
  id STRING NOT NULL,
  text STRING NOT NULL,
  source STRING NOT NULL,
  metadata STRING,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
  processed BOOL DEFAULT FALSE,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
  partition_date DATE,
  length_category STRING
)
PARTITION BY DATE(partition_date)
CLUSTER BY source
OPTIONS(
  description = "Raw data ingested from API, webhooks, and scraping sources"
);
```

### file:migrations/002_create_jobs.sql
```sql
CREATE TABLE IF NOT EXISTS `{GCP_PROJECT_ID}.{GCP_BIGQUERY_DATASET}.jobs` (
  job_id STRING NOT NULL,
  status STRING NOT NULL,
  rows_processed INT64 DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
  completed_at TIMESTAMP
);
```

### file:src/models.py
```python
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class RawDataRecord(BaseModel):
    id: str
    text: str
    source: str
    metadata: Optional[str] = None
    created_at: datetime
    processed: bool = False

class JobRecord(BaseModel):
    job_id: str
    status: str
    rows_processed: int = 0
    created_at: datetime
    completed_at: Optional[datetime] = None

class DataTag(BaseModel):
    record_id: str
    tag: str
    confidence: float
    created_at: datetime
```

### file:migrations/run_migrations.py
```python
import sys
from pathlib import Path
from google.cloud import bigquery
from src.logging_config import logger

def run_migrations(project_id: str, dataset: str):
    client = bigquery.Client(project=project_id)
    migrations_dir = Path("migrations")
    
    for sql_file in sorted(migrations_dir.glob("*.sql")):
        with open(sql_file) as f:
            sql = f.read()
        job = client.query(sql)
        job.result()
        logger.info(f"Ran migration: {sql_file.name}")

if __name__ == "__main__":
    import os
    project_id = os.getenv("GCP_PROJECT_ID", "")
    dataset = os.getenv("GCP_BIGQUERY_DATASET", "looker_pipeline")
    run_migrations(project_id, dataset)
```

## Notes
Commit with message "feat(PLAN-04): BigQuery schema migrations and data models".