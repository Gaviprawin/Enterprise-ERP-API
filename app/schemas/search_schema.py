from typing import List

from pydantic import BaseModel


class SearchItem(BaseModel):
    id: int
    name: str
    module: str


class GlobalSearchResponse(BaseModel):
    products: List[SearchItem] = []
    customers: List[SearchItem] = []
    vendors: List[SearchItem] = []
    sales_orders: List[SearchItem] = []
    purchases: List[SearchItem] = []
    inventory: List[SearchItem] = []
    shipments: List[SearchItem] = []