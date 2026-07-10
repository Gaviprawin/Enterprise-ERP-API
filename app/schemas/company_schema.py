from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional


class CompanyCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str


class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    is_active: Optional[bool] = None


class CompanyResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    address: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)