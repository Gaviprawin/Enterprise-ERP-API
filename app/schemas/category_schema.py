from datetime import datetime

from pydantic import BaseModel


class CategoryBase(BaseModel):

    company_id: int
    name: str
    description: str | None = None
    is_active: bool = True


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):

    company_id: int | None = None
    name: str | None = None
    description: str | None = None
    is_active: bool | None = None


class CategoryResponse(CategoryBase):

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }