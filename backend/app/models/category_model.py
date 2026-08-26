from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Category(Base):
    __tablename__ = "category"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=True)

    products = relationship(
        "Product",
        back_populates="category"
    )

    subcategories = relationship(
    "Subcategory",
    back_populates="category",
    cascade="all, delete-orphan"
)