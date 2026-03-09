import datetime

from pydantic import BaseModel, ConfigDict


class ProductBaseSchema(BaseModel):
    name: str
    description: str
    price: float
    quantity: int
    category_id: int


class ProductCreateSchema(ProductBaseSchema):
    pass


class ProductResponseSchema(ProductBaseSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime.datetime
