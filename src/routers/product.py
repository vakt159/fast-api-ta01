from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.db import get_async_session
from src.crud.product import (
    get_product_by_id,
    create_product,
    update_product,
    delete_product,
)

from src.exceptions.product import (
    WrongIdException,
    ProductNotFoundException,
)

from src.schemas.product import (
    ProductResponseSchema,
    ProductCreateSchema,
)

router = APIRouter()


@router.get(
    "/product/{product_id}/",
    response_model=ProductResponseSchema,
    status_code=200,
)
async def get_product(
        product_id: int,
        db: AsyncSession = Depends(get_async_session),
):
    try:
        return await get_product_by_id(db, product_id)
    except (WrongIdException, ProductNotFoundException) as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post(
    "/product/",
    response_model=ProductResponseSchema,
    status_code=201,
)
async def create_product_endpoint(
        product_data: ProductCreateSchema,
        db: AsyncSession = Depends(get_async_session),
):
    return await create_product(db, product_data)


@router.put(
    "/product/{product_id}/",
    response_model=ProductResponseSchema,
    status_code=200,
)
async def update_product_endpoint(
        product_id: int,
        product_data: ProductCreateSchema,
        db: AsyncSession = Depends(get_async_session),
):
    try:
        return await update_product(db, product_id, product_data)
    except (WrongIdException, ProductNotFoundException) as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete(
    "/product/{product_id}/",
    status_code=204,
)
async def delete_product_endpoint(
        product_id: int,
        db: AsyncSession = Depends(get_async_session),
):
    try:
        await delete_product(db, product_id)
    except (WrongIdException, ProductNotFoundException) as e:
        raise HTTPException(status_code=404, detail=str(e))
