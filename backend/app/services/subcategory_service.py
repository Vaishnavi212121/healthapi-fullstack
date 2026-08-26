from sqlalchemy.orm import Session

from app.models.subcategory_model import Subcategory
from app.models.category_model import Category

from app.schemas.subcategory_schema import (
    SubcategoryCreate,
    SubcategoryUpdate
)


def create_subcategory(
    db: Session,
    subcategory_data: SubcategoryCreate
):
    category = db.query(Category).filter(
        Category.id == subcategory_data.category_id
    ).first()

    if category is None:
        return None

    subcategory = Subcategory(
        name=subcategory_data.name,
        description=subcategory_data.description,
        category_id=subcategory_data.category_id
    )

    db.add(subcategory)
    db.commit()
    db.refresh(subcategory)

    return subcategory


def get_subcategories(db: Session):
    return db.query(Subcategory).all()


def get_subcategory(
    db: Session,
    subcategory_id: int
):
    return db.query(Subcategory).filter(
        Subcategory.id == subcategory_id
    ).first()


def update_subcategory(
    db: Session,
    subcategory_id: int,
    subcategory_data: SubcategoryUpdate
):
    subcategory = get_subcategory(
        db,
        subcategory_id
    )

    if subcategory is None:
        return None

    if subcategory_data.category_id is not None:

        category = db.query(Category).filter(
            Category.id == subcategory_data.category_id
        ).first()

        if category is None:
            return None

        subcategory.category_id = (
            subcategory_data.category_id
        )

    if subcategory_data.name is not None:
        subcategory.name = subcategory_data.name

    if subcategory_data.description is not None:
        subcategory.description = (
            subcategory_data.description
        )

    db.commit()
    db.refresh(subcategory)

    return subcategory


def delete_subcategory(
    db: Session,
    subcategory_id: int
):
    subcategory = get_subcategory(
        db,
        subcategory_id
    )

    if subcategory is None:
        return None

    db.delete(subcategory)
    db.commit()

    return subcategory