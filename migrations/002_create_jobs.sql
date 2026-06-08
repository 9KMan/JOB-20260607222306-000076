-- Migration 002: Create jobs table

CREATE TABLE IF NOT EXISTS `{project_id}.{dataset}.jobs`
(
    job_id          STRING      NOT NULL,
    status          STRING      NOT NULL DEFAULT 'pending',
    rows_processed  INT64       NOT NULL DEFAULT 0,
    created_at      TIMESTAMP   NOT NULL,
    completed_at    TIMESTAMP
)
OPTIONS (
    description = "Job execution records for data processing pipeline"
);
