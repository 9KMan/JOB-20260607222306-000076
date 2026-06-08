"""ETL service for data transformation and loading."""

from typing import List, Dict


class ETLService:
    """Service for ETL operations on BigQuery data."""

    def __init__(self, bq_client):
        """Initialize ETLService.

        Args:
            bq_client: BigQuery client instance.
        """
        self.bq_client = bq_client

    def transform_raw_data(self, records: List[dict]) -> List[dict]:
        """Transform raw data records by computing derived fields.

        Args:
            records: List of raw record dictionaries.

        Returns:
            List of transformed records with computed fields.
        """
        transformed = []
        for record in records:
            text = record.get('text', '')
            text_len = len(text)

            if text_len < 100:
                length_category = 'short'
            elif text_len < 500:
                length_category = 'medium'
            else:
                length_category = 'long'

            transformed.append({
                **record,
                'length_category': length_category,
                'word_count': len(text.split()),
                'char_count': text_len
            })
        return transformed

    def run_etl(self, dataset: str, table: str, limit: int = 1000) -> int:
        """Run ETL pipeline: query, transform, and load data.

        Args:
            dataset: BigQuery dataset name.
            table: BigQuery table name.
            limit: Maximum number of records to process.

        Returns:
            Number of records processed.
        """
        records = self.bq_client.query_unprocessed(dataset, table, limit)
        if not records:
            return 0

        transformed = self.transform_raw_data(records)
        self.bq_client.load_table(dataset, table, transformed)
        return len(transformed)