"""Airflow client for ETL operations."""
from typing import Optional

from .bigquery_client import BigQueryClient
from .logging_config import setup_logging

logger = setup_logging("airflow_client")


def run_etl_dag(
    project_id: str,
    dataset: str,
    table: str,
    credentials_path: Optional[str] = None
) -> dict:
    """
    Run ETL DAG that processes unprocessed rows and categorizes by text length.
    
    Categorization rules:
    - short: text length < 100
    - medium: text length >= 100 and < 500
    - long: text length >= 500
    
    Args:
        project_id: GCP project ID
        dataset: BigQuery dataset name
        table: BigQuery table name
        credentials_path: Optional path to service account credentials
        
    Returns:
        Dictionary with processing summary
    """
    bq_client = BigQueryClient(project_id, credentials_path)
    
    # Query for unprocessed rows
    unprocessed_query = f"""
        SELECT id, text, created_at
        FROM `{project_id}.{dataset}.{table}`
        WHERE processed = FALSE OR processed IS NULL
    """
    
    logger.info("Querying for unprocessed rows...")
    unprocessed_rows = bq_client.run_query(unprocessed_query)
    
    if not unprocessed_rows:
        logger.info("No unprocessed rows found")
        return {
            "status": "success",
            "processed": 0,
            "message": "No unprocessed rows found"
        }
    
    logger.info(f"Found {len(unprocessed_rows)} unprocessed rows")
    
    # Categorize by text length
    categorized = {
        "short": [],
        "medium": [],
        "long": []
    }
    
    for row in unprocessed_rows:
        text = row.get("text", "")
        text_length = len(text) if text else 0
        
        if text_length < 100:
            category = "short"
        elif text_length < 500:
            category = "medium"
        else:
            category = "long"
        
        row["category"] = category
        row["text_length"] = text_length
        categorized[category].append(row)
    
    logger.info(
        f"Categorized: short={len(categorized['short'])}, "
        f"medium={len(categorized['medium'])}, long={len(categorized['long'])}"
    )
    
    # Update processed = TRUE for all processed rows
    if unprocessed_rows:
        row_ids = [row["id"] for row in unprocessed_rows]
        
        update_query = f"""
            UPDATE `{project_id}.{dataset}.{table}`
            SET processed = TRUE, updated_at = CURRENT_TIMESTAMP()
            WHERE id IN ({",".join(f"'{rid}'" for rid in row_ids)})
        """
        
        bq_client.run_query(update_query)
        logger.info(f"Marked {len(row_ids)} rows as processed")
    
    return {
        "status": "success",
        "processed": len(unprocessed_rows),
        "categories": {
            cat: len(items) for cat, items in categorized.items()
        }
    }