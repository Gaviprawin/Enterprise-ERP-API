from fastapi import (
    APIRouter,
    Depends,
    status
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.vendor_payment_schema import (
    VendorPaymentCreate,
    VendorPaymentUpdate,
    VendorPaymentResponse
)

from app.services.vendor_payment_service import (
    VendorPaymentService
)


router = APIRouter(
    prefix="/vendor-payments",
    tags=["Vendor Payments"]
)


service = VendorPaymentService()



# -----------------------------------
# Create Vendor Payment
# -----------------------------------

@router.post(
    "/",
    response_model=VendorPaymentResponse,
    status_code=status.HTTP_200_OK
)
def create_vendor_payment(
    payment: VendorPaymentCreate,
    db: Session = Depends(get_db)
):

    return service.create(
        db,
        payment
    )



# -----------------------------------
# Get All Vendor Payments
# -----------------------------------

@router.get(
    "/",
    response_model=list[VendorPaymentResponse]
)
def get_vendor_payments(
    db: Session = Depends(get_db)
):

    return service.get_all(
        db
    )



# -----------------------------------
# Get Vendor Payment By ID
# -----------------------------------

@router.get(
    "/{payment_id}",
    response_model=VendorPaymentResponse
)
def get_vendor_payment(
    payment_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db,
        payment_id
    )



# -----------------------------------
# Update Vendor Payment
# -----------------------------------

@router.put(
    "/{payment_id}",
    response_model=VendorPaymentResponse
)
def update_vendor_payment(
    payment_id: int,
    payment: VendorPaymentUpdate,
    db: Session = Depends(get_db)
):

    return service.update(
        db,
        payment_id,
        payment
    )



# -----------------------------------
# Delete Vendor Payment
# -----------------------------------

@router.delete(
    "/{payment_id}"
)
def delete_vendor_payment(
    payment_id: int,
    db: Session = Depends(get_db)
):

    return service.delete(
        db,
        payment_id
    )