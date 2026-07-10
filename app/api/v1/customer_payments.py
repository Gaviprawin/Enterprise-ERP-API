from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.customer_payment_schema import (
    CustomerPaymentCreate,
    CustomerPaymentUpdate,
    CustomerPaymentResponse,
)
from app.services.customer_payment_service import (
    CustomerPaymentService,
)

router = APIRouter(
    prefix="/customer-payments",
    tags=["Customer Payments"],
)

service = CustomerPaymentService()


@router.post(
    "",
    response_model=CustomerPaymentResponse
)
def create_customer_payment(
    payment: CustomerPaymentCreate,
    db: Session = Depends(get_db),
):
    return service.create(
        db,
        payment
    )


@router.get(
    "",
    response_model=List[CustomerPaymentResponse]
)
def get_all_customer_payments(
    db: Session = Depends(get_db),
):
    return service.get_all(db)


@router.get(
    "/{payment_id}",
    response_model=CustomerPaymentResponse
)
def get_customer_payment(
    payment_id: int,
    db: Session = Depends(get_db),
):
    payment = service.get_by_id(
        db,
        payment_id
    )

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Customer Payment not found"
        )

    return payment


@router.put(
    "/{payment_id}",
    response_model=CustomerPaymentResponse
)
def update_customer_payment(
    payment_id: int,
    payment: CustomerPaymentUpdate,
    db: Session = Depends(get_db),
):
    updated_payment = service.update(
        db,
        payment_id,
        payment
    )

    if not updated_payment:
        raise HTTPException(
            status_code=404,
            detail="Customer Payment not found"
        )

    return updated_payment


@router.delete(
    "/{payment_id}"
)
def delete_customer_payment(
    payment_id: int,
    db: Session = Depends(get_db),
):
    deleted_payment = service.delete(
        db,
        payment_id
    )

    if not deleted_payment:
        raise HTTPException(
            status_code=404,
            detail="Customer Payment not found"
        )

    return {
        "message": "Customer Payment deleted successfully"
    }