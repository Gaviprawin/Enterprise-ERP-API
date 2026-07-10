from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.vendor_payment_model import VendorPayment

from app.repositories.vendor_payment_repository import (
    VendorPaymentRepository
)

from app.schemas.vendor_payment_schema import (
    VendorPaymentCreate,
    VendorPaymentUpdate
)


class VendorPaymentService:

    def __init__(self):
        self.repository = VendorPaymentRepository()


    # -----------------------------------
    # Create Vendor Payment
    # -----------------------------------

    def create(
        self,
        db: Session,
        payment_data: VendorPaymentCreate
    ):

        existing_payment = (
            self.repository.get_by_payment_number(
                db,
                payment_data.payment_number
            )
        )

        if existing_payment:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Payment Number Already Exists."
            )


        payment = VendorPayment(
            payment_number=payment_data.payment_number,
            purchase_order_id=payment_data.purchase_order_id,
            vendor_id=payment_data.vendor_id,
            payment_date=payment_data.payment_date,
            payment_method=payment_data.payment_method,
            reference_number=payment_data.reference_number,
            amount=payment_data.amount,
            currency=payment_data.currency,
            payment_status=payment_data.payment_status,
            remarks=payment_data.remarks
        )


        return self.repository.create(
            db,
            payment
        )


    # -----------------------------------
    # Get All Payments
    # -----------------------------------

    def get_all(
        self,
        db: Session
    ):

        return self.repository.get_all(db)



    # -----------------------------------
    # Get Payment By ID
    # -----------------------------------

    def get_by_id(
        self,
        db: Session,
        payment_id: int
    ):

        payment = (
            self.repository.get_by_id(
                db,
                payment_id
            )
        )

        if not payment:
            raise HTTPException(
                status_code=404,
                detail="Vendor Payment Not Found."
            )

        return payment



    # -----------------------------------
    # Update Payment
    # -----------------------------------

    def update(
        self,
        db: Session,
        payment_id: int,
        payment_data: VendorPaymentUpdate
    ):

        payment = (
            self.repository.get_by_id(
                db,
                payment_id
            )
        )

        if not payment:
            raise HTTPException(
                status_code=404,
                detail="Vendor Payment Not Found."
            )


        update_data = payment_data.model_dump(
            exclude_unset=True
        )


        for key, value in update_data.items():
            setattr(
                payment,
                key,
                value
            )


        return self.repository.update(
            db,
            payment
        )



    # -----------------------------------
    # Delete Payment
    # -----------------------------------

    def delete(
        self,
        db: Session,
        payment_id: int
    ):

        payment = (
            self.repository.get_by_id(
                db,
                payment_id
            )
        )

        if not payment:
            raise HTTPException(
                status_code=404,
                detail="Vendor Payment Not Found."
            )


        self.repository.delete(
            db,
            payment
        )


        return {
            "message": "Vendor Payment Deleted Successfully"
        }