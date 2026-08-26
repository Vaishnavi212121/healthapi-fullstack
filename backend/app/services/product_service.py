from sqlalchemy.orm import Session

from app.models.product_model import Product
from app.models.category_model import Category
from app.models.subcategory_model import Subcategory

from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate
)

def product_to_response(product):
    return {
        "id": product.id,
        "sku": product.sku,
        "name": product.name,
        "description": product.description,
        "brand": product.brand,
        "price": product.price,
        "quantity": product.quantity,
        "category_id": product.category_id,
        "subcategory_id": product.subcategory_id,
        "status": product.status,
        "category_name": (
            product.category.name
            if product.category
            else None
        ),
        "subcategory_name": (
            product.subcategory.name
            if product.subcategory
            else None
        )
    }

def create_product(
    db: Session,
    product_data: ProductCreate
):
    category = db.query(Category).filter(
        Category.id == product_data.category_id
    ).first()

    if category is None:
        return None

    subcategory = db.query(Subcategory).filter(
        Subcategory.id == product_data.subcategory_id,
        Subcategory.category_id == product_data.category_id
    ).first()

    if subcategory is None:
        return None

    product = Product(
        sku=product_data.sku,
        name=product_data.name,
        description=product_data.description,
        brand=product_data.brand,
        price=product_data.price,
        quantity=product_data.quantity,
        category_id=product_data.category_id,
        subcategory_id=product_data.subcategory_id,
        status=product_data.status
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def get_products(
    db: Session,
    search: str | None = None,
    category_id: int | None = None,
    subcategory_id: int | None = None,
    status: str | None = None
):
    query = db.query(Product)

    if search:
        search_value = f"%{search}%"

        query = query.filter(
            (Product.name.ilike(search_value)) |
            (Product.sku.ilike(search_value)) |
            (Product.brand.ilike(search_value))
        )

    if category_id is not None:
        query = query.filter(
            Product.category_id == category_id
        )
        
    if subcategory_id is not None:
        query = query.filter(
            Product.subcategory_id == subcategory_id
        )

    if status:
        query = query.filter(
            Product.status == status
        )

    products = query.all()

    return [
      product_to_response(product)
       for product in products
    ]


def get_product(
    db: Session,
    product_id: int
):
    return db.query(Product).filter(
        Product.id == product_id
    ).first()

def update_product(
    db: Session,
    product_id: int,
    product_data: ProductUpdate
):
    product = get_product(db, product_id)

    if product is None:
        return None

    if product_data.category_id is not None:
        category = db.query(Category).filter(
            Category.id == product_data.category_id
        ).first()

        if category is None:
            return None

        product.category_id = product_data.category_id

    if product_data.subcategory_id is not None:

        category_id = (
            product_data.category_id
            if product_data.category_id is not None
            else product.category_id
        )

        subcategory = db.query(Subcategory).filter(
            Subcategory.id == product_data.subcategory_id,
            Subcategory.category_id == category_id
        ).first()

        if subcategory is None:
            return None

        product.subcategory_id = product_data.subcategory_id

    if product_data.sku is not None:
        product.sku = product_data.sku

    if product_data.name is not None:
        product.name = product_data.name

    if product_data.description is not None:
        product.description = product_data.description

    if product_data.brand is not None:
        product.brand = product_data.brand

    if product_data.price is not None:
        product.price = product_data.price

    if product_data.quantity is not None:
        product.quantity = product_data.quantity

    if product_data.status is not None:
        product.status = product_data.status

    db.commit()
    db.refresh(product)

    return product


def delete_product(
    db: Session,
    product_id: int
):
    product = get_product(db, product_id)

    if product is None:
        return None

    db.delete(product)
    db.commit()

    return product