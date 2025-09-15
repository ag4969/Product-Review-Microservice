from __future__ import annotations

import os
import socket
from datetime import datetime

from typing import Dict, List
from uuid import UUID

from fastapi import FastAPI, HTTPException
from fastapi import Query, Path
from typing import Optional

from models.product import ProductCreate, ProductRead, ProductUpdate
from models.review import ReviewCreate, ReviewRead, ReviewUpdate
from models.health import Health

port = int(os.environ.get("FASTAPIPORT", 8001))

# -----------------------------------------------------------------------------
# Fake in-memory "databases"
# -----------------------------------------------------------------------------
products: Dict[UUID, ProductRead] = {}
reviews: Dict[UUID, ReviewRead] = {}

app = FastAPI(
    title="Product/Review API",
    description="Simple FastAPI app with Product and Review models",
    version="0.1.0",
)

# -----------------------------------------------------------------------------
# Health endpoints
# -----------------------------------------------------------------------------

def make_health(echo: Optional[str], path_echo: Optional[str]=None) -> Health:
    return Health(
        status=200,
        status_message="OK",
        timestamp=datetime.utcnow().isoformat() + "Z",
        ip_address=socket.gethostbyname(socket.gethostname()),
        echo=echo,
        path_echo=path_echo
    )

@app.get("/health", response_model=Health)
def get_health_no_path(echo: str | None = Query(None, description="Optional echo string")):
    return make_health(echo=echo, path_echo=None)

@app.get("/health/{path_echo}", response_model=Health)
def get_health_with_path(
    path_echo: str = Path(..., description="Echo string from path"),
    echo: str | None = Query(None, description="Optional echo string from query"),
):
    return make_health(echo=echo, path_echo=path_echo)

# -----------------------------------------------------------------------------
# Review endpoints
# -----------------------------------------------------------------------------

@app.post("/reviews", response_model=ReviewRead)
def create_review(review: ReviewCreate) -> ReviewRead:
    """Create a new review."""
    review_read = ReviewRead(**review.model_dump())
    reviews[review_read.id] = review_read
    return review_read

@app.get("/reviews", response_model=List[ReviewRead])
def list_reviews() -> List[ReviewRead]:
    """List all reviews."""
    return list(reviews.values())

@app.get("/reviews/{review_id}", response_model=ReviewRead)
def get_review(review_id: UUID = Path(..., description="Review ID")) -> ReviewRead:
    """Get a specific review by ID."""
    if review_id not in reviews:
        raise HTTPException(status_code=404, detail="Review not found")
    return reviews[review_id]

@app.put("/reviews/{review_id}", response_model=ReviewRead)
def update_review(
    review_id: UUID = Path(..., description="Review ID"),
    review_update: ReviewUpdate = ...,
) -> ReviewRead:
    """Update a review."""
    if review_id not in reviews:
        raise HTTPException(status_code=404, detail="Review not found")
    
    existing_review = reviews[review_id]
    update_data = review_update.model_dump(exclude_unset=True)
    updated_review = existing_review.model_copy(update=update_data)
    updated_review.updated_at = datetime.utcnow()
    reviews[review_id] = updated_review
    return updated_review

@app.delete("/reviews/{review_id}")
def delete_review(review_id: UUID = Path(..., description="Review ID")):
    """Delete a review."""
    if review_id not in reviews:
        raise HTTPException(status_code=404, detail="Review not found")
    del reviews[review_id]
    return {"message": "Review deleted successfully"}

# -----------------------------------------------------------------------------
# Product endpoints
# -----------------------------------------------------------------------------

@app.post("/products", response_model=ProductRead)
def create_product(product: ProductCreate) -> ProductRead:
    """Create a new product."""
    product_read = ProductRead(**product.model_dump())
    products[product_read.id] = product_read
    return product_read

@app.get("/products", response_model=List[ProductRead])
def list_products() -> List[ProductRead]:
    """List all products."""
    return list(products.values())

@app.get("/products/{product_id}", response_model=ProductRead)
def get_product(product_id: UUID = Path(..., description="Product ID")) -> ProductRead:
    """Get a specific product by ID."""
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    return products[product_id]

@app.put("/products/{product_id}", response_model=ProductRead)
def update_product(
    product_id: UUID = Path(..., description="Product ID"),
    product_update: ProductUpdate = ...,
) -> ProductRead:
    """Update a product."""
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    
    existing_product = products[product_id]
    update_data = product_update.model_dump(exclude_unset=True)
    updated_product = existing_product.model_copy(update=update_data)
    updated_product.updated_at = datetime.utcnow()
    products[product_id] = updated_product
    return updated_product

@app.delete("/products/{product_id}")
def delete_product(product_id: UUID = Path(..., description="Product ID")):
    """Delete a product."""
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    del products[product_id]
    return {"message": "Product deleted successfully"}

# -----------------------------------------------------------------------------
# Root
# -----------------------------------------------------------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the Product/Review API. See /docs for OpenAPI UI."}

# -----------------------------------------------------------------------------
# Entrypoint for `python main2.py`
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main2:app", host="0.0.0.0", port=port, reload=True)