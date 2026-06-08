# Plan 1: Project Overview & README

## Objective
Create SPEC.md, README.md, project config, environment setup for a Looker Studio Dashboard Developer project.

## Context
Build an end-to-end automated data pipeline: ingest heterogeneous text data from API, webhooks, and scraping tools every 12 hours, ETL & AI tagging, connect to BigQuery, visualize with Looker Studio dashboard.
Tech stack: Python, BigQuery, Looker Studio, FastAPI, Airflow, GCP, ETL, webhooks.

## Deliverables
Write the following files with REAL content:

### file:README.md
Create a professional README with:
- Title: "Looker Studio Data Pipeline"
- Business Problem Solved section: Explain this project automates ingesting text data from multiple sources (API, webhooks, scraping), processes it via ETL+AI tagging, stores in BigQuery, and visualizes via Looker Studio dashboards. Saves hours of manual work per week.
- Architecture Overview: ASCII diagram showing sources → FastAPI → Airflow DAG → BigQuery → Looker Studio
- Tech Stack section
- Getting Started section (pip install, .env setup, GCP auth)
- Project Structure section
- Byline: "Built by: KMan | AI-Augmented Engineering Factory"

### file:requirements.txt
```
fastapi==0.111.0
uvicorn[standard]==0.30.0
google-cloud-bigquery==3.23.1
google-cloud-storage==2.17.0
apache-airflow==2.9.3
python-dotenv==1.0.1
pydantic==2.7.1
httpx==0.27.0
beautifulsoup4==4.12.3
pandas==2.2.2
python-json-logger==2.0.7
pytest==8.2.2
pytest-asyncio==0.23.7
```

### file:.env.example
```
GCP_PROJECT_ID=your-gcp-project-id
GCP_BIGQUERY_DATASET=looker_pipeline
GCP_BIGQUERY_TABLE=raw_data
GCP_SERVICE_ACCOUNT_KEY=./gcp-key.json
AIRFLOW_HOME=./airflow
API_PORT=8080
LOG_LEVEL=INFO
```

### file:Dockerfile
```
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

### file:docker-compose.yml
```yaml
version: '3.8'
services:
  api:
    build: .
    ports:
      - "8080:8080"
    env_file: .env
    volumes:
      - .:/app
  airflow:
    image: apache/airflow:2.9.3
    env_file: .env
    volumes:
      - ./dags:/opt/airflow/dags
      - ./airflow:/opt/airflow
```

## Notes
Execute all file writes. Commit with message "feat(PLAN-01): project overview and config files".