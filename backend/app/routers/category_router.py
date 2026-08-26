from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies.auth_dependencies import (
    get_db,
    get_current_user
)

from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse
)

from app.services.category_service import (
    create_category,
    get_categories,
    get_category,
    update_category,
    delete_category
)


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


# CREATE — ADMIN only
@router.post(
    "",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_category_api(
    category_data: CategoryCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return create_category(db, category_data)


# READ ALL — USER + ADMIN
@router.get(
    "",
    response_model=list[CategoryResponse]
)
def get_categories_api(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return get_categories(db)


# READ ONE — USER + ADMIN
@router.get(
    "/{category_id}",
    response_model=CategoryResponse
)
def get_category_api(
    category_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    category = get_category(db, category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return category


# UPDATE — ADMIN only
@router.put(
    "/{category_id}",
    response_model=CategoryResponse
)
def update_category_api(
    category_id: int,
    category_data: CategoryUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    category = update_category(
        db,
        category_id,
        category_data
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return category


# DELETE — ADMIN only
@router.delete(
    "/{category_id}"
)
def delete_category_api(
    category_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    category = delete_category(
        db,
        category_id
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return {
        "message": "Category deleted successfully"
    }