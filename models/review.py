from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field


class ReviewBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Persistent Review ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    rating: int = Field(
        ...,
        description="Review rating (1-5 stars).",
        ge=1,
        le=5,
        json_schema_extra={"example": 5},
    )
    comment: Optional[str] = Field(
        None,
        description="Review comment text.",
        json_schema_extra={"example": "Great product!"},
    )
    reviewer_name: str = Field(
        ...,
        description="Name of the reviewer.",
        json_schema_extra={"example": "John Doe"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "rating": 5,
                    "comment": "Great product, can do better on the long term sustainability and packaging!",
                    "reviewer_name": "John Paul",
                }
            ]
        }
    }


class ReviewCreate(ReviewBase):
    """Creation payload; ID is generated server-side but present in the base model."""
    pass


class ReviewUpdate(BaseModel):
    """Partial update; review ID is taken from the path, not the body."""
    rating: Optional[int] = Field(
        None, 
        description="Review rating (1-5 stars).", 
        ge=1,
        le=5,
    )
    comment: Optional[str] = Field(None, description="Review comment text.")
    reviewer_name: Optional[str] = Field(None, description="Name of the reviewer.")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"rating": 4, "comment": "Updated comment"},
                {"rating": 5},
            ]
        }
    }


class ReviewRead(ReviewBase):
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )