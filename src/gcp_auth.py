"""GCP authentication and BigQuery client factory."""

import os
import google.auth
from google.cloud import bigquery
from google.oauth2 import service_account
from google.auth.exceptions import DefaultCredentialsError


def get_bigquery_client(project_id: str = None, credentials_path: str = None) -> bigquery.Client:
    """Get a BigQuery client with proper authentication.

    Args:
        project_id: GCP project ID.
        credentials_path: Path to service account JSON credentials.

    Returns:
        Authenticated BigQuery client.
    """
    if credentials_path and os.path.exists(credentials_path):
        credentials = service_account.Credentials.from_service_account_file(credentials_path)
        return bigquery.Client(credentials=credentials, project=project_id)

    try:
        credentials, _ = google.auth.default()
        return bigquery.Client(credentials=credentials, project=project_id)
    except DefaultCredentialsError:
        return bigquery.Client(project=project_id)