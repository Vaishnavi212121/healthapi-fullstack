from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Product(Base):
    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String,unique=True,nullable=False,index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    brand = Column(String,nullable=True)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
    category_id = Column(Integer,ForeignKey("category.id"), nullable=False)
    subcategory_id = Column(Integer,ForeignKey("subcategory.id"),nullable=True)
    status = Column(String,nullable=False,default="ACTIVE")
    
    category = relationship(
        "Category",
        back_populates="products"
    )

    subcategory = relationship(
        "Subcategory",
         back_populates="products"
    )