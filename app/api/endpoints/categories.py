from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.auth import require_admin, get_current_user
from app.db.database import get_db
from app.db.models import Category, Product, User
from app.schemas.schemas import CategoryResponse

router = APIRouter()

@router.get("/", response_model=List[CategoryResponse])
def get_categories(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Get all categories with product count (Admin only)"""
    categories = db.query(Category).all()
    
    # Add product count to each category
    result = []
    for category in categories:
        product_count = db.query(Product).filter(Product.category_id == category.id).count()
        category_dict = {
            "id": category.id,
            "name": category.name,
            "description": category.description,
            "created_at": category.created_at,
            "product_count": product_count
        }
        result.append(category_dict)
    
    return result