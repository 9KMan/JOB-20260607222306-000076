# Plan 3: System Architecture

## Objective
Create the FastAPI REST API server with all endpoints for webhook ingestion, job management, and data retrieval.

## Context
Building on PLAN-02's BigQuery client, create the FastAPI API with:
- POST /webhook/ingest — receive data from external sources
- GET /health — health check
- GET /jobs — list recent jobs
- GET /jobs/{job_id} — get job status
- GET /data — query BigQuery data with filters
- Background tasks for async processing

## Deliverables
Write the following files:

### file:src/api/__init__.py
Empty init.

### file:src/api/main.py
```python
from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from ..bigquery_client import BigQueryClient
from ..logging_config import logger
from ..config import GCP_PROJECT_ID, GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE

app = FastAPI(title="Looker Pipeline API", version="1.0.0")
bq = BigQueryClient(project_id=GCP_PROJECT_ID, credentials_path=None)

class WebhookPayload(BaseModel):
    source: str
    text: str
    metadata: Optional[dict] = None

class JobResponse(BaseModel):
    job_id: str
    status: str
    created_at: datetime
    rows_processed: int = 0

@app.get("/health")
async def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@app.post("/webhook/ingest")
async def ingest_webhook(payload: WebhookPayload, background_tasks: BackgroundTasks):
    logger.info(f"Webhook received from {payload.source}")
    row = {
        "id": f"{payload.source}_{datetime.utcnow().timestamp()}",
        "text": payload.text,
        "source": payload.source,
        "metadata": str(payload.metadata or {}),
        "created_at": datetime.utcnow().isoformat(),
        "processed": False,
    }
    background_tasks.add_task(bq.load_table, GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE, [row])
    return {"status": "accepted", "row": row}

@app.get("/jobs")
async def list_jobs(limit: int = 50):
    query = f"SELECT job_id, status, created_at FROM `{GCP_PROJECT_ID}.{GCP_BIGQUERY_DATASET}.jobs` ORDER BY created_at DESC LIMIT {limit}"
    return {"jobs": bq.run_query(query)}

@app.get("/data")
async def get_data(source: Optional[str] = None, limit: int = 100):
    query = f"SELECT * FROM `{GCP_PROJECT_ID}.{GCP_BIGQUERY_DATASET}.{GCP_BIGQUERY_TABLE}`"
    if source:
        query += f" WHERE source = '{source}'"
    query += f" LIMIT {limit}"
    return {"data": bq.run_query(query)}
```

### file:src/api/routes.py
```python
from fastapi import APIRouter
router = APIRouter()

@router.get("/status")
async def status():
    return {"version": "1.0.0", "environment": "production"}
```

## Notes
Commit with message "feat(PLAN-03): FastAPI REST API with webhook, job, and data endpoints".