from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.employee_model import Employee
from app.models.customer_model import Customer
from app.models.vendor_model import Vendor
from app.models.product_model import Product
# from app.models.sales_order_model import SalesOrder
from app.models.purchase_order_model import PurchaseOrder
# from app.models.invoice_model import Invoice


class DashboardRepository:

    def get_dashboard(self, db: Session):

        return {
            "total_employees": db.query(func.count(Employee.id)).scalar(),

            "total_customers": db.query(func.count(Customer.id)).scalar(),

            "total_vendors": db.query(func.count(Vendor.id)).scalar(),

            "total_products": db.query(func.count(Product.id)).scalar(),

            # "total_sales_orders": db.query(
            #     func.count(SalesOrder.id)
            # ).scalar(),

            "total_purchase_orders": db.query(
                func.count(PurchaseOrder.id)
            ).scalar(),

            # "total_invoices": db.query(
            #     func.count(Invoice.id)
            # ).scalar()
        }