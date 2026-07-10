from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.purchase_quotation_model import PurchaseQuotation
from app.models.purchase_quotation_item_model import PurchaseQuotationItem
from app.models.purchase_request_model import PurchaseRequest

from app.repositories.purchase_quotation_repository import repository
from app.schemas.purchase_quotation_schema import PurchaseQuotationCreate


class PurchaseQuotationService:

    def create(
        self,
        db: Session,
        request: PurchaseQuotationCreate
    ):

        # Duplicate quotation number
        if repository.get_by_number(db, request.quotation_no):
            raise HTTPException(
                status_code=400,
                detail="Quotation Number Already Exists."
            )

        # Vendor validation
        vendor = repository.get_vendor(
            db,
            request.vendor_id
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor Not Found."
            )

        # Purchase Request validation
        purchase_request = (
            db.query(PurchaseRequest)
            .filter(
                PurchaseRequest.id == request.request_id
            )
            .first()
        )

        if not purchase_request:
            raise HTTPException(
                status_code=404,
                detail="Purchase Request Not Found."
            )

        quotation = PurchaseQuotation(
            quotation_no=request.quotation_no,
            vendor_id=request.vendor_id,
            request_id=request.request_id,
            quotation_date=request.quotation_date,
            validity_date=request.validity_date,
            status=request.status,
            remarks=request.remarks,
            total_amount=0
        )

        repository.create(
            db,
            quotation
        )

        total = 0

        for item in request.items:

            product = repository.get_product(
                db,
                item.product_id
            )

            if not product:
                db.rollback()

                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} Not Found."
                )

            subtotal = (
                item.quantity *
                item.quoted_price
            )

            quotation_item = PurchaseQuotationItem(
                quotation_id=quotation.id,
                product_id=item.product_id,
                quantity=item.quantity,
                quoted_price=item.quoted_price,
                subtotal=subtotal
            )

            repository.create_item(
                db,
                quotation_item
            )

            total += subtotal

        quotation.total_amount = total

        db.commit()

        db.refresh(
            quotation
        )

        return quotation

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(
            db
        )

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
                detail="Quotation Not Found."
            )

        return quotation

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
                detail="Quotation Not Found."
            )

        repository.delete(
            db,
            quotation
        )

        return {
            "message": "Purchase Quotation Deleted Successfully."
        }


service = PurchaseQuotationService()