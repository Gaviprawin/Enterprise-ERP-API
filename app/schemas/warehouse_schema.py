from pydantic import BaseModel, ConfigDict


class WarehouseCreate(BaseModel):

    name: str
    code: str
    location: str
    manager: str | None = None
    contact_number: str | None = None
    status: str = "ACTIVE"


class WarehouseUpdate(BaseModel):

    name: str
    code: str
    location: str
    manager: str | None = None
    contact_number: str | None = None
    status: str


class WarehouseResponse(BaseModel):

    id: int
    name: str
    code: str
    location: str
    manager: str | None
    contact_number: str | None
    status: str

    model_config = ConfigDict(
        from_attributes=True
    )