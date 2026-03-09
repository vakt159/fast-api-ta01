from sqlalchemy.ext.asyncio import AsyncSession

from src.models.category import Category
from src.schemas import category


async def create_category(
    db: AsyncSession,
    category_data: category.CategoryCreateSchema,
):
    new_category = Category(name=category_data.name)

    db.add(new_category)
    await db.commit()
    await db.refresh(new_category)

    return new_category