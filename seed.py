from faker import Faker
import random
from datetime import datetime, timedelta

from database import SessionLocal
from models import Product

fake = Faker()
categories = [
    "Electronics",
    "Books",
    "Clothing",
    "Sports",
    "Home"
]

def create_product():
    return Product(
        name=f"{fake.word().title()} {fake.word().title()}",
        category=random.choice(categories),
        price=round(random.uniform(100, 100000), 2),
        description=fake.sentence(),
        created_at=datetime.now(),
        updated_at=datetime.now()
    )

def seed_database():
    db = SessionLocal()

    BATCH_SIZE = 5000
    TOTAL_PRODUCTS = 200000

    for start in range(0, TOTAL_PRODUCTS, BATCH_SIZE):

        products = []

        for _ in range(BATCH_SIZE):

            created_at = datetime.now() - timedelta(
                days=random.randint(0, 365)
            )

            updated_at = created_at + timedelta(
                days=random.randint(0, 30)
            )

            products.append(
                Product(
                    name=f"{fake.word().title()} {fake.word().title()}",
                    description=fake.sentence(),
                    category=random.choice(categories),
                    price=round(random.uniform(100, 100000), 2),
                    created_at=created_at,
                    updated_at=updated_at,
                )
            )

        db.bulk_save_objects(products)
        db.commit()

        print(f"Inserted {start + BATCH_SIZE} products...")

    db.close()

    print("Finished inserting 200000 products!")

if __name__ == "__main__":
    seed_database()