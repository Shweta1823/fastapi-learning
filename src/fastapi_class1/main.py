from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi_class1.db import Base, engine
from fastapi_class1.routers import tasks_routes

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Task API - Class 3", lifespan=lifespan)
app.include_router(tasks_routes.router, prefix="/api/v1")


# Problem Statement:
## You are tasked with creating a RESTful API for managing orders using FastAPI and SQLAlchemy.

### INPUT:
{
    "price": 300,
    "product": "Laptop",
    "quantity": 2,
}

### OUTPUT:
{
    "id": 1,
    "product": "Laptop",
    "quantity": 2,
    "price_per_unit": 300,
    "total_price": 600,
    "order_id": "order_12345", # 5 digit unique order id (Only numbers are stored in db)
    "order_date": "2023-08-15T10:30:00Z", # ISO 8601 format
}

### Add pagination for gets

## Make full CRUD API for orders with the following endpoints:
### 1. Create Order: POST /api/v1/orders
### 2. Get Order by ID: GET /api/v1/orders/{order_id}
### 3. Update Order by ID: PUT /api/v1/orders/{order_id}
### 4. Delete Order by ID: DELETE /api/v1/orders/{order_id}








# domain = "techicious.com" 

# Module = ["orders", "products", "customers", "inventory", "shipping", "billing", "analytics", "support", "marketing", "reviews"]

# api = {
#     "domain": domain,
#     "modules": "orders",
#     "path": "/api/v1/<module>/<functionality>",
# }