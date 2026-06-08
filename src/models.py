"""Data models for BigQuery tables."""

from datetime import datetime
from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field


class LengthCategory(str, Enum):
    """Categorization of text by character length."""

    SHORT = "short" # < 100 chars
    MEDIUM = "medium"    # 100-500 chars
    LONG = "long"        # 500-1000 chars
    XLARGE = "xlarge"    # > 1000 chars


class ProcessingStatus(str, Enum):
    """Job processing status."""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class RawDataRecord(BaseModel):
    """Raw data record stored in BigQuery."""

    id: str = Field(..., description="Unique record identifier")
    text: str = Field(..., description="Raw text content")
    source: str = Field(..., description="Data source origin")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Additional metadata as JSON")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Record creation timestamp")
    processed: bool = Field(default=False, description="Whether the record has been processed")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    partition_date: datetime = Field(..., description="Date used for table partitioning")
    length_category: LengthCategory = Field(..., description="Text length category classification")

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat(),
        }


class JobRecord(BaseModel):
    """Job execution record stored in BigQuery."""

    job_id: str = Field(..., description="Unique job identifier")
    status: ProcessingStatus = Field(default=ProcessingStatus.PENDING, description="Current job status")
    rows_processed: int = Field(default=0, description="Number of rows processed by this job")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Job creation timestamp")
    completed_at: Optional[datetime] = Field(None, description="Job completion timestamp")

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat(),
        }


class DataTag(BaseModel):
    """Tag applied to raw data records."""

    id: str = Field(..., description="Unique tag identifier")
    record_id: str = Field(..., description="Reference to RawDataRecord.id")
    tag: str = Field(..., description="Tag value or label")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Tag confidence score")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Tag creation timestamp")

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat(),
        }
