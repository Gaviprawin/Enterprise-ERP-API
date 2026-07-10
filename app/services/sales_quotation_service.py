from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.customer_model import Customer
from app.models.sales_quotation_model import SalesQuotation

from app.repositories.sales_quotation_repository import repository

from app.schemas.sales_quotation_schema import (
    SalesQuotationCreate,
    SalesQuotationUpdate
)


class SalesQuotationService:

    # -----------------------------------
    # Create
    # -----------------------------------

    def create(
        self,
        db: Session,
        request: SalesQuotationCreate
    ):

        existing = repository.get_by_quotation_number(
            db,
            request.quotation_number
        )

        if existing:

            raise HTTPException(
                status_code=400,
                detail="Quotation Number already exists"
            )

        customer = (

            db.query(Customer)

            .filter(
                Customer.id == request.customer_id
            )

            .first()

        )

        if not customer:

            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        quotation = SalesQuotation(

            quotation_number=request.quotation_number,

            customer_id=request.customer_id,

            quotation_date=request.quotation_date,

            valid_until=request.valid_until,

            subtotal=request.subtotal,

            discount=request.discount,

            tax=request.tax,

            total_amount=request.total_amount,

            status=request.status,

            remarks=request.remarks

        )

        return repository.create(
            db,
            quotation
        )

    # -----------------------------------
    # Get All
    # -----------------------------------

    def get_all(
        self,
        db: Session
    ):

        return repository.get_all(db)

    # -----------------------------------
    # Get By ID
    # -----------------------------------

    def get_by_id(
        self,
        db: Session,
        quotation_id: int
    ):

        quotation = repository.get_by_id(
            db,
            quotation_id
        )

        if not quotation:

            raise HTTPException(
                status_code=404,
                detail="Sales Quotation not found"
            )

        return quotation

    # -----------------------------------
    # Update
    # -----------------------------------

    def update(
        self,
        db: Session,
        quotation_id: int,
        request: SalesQuotationUpdate
    ):

        quotation = repository.get_by_id(
            db,
            quotation_id
        )

        if not quotation:

            raise HTTPException(
                status_code=404,
                detail="Sales Quotation not found"
            )

        if request.customer_id is not None:

            customer = (

                db.query(Customer)

                .filter(
                    Customer.id == request.customer_id
                )

                .first()

            )

            if not customer:

                raise HTTPException(
                    status_code=404,
                    detail="Customer not found"
                )

            quotation.customer_id = request.customer_id

        if request.quotation_date is not None:
            quotation.quotation_date = request.quotation_date

        if request.valid_until is not None:
            quotation.valid_until = request.valid_until

        if request.subtotal is not None:
            quotation.subtotal = request.subtotal

        if request.discount is not None:
            quotation.discount = request.discount

        if request.tax is not None:
            quotation.tax = request.tax

        if request.total_amount is not None:
            quotation.total_amount = request.total_amount

        if request.status is not None:
            quotation.status = request.status

        if request.remarks is not None:
            quotation.remarks = request.remarks

        return repository.update(
            db,
            quotation
        )

    # -----------------------------------
    # Delete
    # -----------------------------------

    def delete(
        self,
        db: Session,
        quotation_id: int
    ):

        quotation = repository.get_by_id(
            db,
            quotation_id
        )

        if not quotation:

            raise HTTPException(
                status_code=404,
                detail="Sales Quotation not found"
            )

        repository.delete(
            db,
            quotation
        )

        return {
            "message": "Sales Quotation deleted successfully"
        }


service = SalesQuotationService()