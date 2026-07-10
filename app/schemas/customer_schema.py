from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr


class CustomerCreate(BaseModel):

    company_name: str
    contact_person: str

    email: EmailStr
    phone: str

    gst_number: Optional[str] = None

    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None


class CustomerUpdate(BaseModel):

    company_name: Optional[str] = None
    contact_person: Optional[str] = None

    email: Optional[EmailStr] = None
    phone: Optional[str] = None

    gst_number: Optional[str] = None

    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None

    status: Optional[str] = None


class CustomerResponse(BaseModel):

    id: int

    customer_code: str

    company_name: str
    contact_person: str

    email: EmailStr
    phone: str

    gst_number: Optional[str]

    address: Optional[str]
    city: Optional[str]
    state: Optional[str]
    country: Optional[str]

    status: str

    model_config = ConfigDict(from_attributes=True)