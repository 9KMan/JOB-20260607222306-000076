# Plan 2: Technical Stack Setup

## Objective
Set up the technical stack: FastAPI API server, BigQuery client, Airflow DAG structure, GCP configuration.

## Context
Building on PLAN-01 config files, create the actual Python source files for:
- FastAPI REST API with endpoints for webhook ingestion, job status, and data retrieval
- BigQuery client module for loading/querying data
- Airflow DAG for scheduled 12-hour ETL pipeline
- GCP authentication utilities

Tech: Python, FastAPI, BigQuery, Airflow, GCP, pandas, google-cloud-bigquery.

## Deliverables
Write the following files with REAL, complete, production-quality code:

### file:src/__init__.py
Empty init file.

### file:src/config.py
```python
import os
from dotenv import load_dotenv

load_dotenv()

GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "")
GCP_BIGQUERY_DATASET = os.getenv("GCP_BIGQUERY_DATASET", "looker_pipeline")
GCP_BIGQUERY_TABLE = os.getenv("GCP_BIGQUERY_TABLE", "raw_data")
GCP_SERVICE_ACCOUNT_KEY = os.getenv("GCP_SERVICE_ACCOUNT_KEY", "")
AIRFLOW_HOME = os.getenv("AIRFLOW_HOME", "./airflow")
API_PORT = int(os.getenv("API_PORT", "8080"))
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
```

### file:src/logging_config.py
```python
import logging, sys
from pythonjsonlogger import jsonlogger

def setup_logging(level: str = "INFO") -> logging.Logger:
    logger = logging.getLogger("looker_pipeline")
    logger.setLevel(getattr(logging, level.upper()))
    handler = logging.StreamHandler(sys.stdout)
    formatter = jsonlogger.JsonFormatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger

logger = setup_logging()
```

### file:src/bigquery_client.py
```python
import os
from google.cloud import bigquery
from google.oauth2 import service_account
from .logging_config import logger

class BigQueryClient:
    def __init__(self, project_id: str = None, credentials_path: str = None):
        if credentials_path and os.path.exists(credentials_path):
            credentials = service_account.Credentials.from_service_account_file(credentials_path)
            self.client = bigquery.Client(credentials=credentials, project=project_id)
        else:
            self.client = bigquery.Client(project=project_id)
        self.project_id = self.client.project

    def load_table(self, dataset: str, table: str, rows: list[dict]) -> str:
        table_ref = f"{self.project_id}.{dataset}.{table}"
        job = self.client.load_table_from_json(rows, table_ref)
        job.result()
        logger.info(f"Loaded {len(rows)} rows to {table_ref}")
        return job.output_rows

    def run_query(self, query: str) -> list[dict]:
        query_job = self.client.query(query)
        results = [dict(row) for row in query_job.result()]
        logger.info(f"Query returned {len(results)} rows")
        return results
```

### file:src/airflow_client.py
```python
from google.cloud import bigquery
from .logging_config import logger

def run_etl_dag(project_id: str, dataset: str, table: str):
    client = bigquery.Client(project=project_id)
    
    query = f"""
    SELECT id, text, source, created_at,
           CASE 
             WHEN LENGTH(text) < 100 THEN 'short'
             WHEN LENGTH(text) < 500 THEN 'medium'
             ELSE 'long'
           END as length_category
    FROM `{project_id}.{dataset}.{table}`
    WHERE processed = FALSE
    """
    
    results = list(client.query(query).result())
    logger.info(f"ETL: processing {len(results)} rows")
    
    if results:
        ids = [str(r.id) for r in results]
        update_query = f"""
        UPDATE `{project_id}.{dataset}.{table}`
        SET processed = TRUE, updated_at = CURRENT_TIMESTAMP()
        WHERE id IN ({','.join(ids)})
        """
        client.query(update_query).result()
    
    return len(results)
```

## Notes
Commit with message "feat(PLAN-02): technical stack setup (BigQuery client, Airflow ETL, config)".