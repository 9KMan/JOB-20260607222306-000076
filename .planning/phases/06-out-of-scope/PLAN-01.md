# Plan 6: Out of Scope & Configuration

## Objective
Create configuration files, environment management, and documentation of what is out of scope.

## Context
Document out-of-scope items (Looker Studio dashboard itself, GCP account setup, scraping tool auth).
Create deployment configuration, CI/CD pipeline, and monitoring setup.

## Deliverables
Write the following files:

### file:OUT_OF_SCOPE.md
```markdown
# Out of Scope

The following are NOT included in this project:

1. **Looker Studio Dashboard Creation** — Configuration of Looker Studio reports, charts, and data source connections. The pipeline provides BigQuery data; dashboard setup is client responsibility.

2. **GCP Account Setup** — GCP project creation, billing setup, API enablement. Client must provision GCP project before deployment.

3. **Scraping Tool Authentication** — Site-specific auth, CAPTCHAs, or anti-bot measures for web scraping sources.

4. **Real-time Streaming** — Kafka/Pubsub-based streaming; this is batch ETL every 12 hours.

5. **Multi-tenancy** — Separate data isolation per client; single-project deployment only.

6. **Mobile App** — No mobile client is part of this scope.

7. **Custom ML Model Training** — Using pre-built models for tagging; no custom model fine-tuning.
```

### file:.github/workflows/ci.yml
```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: pip install pytest pytest-asyncio
      - run: pytest tests/ -v
```

### file:pytest.ini
```ini
[pytest]
testpaths = tests
asyncio_mode = auto
python_files = test_*.py
python_functions = test_*
```

### file:src/__main__.py
```python
from .api.main import app

if __name__ == "__main__":
    import uvicorn
    from .config import API_PORT
    uvicorn.run(app, host="0.0.0.0", port=API_PORT)
```

## Notes
Commit with message "feat(PLAN-06): out of scope docs, CI/CD pipeline, and configuration".