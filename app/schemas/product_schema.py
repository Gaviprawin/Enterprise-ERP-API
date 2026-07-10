from typing import Optional

from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):

    category_id: int
    vendor_id: int
    sku: str
    name: str
    description: Optional[str] = None
    purchase_price: float
    selling_price: float
    stock_quantity: int = 0
    reorder_level: int = 10
    is_active: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):

    category_id: Optional[int] = None
    vendor_id: Optional[int] = None
    sku: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    purchase_price: Optional[float] = None
    selling_price: Optional[float] = None
    stock_quantity: Optional[int] = None
    reorder_level: Optional[int] = None
    is_active: Optional[bool] = None


class ProductResponse(ProductBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )