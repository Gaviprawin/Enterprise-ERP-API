from pydantic import BaseModel, ConfigDict
from typing import Optional


class TeamCreate(BaseModel):
    department_id: int
    name: str
    description: Optional[str] = None


class TeamUpdate(BaseModel):
    department_id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None


class TeamResponse(BaseModel):
    id: int
    department_id: int
    name: str
    description: Optional[str]

    model_config = ConfigDict(from_attributes=True)