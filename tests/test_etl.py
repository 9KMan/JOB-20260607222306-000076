import pytest
from unittest.mock import MagicMock
from src.services.etl import ETLService

def test_transform_raw_data():
    mock_bq = MagicMock()
    etl = ETLService(mock_bq)
    records = [{'id': '1', 'text': 'test', 'source': 'api'}]
    transformed = etl.transform_raw_data(records)
    assert len(transformed) == 1
    assert 'length_category' in transformed[0]
    assert 'word_count' in transformed[0]
    assert 'char_count' in transformed[0]
    assert transformed[0]['length_category'] == 'short'
