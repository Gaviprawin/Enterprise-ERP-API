from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.customer_model import Customer


class CustomerRepository:

    def create(
        self,
        db: Session,
        customer: Customer
    ):
        db.add(customer)
        db.commit()
        db.refresh(customer)
        return customer

    def get_all(
        self,
        db: Session
    ):
        return db.query(Customer).all()

    def get_by_id(
        self,
        db: Session,
        customer_id: int
    ):
        return (
            db.query(Customer)
            .filter(Customer.id == customer_id)
            .first()
        )

    def get_by_email(
        self,
        db: Session,
        email: str
    ):
        return (
            db.query(Customer)
            .filter(Customer.email == email)
            .first()
        )

    def get_by_phone(
        self,
        db: Session,
        phone: str
    ):
        return (
            db.query(Customer)
            .filter(Customer.phone == phone)
            .first()
        )

    def get_by_gst(
        self,
        db: Session,
        gst_number: str
    ):
        return (
            db.query(Customer)
            .filter(Customer.gst_number == gst_number)
            .first()
        )

    def get_last_customer(
        self,
        db: Session
    ):
        return (
            db.query(Customer)
            .order_by(desc(Customer.id))
            .first()
        )

    def update(
        self,
        db: Session,
        customer: Customer
    ):
        db.commit()
        db.refresh(customer)
        return customer

    def delete(
        self,
        db: Session,
        customer: Customer
    ):
        db.delete(customer)
        db.commit()


repository = CustomerRepository()