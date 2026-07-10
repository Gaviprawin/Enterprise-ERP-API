from sqlalchemy.orm import Session
from datetime import datetime

from app.models.employee_model import Employee
from app.models.customer_model import Customer
from app.models.vendor_model import Vendor
from app.models.product_model import Product
from app.models.purchase_order_model import PurchaseOrder


class ReportRepository:

    # ==========================
    # Employees
    # ==========================

    def get_all_employees(
        self,
        db: Session
    ):

        return (
            db.query(Employee)
            .all()
        )


    # ==========================
    # Customers
    # ==========================

    def get_all_customers(
        self,
        db: Session
    ):

        return (
            db.query(Customer)
            .all()
        )


    # ==========================
    # Vendors
    # ==========================

    def get_all_vendors(
        self,
        db: Session
    ):

        return (
            db.query(Vendor)
            .all()
        )


    # ==========================
    # Products
    # ==========================

    def get_all_products(
        self,
        db: Session
    ):

        return (
            db.query(Product)
            .all()
        )


    # ==========================
    # Purchase Orders
    # ==========================

    def get_all_purchase_orders(
        self,
        db: Session
    ):

        return (
            db.query(PurchaseOrder)
            .all()
        )

    def get_reports(
        self,
        db: Session
    ):
        return {
            "message": "Reporting Engine Ready"
        }
    
    def dynamic_report(
        self,
        db: Session,
        module: str
    ):

        module = module.lower()

        if module == "employees":
            return self.get_all_employees(db)

        elif module == "customers":
            return self.get_all_customers(db)

        elif module == "vendors":
            return self.get_all_vendors(db)

        elif module == "products":
            return self.get_all_products(db)

        elif module == "purchase-orders":
            return self.get_all_purchase_orders(db)

        else:
            return {
                "message": "Invalid report module"
            }
        

    def schedule_report(
    self,
    module: str
    ):

        return {
            "module": module,
            "scheduled_at": datetime.now(),
            "status": "SCHEDULED"
        }

repository = ReportRepository()