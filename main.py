from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from datetime import datetime
from database import Base, engine, SessionLocal
from models import Product

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Backend is working"}

@app.get("/products")
def get_products(
    category: str | None = None,
    cursor_updated_at: datetime | None = None,
    cursor_id: int | None = None,
    db: Session = Depends(get_db),
):

    query = db.query(Product)

    if category:
        query = query.filter(Product.category == category)

    query = query.order_by(
        Product.updated_at.desc(),
        Product.id.desc()
    )

    if cursor_updated_at and cursor_id:
        query = query.filter(
            or_(
                Product.updated_at < cursor_updated_at,
                and_(
                    Product.updated_at == cursor_updated_at,
                    Product.id < cursor_id
                )
            )
        )

    products = query.limit(20).all()

    return products