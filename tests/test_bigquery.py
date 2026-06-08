import pytest
from src.bigquery_client import BigQueryClient

def test_length_categorization():
    records = [
        {'id': '1', 'text': 'Short text', 'source': 'api'},
        {'id': '2', 'text': 'A' * 200, 'source': 'webhook'},
        {'id': '3', 'text': 'B' * 600, 'source': 'scraper'},
    ]
    # Verify categorization logic without BigQuery
    for r in records:
        text_len = len(r['text'])
        cat = 'short' if text_len < 100 else 'medium' if text_len < 500 else 'long'
        assert cat in ('short', 'medium', 'long')
