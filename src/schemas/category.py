from pydantic import BaseModel, ConfigDict


class CategoryCreateSchema(BaseModel):
    name: str

class CategoryResponseSchema(CategoryCreateSchema):
    model_config = ConfigDict(from_attributes=True)
    id: int
