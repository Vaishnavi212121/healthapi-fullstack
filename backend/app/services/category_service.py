from sqlalchemy.orm import Session

from app.models.category_model import Category
from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate
)


def create_category(
    db: Session,
    category_data: CategoryCreate
):
    category = Category(
        name=category_data.name,
        description=category_data.description
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return category


def get_categories(db: Session):
    return db.query(Category).all()


def get_category(
    db: Session,
    category_id: int
):
    return db.query(Category).filter(
        Category.id == category_id
    ).first()


def update_category(
    db: Session,
    category_id: int,
    category_data: CategoryUpdate
):
    category = get_category(db, category_id)

    if category is None:
        return None

    if category_data.name is not None:
        category.name = category_data.name

    if category_data.description is not None:
        category.description = category_data.description

    db.commit()
    db.refresh(category)

    return category


def delete_category(
    db: Session,
    category_id: int
):
    category = get_category(db, category_id)

    if category is None:
        return None

    db.delete(category)
    db.commit()

    return category