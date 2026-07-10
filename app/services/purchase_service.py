from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.purchase_model import Purchase
from app.models.purchase_item_model import PurchaseItem
from app.models.vendor_model import Vendor

from app.repositories.purchase_repository import repository
from app.schemas.purchase_schema import PurchaseCreate


class PurchaseService:

    def create_purchase(
        self,
        db: Session,
        request: PurchaseCreate
    ):

        # -------------------------------
        # Duplicate Invoice Check
        # -------------------------------

        if repository.get_by_invoice(db, request.invoice_no):
            raise HTTPException(
                status_code=400,
                detail="Invoice Number Already Exists."
            )

        # -------------------------------
        # Vendor Validation
        # -------------------------------

        vendor = (
            db.query(Vendor)
            .filter(Vendor.id == request.vendor_id)
            .first()
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor Not Found."
            )

        total_amount = 0

        purchase = Purchase(
            vendor_id=request.vendor_id,
            invoice_no=request.invoice_no,
            purchase_date=request.purchase_date,
            total_amount=0,
            status=request.status
        )

        repository.create_purchase(
            db,
            purchase
        )

        # -------------------------------
        # Purchase Items
        # -------------------------------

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
                item.purchase_price
            )

            purchase_item = PurchaseItem(

                purchase_id=purchase.id,

                product_id=item.product_id,

                quantity=item.quantity,

                purchase_price=item.purchase_price,

                subtotal=subtotal

            )

            repository.create_purchase_item(
                db,
                purchase_item
            )

            # -----------------------
            # Stock Update
            # -----------------------

            repository.update_stock(
                product,
                item.quantity
            )

            total_amount += subtotal

        purchase.total_amount = total_amount

        db.commit()

        db.refresh(purchase)

        return purchase

    # ------------------------------------

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    # ------------------------------------

    def get_by_id(
        self,
        db: Session,
        purchase_id: int
    ):

        purchase = repository.get_by_id(
            db,
            purchase_id
        )

        if not purchase:
            raise HTTPException(
                status_code=404,
                detail="Purchase Not Found."
            )

        return purchase

    # ------------------------------------

    def delete_purchase(
        self,
        db: Session,
        purchase_id: int
    ):

        purchase = repository.get_by_id(
            db,
            purchase_id
        )

        if not purchase:
            raise HTTPException(
                status_code=404,
                detail="Purchase Not Found."
            )

        repository.delete(
            db,
            purchase
        )

        return {
            "message": "Purchase Deleted Successfully"
        }


service = PurchaseService()