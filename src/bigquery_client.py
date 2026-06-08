"""BigQuery client for data operations."""
from google.cloud import bigquery
from google.oauth2 import service_account
from typing import List, Dict, Any, Optional
import json

from .logging_config import setup_logging

logger = setup_logging("bigquery_client")


class BigQueryClient:
    """Client for interacting with Google BigQuery."""

    def __init__(self, project_id: str, credentials_path: Optional[str] = None):
        """
        Initialize BigQuery client.
        
        Args:
            project_id: GCP project ID
            credentials_path: Path to service account JSON credentials file
        """
        self.project_id = project_id
        
        if credentials_path:
            credentials = service_account.Credentials.from_service_account_file(
                credentials_path,
                scopes=["https://www.googleapis.com/auth/bigquery"]
            )
            self.client = bigquery.Client(
                project=project_id,
                credentials=credentials
            )
        else:
            self.client = bigquery.Client(project=project_id)
        
        logger.info(f"BigQuery client initialized for project: {project_id}")

    def load_table(
        self,
        dataset: str,
        table: str,
        rows: List[Dict[str, Any]]
    ) -> None:
        """
        Load rows into a BigQuery table.
        
        Args:
            dataset: Dataset name
            table: Table name
            rows: List of dictionaries representing rows to insert
        """
        table_ref = f"{self.project_id}.{dataset}.{table}"
        table_obj = self.client.table(table_ref)
        
        errors = self.client.insert_rows_json(table_obj, rows)
        
        if errors:
            logger.error(f"Errors inserting rows: {errors}")
            raise Exception(f"Failed to insert rows: {errors}")
        
        logger.info(f"Successfully inserted {len(rows)} rows into {table_ref}")

    def run_query(self, query: str) -> List[Dict[str, Any]]:
        """
        Execute a BigQuery query and return results.
        
        Args:
            query: SQL query string
            
        Returns:
            List of dictionaries representing query results
        """
        logger.info(f"Executing query: {query[:100]}...")
        
        query_job = self.client.query(query)
        results = query_job.result()
        
        rows = [dict(row.items()) for row in results]
        
        logger.info(f"Query returned {len(rows)} rows")
        return rows

    def load_table_from_json(
        self,
        dataset: str,
        table: str,
        json_data: List[Dict[str, Any]]
    ) -> None:
        """
        Load data from JSON list into BigQuery table.
        
        Args:
            dataset: Dataset name
            table: Table name
            json_data: List of dictionaries to load
        """
        self.load_table(dataset, table, json_data)