from fastapi import FastAPI

from src.routers.product import router as product_router
from src.routers.category import router as category_router
app = FastAPI()


app.include_router(product_router)
app.include_router(category_router)