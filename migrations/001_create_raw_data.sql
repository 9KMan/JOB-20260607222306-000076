-- Migration 001: Create raw_data table
-- Partitioned by partition_date, clustered by source

CREATE TABLE IF NOT EXISTS `{project_id}.{dataset}.raw_data`
(
    id              STRING      NOT NULL,
    text            STRING      NOT NULL,
    source          STRING      NOT NULL,
    metadata        JSON,
    created_at      TIMESTAMP   NOT NULL,
    processed       BOOL        NOT NULL DEFAULT FALSE,
    updated_at      TIMESTAMP,
    partition_date  DATE NOT NULL,
    length_category STRING NOT NULL
)
PARTITION BY DATE(partition_date)
CLUSTER BY source
OPTIONS (
    description = "Raw data records for text processing pipeline"
);
