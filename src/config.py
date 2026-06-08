"""Configuration module for Looker Studio Data Pipeline."""
from dotenv import load_dotenv

load_dotenv()

import os

GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "")
GCP_BIGQUERY_DATASET = os.getenv("GCP_BIGQUERY_DATASET", "")
GCP_BIGQUERY_TABLE = os.getenv("GCP_BIGQUERY_TABLE", "")
GCP_SERVICE_ACCOUNT_KEY = os.getenv("GCP_SERVICE_ACCOUNT_KEY", "")
AIRFLOW_HOME = os.getenv("AIRFLOW_HOME", "/opt/airflow")
API_PORT = int(os.getenv("API_PORT", "8080"))
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")