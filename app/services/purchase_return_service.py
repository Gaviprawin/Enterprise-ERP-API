from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.purchase_return_model import PurchaseReturn
from app.models.purchase_return_item_model import PurchaseReturnItem

from app.repositories.purchase_return_repository import repository

from app.schemas.purchase_return_schema import PurchaseReturnCreate


class PurchaseReturnService:

    # ---------------------------------------------------------
    # Create Purchase Return
    # ---------------------------------------------------------

    def create(
        self,
        db: Session,
        request: PurchaseReturnCreate
    ):

        # Duplicate Return Number

        if repository.get_by_number(
            db,
            request.return_number
        ):

            raise HTTPException(
                status_code=400,
                detail="Purchase Return Number Already Exists."
            )

        # Goods Receipt Validation

        goods_receipt = repository.get_goods_receipt(
            db,
            request.goods_receipt_id
        )

        if not goods_receipt:

            raise HTTPException(
                status_code=404,
                detail="Goods Receipt Not Found."
            )

        # Vendor Validation

        vendor = repository.get_vendor(
            db,
            request.vendor_id
        )

        if not vendor:

            raise HTTPException(
                status_code=404,
                detail="Vendor Not Found."
            )

        purchase_return = PurchaseReturn(

            return_number=request.return_number,

            goods_receipt_id=request.goods_receipt_id,

            vendor_id=request.vendor_id,

            return_date=request.return_date,

            reason=request.reason,

            status=request.status,

            remarks=request.remarks,

            total_amount=0

        )

        repository.create(
            db,
            purchase_return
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
                item.unit_price
            )

            purchase_return_item = PurchaseReturnItem(

                purchase_return_id=purchase_return.id,

                product_id=item.product_id,

                quantity=item.quantity,

                unit_price=item.unit_price,

                subtotal=subtotal,

                reason=item.reason

            )

            repository.create_item(
                db,
                purchase_return_item
            )

            total += subtotal

        purchase_return.total_amount = total

        db.commit()

        db.refresh(
            purchase_return
        )

        return purchase_return

    # ---------------------------------------------------------
    # Get All
    # ---------------------------------------------------------

    def get_all(
        self,
        db: Session
    ):

        return repository.get_all(
            db
        )

    # ---------------------------------------------------------
    # Get By ID
    # ---------------------------------------------------------

    def get_by_id(
        self,
        db: Session,
        return_id: int
    ):

        purchase_return = repository.get_by_id(
            db,
            return_id
        )

        if not purchase_return:

            raise HTTPException(
                status_code=404,
                detail="Purchase Return Not Found."
            )

        return purchase_return

    # ---------------------------------------------------------
    # Delete
    # ---------------------------------------------------------

    def delete(
        self,
        db: Session,
        return_id: int
    ):

        purchase_return = repository.get_by_id(
            db,
            return_id
        )

        if not purchase_return:

            raise HTTPException(
                status_code=404,
                detail="Purchase Return Not Found."
            )

        repository.delete(
            db,
            purchase_return
        )

        return {
            "message": "Purchase Return Deleted Successfully."
        }


service = PurchaseReturnService()