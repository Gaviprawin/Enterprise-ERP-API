from sqlalchemy.orm import Session

from app.models.company_model import Company
from app.models.employee_model import Employee
from app.models.customer_model import Customer
from app.models.vendor_model import Vendor
from app.models.product_model import Product
from app.models.purchase_order_model import PurchaseOrder


class DashboardService:

    def get_dashboard(self, db: Session):

        return {
            "companies": db.query(Company).count(),
            "employees": db.query(Employee).count(),
            "customers": db.query(Customer).count(),
            "vendors": db.query(Vendor).count(),
            "products": db.query(Product).count(),
            "purchase_orders": db.query(PurchaseOrder).count()
        }


service = DashboardService()