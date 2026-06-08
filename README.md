# Looker Studio Data Pipeline

## Business Problem Solved

This pipeline automates text data ingestion from APIs, webhooks, and web scraping, applies ETL with AI tagging, stores results in BigQuery, and visualizes them in Looker Studio. It saves hours of manual work weekly.

## Architecture

```
+-----------+     +----------+     +--------+     +---------------+
|  Sources  | --> |  FastAPI | --> | Airflow| --> |   BigQuery    |
| (API/Web) |     |   API    |     |  DAGs  |     |   (Storage)   |
+-----------+     +----------+     +--------+     +---------------+
                                                      |
                                                      v
                                                +---------------+
                                                | Looker Studio |
                                                | (Visualize)   |
                                                +---------------+
```

## Tech Stack

- **API**: FastAPI + Uvicorn
- **Orchestration**: Apache Airflow
- **Data Storage**: Google BigQuery
- **Cloud SDK**: google-cloud-bigquery, google-cloud-storage
- **Data Processing**: pandas, beautifulsoup4
- **HTTP Client**: httpx
- **Configuration**: python-dotenv
- **Logging**: python-json-logger

## Getting Started

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Required variables:
- `GCP_PROJECT_ID`: Your GCP project ID
- `GCP_BIGQUERY_DATASET`: BigQuery dataset name
- `GCP_BIGQUERY_TABLE`: BigQuery table name
- `GCP_SERVICE_ACCOUNT_KEY`: Path to service account JSON key
- `AIRFLOW_HOME`: Airflow home directory (default: /opt/airflow)
- `API_PORT`: FastAPI port (default: 8080)
- `LOG_LEVEL`: Logging level (default: INFO)

### 3. GCP Authentication

Set up your service account key:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account-key.json"
```

## Project Structure

```
.
├── src/
│   ├── __init__.py
│   ├── config.py
│   └── logging_config.py
├── api/
│   └── main.py
├── dags/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

*Looker Studio Data Pipeline - Automated ETL for AI-powered analytics*