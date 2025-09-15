from __future__ import annotations

from typing import Optional, List, Annotated
from uuid import UUID, uuid4
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field, StringConstraints

from .review import ReviewBase

# Product SKU: 3-10 alphanumeric characters
ProductSKU = Annotated[str, StringConstraints(pattern=r"^[A-Z0-9]{3,10}$")]


class ProductBase(BaseModel):
    sku: ProductSKU = Field(
        ...,
        description="Product SKU (3-10 uppercase letters/numbers).",
        json_schema_extra={"example": "ABC123"},
    )
    name: str = Field(
        ...,
        description="Product name.",
        json_schema_extra={"example": "Wireless Bluetooth Headphones"},
    )
    description: str = Field(
        ...,
        description="Product description.",
        json_schema_extra={"example": "High-quality wireless headphones with noise cancellation"},
    )
    price: Decimal = Field(
        ...,
        description="Product price in USD.",
        json_schema_extra={"example": "99.99"},
    )
    category: str = Field(
        ...,
        description="Product category.",
        json_schema_extra={"example": "Electronics"},
    )
    brand: str = Field(
        ...,
        description="Product brand.",
        json_schema_extra={"example": "TechSound"},
    )
    stock_quantity: int = Field(
        ...,
        description="Available stock quantity.",
        json_schema_extra={"example": 50},
    )
    rating: Optional[float] = Field(
        None,
        description="Average customer rating (0.0-5.0).",
        json_schema_extra={"example": 4.5},
    )

    # Embed reviews (each with persistent ID)
    reviews: List[ReviewBase] = Field(
        default_factory=list,
        description="Reviews for this product (each carries a persistent Review ID).",
        json_schema_extra={
            "example": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "rating": 5,
                    "comment": "Excellent sound quality!",
                    "reviewer_name": "John Doe",
                    "verified_purchase": True,
                }
            ]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "sku": "ABC123",
                    "name": "Wireless Bluetooth Headphones",
                    "description": "High-quality wireless headphones with noise cancellation",
                    "price": "99.99",
                    "category": "Electronics",
                    "brand": "TechSound",
                    "stock_quantity": 50,
                    "rating": 4.5,
                    "reviews": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "rating": 5,
                            "comment": "Excellent sound quality!",
                            "reviewer_name": "John Doe",
                            "verified_purchase": True,
                        }
                    ],
                }
            ]
        }
    }


class ProductCreate(ProductBase):
    """Creation payload for a Product."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "sku": "XYZ789",
                    "name": "Smart Fitness Watch",
                    "description": "Advanced fitness tracking with heart rate monitor",
                    "price": "199.99",
                    "category": "Wearables",
                    "brand": "FitTech",
                    "stock_quantity": 25,
                    "rating": 4.2,
                    "reviews": [
                        {
                            "id": "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa",
                            "rating": 4,
                            "comment": "Great features, battery could be better",
                            "reviewer_name": "Jane Smith",
                            "verified_purchase": True,
                        }
                    ],
                }
            ]
        }
    }


class ProductUpdate(BaseModel):
    """Partial update for a Product; supply only fields to change."""
    sku: Optional[ProductSKU] = Field(
        None, description="Product SKU.", json_schema_extra={"example": "ABC124"}
    )
    name: Optional[str] = Field(None, json_schema_extra={"example": "Premium Wireless Headphones"})
    description: Optional[str] = Field(None, json_schema_extra={"example": "Updated description"})
    price: Optional[Decimal] = Field(None, json_schema_extra={"example": "109.99"})
    category: Optional[str] = Field(None, json_schema_extra={"example": "Audio"})
    brand: Optional[str] = Field(None, json_schema_extra={"example": "TechSound Pro"})
    stock_quantity: Optional[int] = Field(None, json_schema_extra={"example": 75})
    rating: Optional[float] = Field(None, json_schema_extra={"example": 4.7})
    reviews: Optional[List[ReviewBase]] = Field(
        None,
        description="Replace the entire set of reviews with this list.",
        json_schema_extra={
            "example": [
                {
                    "id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                    "rating": 5,
                    "comment": "Amazing product!",
                    "reviewer_name": "Alice Johnson",
                    "verified_purchase": True,
                }
            ]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"name": "Premium Wireless Headphones", "price": "109.99"},
                {"stock_quantity": 75},
                {
                    "reviews": [
                        {
                            "id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                            "rating": 5,
                            "comment": "Amazing product!",
                            "reviewer_name": "Alice Johnson",
                            "verified_purchase": True,
                        }
                    ]
                },
            ]
        }
    }


class ProductRead(ProductBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Product ID.",
        json_schema_extra={"example": "99999999-9999-4999-8999-999999999999"},
    )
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

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "99999999-9999-4999-8999-999999999999",
                    "sku": "ABC123",
                    "name": "Wireless Bluetooth Headphones",
                    "description": "High-quality wireless headphones with noise cancellation",
                    "price": "99.99",
                    "category": "Electronics",
                    "brand": "TechSound",
                    "stock_quantity": 50,
                    "rating": 4.5,
                    "reviews": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "rating": 5,
                            "comment": "Excellent sound quality!",
                            "reviewer_name": "John Doe",
                            "verified_purchase": True,
                        }
                    ],
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
    