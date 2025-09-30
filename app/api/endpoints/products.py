import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.auth import get_current_user
from app.db.database import get_db
from app.db.models import Product, Category, User
from app.schemas.schemas import ProductCreate, ProductResponse

router = APIRouter()

@router.post("/", response_model=dict)
def create_product(
    product_data: ProductCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new product"""
    # Check if category exists
    category = db.query(Category).filter(Category.id == product_data.category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Convert colors and tags to JSON strings for storage
    colors_json = json.dumps(product_data.colors)
    tags_json = json.dumps(product_data.tags) if product_data.tags else json.dumps([])
    
    # Create product
    db_product = Product(
        name=product_data.name,
        price=product_data.price,
        colors=colors_json,
        tags=tags_json,
        category_id=product_data.category_id
    )
    
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    return {"message": "Product created successfully", "product_id": db_product.id}

@router.get("/", response_model=List[ProductResponse])
def get_products(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all products"""
    products = db.query(Product).join(Category).all()
    
    result = []
    for product in products:
        # Parse JSON strings back to lists
        colors = json.loads(product.colors) if product.colors else []
        tags = json.loads(product.tags) if product.tags else []
        
        product_dict = {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "colors": colors,
            "tags": tags,
            "category_id": product.category_id,
            "category_name": product.category.name,
            "created_at": product.created_at
        }
        result.append(product_dict)
    
    return result

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a product by ID"""
    # Check if product exists
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Delete the product
    db.delete(product)
    db.commit()
    
    return {"message": "Product deleted successfully"}