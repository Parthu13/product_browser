# Product Browser Backend

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Faker

## Features

- Browse 200000 products
- Cursor Pagination
- Category Filtering
- Sorted by updated_at descending
- Bulk seed generation
- Batch inserts (5000 rows)

## Database

PostgreSQL

## Why Cursor Pagination?

Offset pagination can produce duplicate or skipped products if new products are inserted while browsing.

Cursor pagination solves this by continuing after the last seen product using updated_at and id.

## Performance

- Batch insert of 5000 rows
- SQLAlchemy bulk_save_objects()
- Composite index on (updated_at, id)

## Future Improvements

- JWT Authentication
- Redis Cache
- Async SQLAlchemy
- Docker