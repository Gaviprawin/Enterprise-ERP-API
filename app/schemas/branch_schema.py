from pydantic import BaseModel, ConfigDict
from typing import Optional


class BranchCreate(BaseModel):
    company_id: int
    name: str
    city: str
    state: str


class BranchUpdate(BaseModel):
    company_id: Optional[int] = None
    name: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None


class BranchResponse(BaseModel):
    id: int
    company_id: int
    name: str
    city: str
    state: str

    model_config = ConfigDict(from_attributes=True)