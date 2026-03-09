from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.db import get_async_session
from src.crud.category import create_category
from src.schemas.category import CategoryResponseSchema, CategoryCreateSchema

router = APIRouter()

@router.post(
    "/category/",
    response_model=CategoryResponseSchema,
    status_code=201,
)
async def create_category_endpoint(
    category_data: CategoryCreateSchema,
    db: AsyncSession = Depends(get_async_session),
):
    return await create_category(db, category_data)