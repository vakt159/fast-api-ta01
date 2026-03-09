from sqlalchemy.ext.asyncio import AsyncSession

from src.exceptions.product import (
    WrongIdException,
    ProductNotFoundException,
)
from src.models.product import Product
from src.schemas import product


async def create_product(
    db: AsyncSession,
    product_schema: product.ProductCreateSchema,
):
    new_product = Product(
        name=product_schema.name,
        description=product_schema.description,
        price=product_schema.price,
        quantity=product_schema.quantity,
        category_id=product_schema.category_id,
    )

    db.add(new_product)
    await db.commit()
    await db.refresh(new_product)

    return new_product


async def get_product_by_id(
    db: AsyncSession,
    product_id: int,
):
    if product_id < 1:
        raise WrongIdException("Wrong id")

    result = await db.get(Product, product_id)

    if result is None:
        raise ProductNotFoundException(
            "Product with such id doesn't exist"
        )

    return result


async def update_product(
    db: AsyncSession,
    product_id: int,
    product_update: product.ProductCreateSchema,
):
    product_to_update = await get_product_by_id(db, product_id)

    update_data = product_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(product_to_update, field, value)

    await db.commit()
    await db.refresh(product_to_update)

    return product_to_update


async def delete_product(
    db: AsyncSession,
    product_id: int,
):
    product_to_delete = await get_product_by_id(db, product_id)

    await db.delete(product_to_delete)
    await db.commit()

    return product_to_delete
