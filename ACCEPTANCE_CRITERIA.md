# Acceptance Criteria

## Functional Requirements
- [ ] API server starts and responds to /health
- [ ] POST /webhook/ingest accepts JSON and stores in BigQuery
- [ ] GET /data returns BigQuery records with optional source filter
- [ ] ETL transforms unprocessed records and marks them processed
- [ ] Scheduled ETL runs every 12 hours
- [ ] BigQuery schema has all required fields

## Non-Functional
- [ ] pytest tests/ passes
- [ ] Dockerfile builds
- [ ] docker-compose up works
- [ ] No hardcoded credentials; all via .env
- [ ] README has Business Problem Solved section

Run: pytest tests/ -v && python run_pipeline.py
