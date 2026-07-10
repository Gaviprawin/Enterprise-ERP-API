from pydantic import BaseModel, ConfigDict
from typing import Optional


class DepartmentCreate(BaseModel):
    branch_id: int
    name: str


class DepartmentUpdate(BaseModel):
    branch_id: Optional[int] = None
    name: Optional[str] = None


class DepartmentResponse(BaseModel):
    id: int
    branch_id: int
    name: str

    model_config = ConfigDict(from_attributes=True)