# Plan 1: Project Overview & README

## Objective
Create SPEC.md, README.md, project config, and environment setup for a Looker Studio Dashboard Developer project.

## Context
Build an end-to-end automated data pipeline: ingest heterogeneous text data from API, webhooks, and scraping tools every 12 hours, ETL & AI tagging, connect to BigQuery, visualize with Looker Studio dashboard.
Tech stack: Python, BigQuery, Looker Studio, FastAPI, Airflow, GCP, ETL, webhooks.

## Deliverables
Write the following files:

### file:README.md
A professional README with:
- Title: "Looker Studio Data Pipeline"
- Business Problem Solved section: explain this project automates ingesting text data from multiple sources (API, webhooks, scraping), ETL+AI tagging, BigQuery storage, Looker Studio visualization. Saves hours of manual work weekly.
- Architecture Overview: ASCII diagram: sources → FastAPI → Airflow → BigQuery → Looker Studio
- Tech Stack section
- Getting Started section (pip install, .env setup, GCP auth)
- Project Structure section
- Byline: "Built by: KMan | AI-Augmented Engineering Factory"

### file:requirements.txt
Standard Python packages: fastapi, uvicorn, google-cloud-bigquery, google-cloud-storage, apache-airflow, python-dotenv, pydantic, httpx, beautifulsoup4, pandas, python-json-logger, pytest, pytest-asyncio

### file:.env.example
Environment variables: GCP_PROJECT_ID, GCP_BIGQUERY_DATASET, GCP_BIGQUERY_TABLE, GCP_SERVICE_ACCOUNT_KEY, AIRFLOW_HOME, API_PORT, LOG_LEVEL

### file:Dockerfile
Python 3.11 slim base, install requirements, run uvicorn on port 8080

### file:docker-compose.yml
Two services: api (FastAPI) and airflow, with volumes and port 8080

## Notes
Commit with message "feat(PLAN-01): project overview and config files".