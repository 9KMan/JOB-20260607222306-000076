"""FastAPI application for the data pipeline API."""
from typing import List, Optional
from datetime import datetime
from contextlib import asynccontextmanager

from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel, Field

from ..bigquery_client import BigQueryClient
from .routes import router

# Initialize BigQuery client
bq = BigQueryClient(
    project_id="your-project-id",  # Should be configured via environment
    credentials_path=None  # Should be configured via environment
)


class WebhookPayload(BaseModel):
    """Payload for webhook ingestion."""
    source: str = Field(..., description="Data source identifier")
    data: List[dict] = Field(..., description="List of records to ingest")
    timestamp: Optional[str] = None


class JobResponse(BaseModel):
    """Response model for job operations."""
    job_id: str
    status: str
    created_at: str
    processed_count: Optional[int] = None
    category: Optional[str] = None


# In-memory job storage (replace with database in production)
jobs_db: List[JobResponse] = []


def ingest_data_task(payload: WebhookPayload) -> dict:
    """Background task to ingest webhook data."""
    try:
        dataset = "text_data"
        table = "raw_records"
        
        rows = payload.data
        bq.load_table(dataset, table, rows)
        
        return {
            "status": "success",
            "ingested": len(rows),
            "source": payload.source
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    logger = __import__('src.logging_config', fromlist=['setup_logging']).setup_logging()
    logger.info("API starting up...")
    yield
    logger.info("API shutting down...")


app = FastAPI(
    title="Data Pipeline API",
    description="API for ingesting and processing text data",
    version="1.0.0",
    lifespan=lifespan
)

# Include routes
app.include_router(router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/webhook/ingest", response_model=dict)
async def ingest_webhook(payload: WebhookPayload, background_tasks: BackgroundTasks):
    """
    Ingest data from webhook.
    
    Processes the payload in the background.
    """
    background_tasks.add_task(ingest_data_task, payload)
    
    return {
        "status": "accepted",
        "message": f"Ingesting {len(payload.data)} records from {payload.source}"
    }


@app.get("/jobs", response_model=List[JobResponse])
async def list_jobs():
    """List all jobs."""
    return jobs_db


@app.get("/data", response_model=dict)
async def get_data(
    dataset: Optional[str] = "text_data",
    table: Optional[str] = "raw_records",
    limit: Optional[int] = 100
):
    """
    Retrieve data from BigQuery.
    
    Query parameters:
    - dataset: BigQuery dataset name (default: text_data)
    - table: BigQuery table name (default: raw_records)
    - limit: Maximum number of rows to return (default: 100)
    """
    try:
        query = f"""
            SELECT * FROM `{bq.project_id}.{dataset}.{table}`
            LIMIT {limit}
        """
        results = bq.run_query(query)
        
        return {
            "status": "success",
            "count": len(results),
            "data": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))