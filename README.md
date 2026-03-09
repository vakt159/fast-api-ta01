# Product Management API

A simple Product Management System using FastAPI, SQLalchemy, Alembic, and Pydantic

------------------------------------------------------------------------

# Environment Configuration

Create `.env` file.

Example:

    POSTGRES_HOST=db
    POSTGRES_DB_PORT=5432
    POSTGRES_USER=postgres
    POSTGRES_PASSWORD=postgres
    POSTGRES_DB=products

------------------------------------------------------------------------

# Running the Application

Build and start containers:

    docker-compose up --build

Startup process:

1.  PostgreSQL container starts
2.  Alembic applies migrations
3.  FastAPI application starts

API will be available at:

    http://localhost:8000

------------------------------------------------------------------------

# API Documentation

Swagger UI:

    http://localhost:8000/docs

------------------------------------------------------------------------

# API Endpoints

## Products

Create product

    POST /product/

Example request:

``` json
{
  "name": "Laptop",
  "description": "Gaming laptop",
  "price": 1200,
  "quantity": 5,
  "category_id": 1
}
```

Get product

    GET /product/{product_id}/

Update product

    PUT /product/{product_id}/

Delete product

    DELETE /product/{product_id}/

------------------------------------------------------------------------

## Categories

Create category

    POST /category/

Example request:

``` json
{
  "name": "Electronics"
}
```

------------------------------------------------------------------------

# Stop the Application

    docker-compose down

Remove database volume:

    docker-compose down -v
