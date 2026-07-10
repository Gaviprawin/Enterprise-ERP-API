from pydantic import BaseModel, EmailStr


class VendorBase(BaseModel):

    company_id: int
    name: str
    contact_person: str
    email: EmailStr
    phone: str
    address: str | None = None
    gst_number: str | None = None
    is_active: bool = True


class VendorCreate(VendorBase):
    pass


class VendorUpdate(BaseModel):

    company_id: int | None = None
    name: str | None = None
    contact_person: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    address: str | None = None
    gst_number: str | None = None
    is_active: bool | None = None


class VendorResponse(VendorBase):

    id: int

    model_config = {
        "from_attributes": True
    }