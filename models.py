from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base
from sqlalchemy import Index
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True,nullable=False)
    description = Column(String, nullable=False)
    category = Column(String, nullable=False, index=True)
    price = Column(Float, nullable=False)
    created_at = Column(DateTime, nullable=False, index=True)
    updated_at = Column(DateTime, nullable=False, index=True)
Index(
    "idx_updated_id",
    Product.updated_at.desc(),
    Product.id.desc()
)