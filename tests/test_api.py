import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'healthy'

def test_ingest_webhook():
    payload = {'source': 'test_api', 'text': 'Sample data', 'metadata': {'key': 'value'}}
    response = client.post('/webhook/ingest', json=payload)
    assert response.status_code == 200
    assert response.json()['status'] == 'accepted'

def test_list_jobs():
    response = client.get('/jobs')
    assert response.status_code == 200
    assert 'jobs' in response.json()

def test_get_data():
    response = client.get('/data')
    assert response.status_code == 200
    assert 'data' in response.json()
