"""Run BigQuery migrations from SQL files."""

import glob
import logging
from pathlib import Path

from google.cloud import bigquery

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def run_migrations(project_id: str, dataset: str) -> None:
    """Execute all migration SQL files against BigQuery.

    Args:
        project_id: GCP project ID.
        dataset: BigQuery dataset name.
    """
    client = bigquery.Client(project=project_id)

    migrations_dir = Path(__file__).parent
    sql_files = sorted(migrations_dir.glob("*.sql"))

    if not sql_files:
        logger.warning("No SQL migration files found in %s", migrations_dir)
        return

    for sql_file in sql_files:
        logger.info("Running migration: %s", sql_file.name)
        sql_content = sql_file.read_text()
        query = sql_content.format(project_id=project_id, dataset=dataset)

        job = client.query(query)
        result = job.result()
        logger.info("Migration %s completed", sql_file.name)

    logger.info("All migrations completed successfully")


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: python run_migrations.py <project_id> <dataset>")
        sys.exit(1)

    run_migrations(sys.argv[1], sys.argv[2])
