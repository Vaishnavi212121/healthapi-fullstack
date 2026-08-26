from pydantic import BaseModel
from typing import Literal

class ProductCreate(BaseModel):
    sku: str
    name: str
    description: str | None = None
    brand: str | None = None
    price: float
    quantity: int
    category_id: int
    subcategory_id: int
    status: str = "ACTIVE"

class ProductUpdate(BaseModel):
    sku: str | None = None
    name: str | None = None
    description: str | None = None
    brand: str | None = None
    price: float | None = None
    quantity: int | None = None
    category_id: int | None = None
    subcategory_id: int | None = None
    status: Literal["ACTIVE", "INACTIVE"] | None = None

class ProductResponse(BaseModel):
    id: int
    sku: str
    name: str
    description: str | None
    brand: str | None
    price: float
    quantity: int
    category_id: int
    subcategory_id: int | None
    status: str

    category_name: str | None = None
    subcategory_name: str | None = None

    class Config:
        from_attributes = True