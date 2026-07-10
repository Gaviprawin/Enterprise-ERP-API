from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.customer_model import Customer
from app.repositories.customer_repository import repository
from app.schemas.customer_schema import CustomerCreate, CustomerUpdate


class CustomerService:

    def generate_customer_code(self, db: Session):

        last_customer = repository.get_last_customer(db)

        if not last_customer:
            return "CUS000001"

        number = int(last_customer.customer_code.replace("CUS", ""))

        return f"CUS{number + 1:06d}"

    def create_customer(
        self,
        db: Session,
        request: CustomerCreate
    ):

        if repository.get_by_email(db, request.email):
            raise HTTPException(400, "Email already exists.")

        if repository.get_by_phone(db, request.phone):
            raise HTTPException(400, "Phone already exists.")

        if request.gst_number:
            if repository.get_by_gst(db, request.gst_number):
                raise HTTPException(400, "GST already exists.")

        customer = Customer(
            customer_code=self.generate_customer_code(db),
            company_name=request.company_name,
            contact_person=request.contact_person,
            email=request.email,
            phone=request.phone,
            gst_number=request.gst_number,
            address=request.address,
            city=request.city,
            state=request.state,
            country=request.country
        )

        return repository.create(db, customer)

    def get_all(self, db: Session):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        customer_id: int
    ):

        customer = repository.get_by_id(db, customer_id)

        if not customer:
            raise HTTPException(404, "Customer Not Found.")

        return customer

    def update_customer(
        self,
        db: Session,
        customer_id: int,
        request: CustomerUpdate
    ):

        customer = repository.get_by_id(db, customer_id)

        if not customer:
            raise HTTPException(404, "Customer Not Found.")

        for key, value in request.model_dump(exclude_unset=True).items():
            setattr(customer, key, value)

        return repository.update(db, customer)

    def delete_customer(
        self,
        db: Session,
        customer_id: int
    ):

        customer = repository.get_by_id(db, customer_id)

        if not customer:
            raise HTTPException(404, "Customer Not Found.")

        repository.delete(db, customer)

        return {
            "message": "Customer Deleted Successfully."
        }


service = CustomerService()