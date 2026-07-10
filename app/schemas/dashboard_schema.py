from pydantic import BaseModel


class DashboardResponse(BaseModel):
    companies: int
    employees: int
    customers: int
    vendors: int
    products: int
    purchase_orders: int