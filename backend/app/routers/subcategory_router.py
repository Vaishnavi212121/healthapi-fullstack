from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies.auth_dependencies import (
    get_db,
    get_current_user
)

from app.schemas.subcategory_schema import (
    SubcategoryCreate,
    SubcategoryUpdate,
    SubcategoryResponse
)

from app.services.subcategory_service import (
    create_subcategory,
    get_subcategories,
    get_subcategory,
    update_subcategory,
    delete_subcategory
)


router = APIRouter(
    prefix="/subcategories",
    tags=["Subcategories"]
)


@router.post(
    "",
    response_model=SubcategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_subcategory_api(
    subcategory_data: SubcategoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    subcategory = create_subcategory(
        db,
        subcategory_data
    )

    if subcategory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return subcategory


@router.get(
    "",
    response_model=list[SubcategoryResponse]
)
def get_subcategories_api(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_subcategories(db)


@router.get(
    "/{subcategory_id}",
    response_model=SubcategoryResponse
)
def get_subcategory_api(
    subcategory_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    subcategory = get_subcategory(
        db,
        subcategory_id
    )

    if subcategory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subcategory not found"
        )

    return subcategory


@router.put(
    "/{subcategory_id}",
    response_model=SubcategoryResponse
)
def update_subcategory_api(
    subcategory_id: int,
    subcategory_data: SubcategoryUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    subcategory = update_subcategory(
        db,
        subcategory_id,
        subcategory_data
    )

    if subcategory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subcategory or category not found"
        )

    return subcategory


@router.delete(
    "/{subcategory_id}"
)
def delete_subcategory_api(
    subcategory_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    subcategory = delete_subcategory(
        db,
        subcategory_id
    )

    if subcategory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subcategory not found"
        )

    return {
        "message": "Subcategory deleted successfully"
    }