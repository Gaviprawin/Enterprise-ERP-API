from pydantic import BaseModel, ConfigDict


class BarcodeCreate(BaseModel):

    product_id: int
    barcode: str
    barcode_type: str = "CODE128"


class BarcodeUpdate(BaseModel):

    product_id: int
    barcode: str
    barcode_type: str


class BarcodeResponse(BaseModel):

    id: int
    product_id: int
    barcode: str
    barcode_type: str

    model_config = ConfigDict(
        from_attributes=True
    )