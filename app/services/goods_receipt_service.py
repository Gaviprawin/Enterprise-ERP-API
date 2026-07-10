from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.goods_receipt_repository import repository

from app.models.goods_receipt_model import GoodsReceipt
from app.models.goods_receipt_item_model import GoodsReceiptItem

from app.schemas.goods_receipt_schema import GoodsReceiptCreate


class GoodsReceiptService:

    def create(
        self,
        db: Session,
        request: GoodsReceiptCreate
    ):

        # -----------------------------------
        # Duplicate GRN Number
        # -----------------------------------

        if repository.get_by_grn_number(
            db,
            request.grn_number
        ):
            raise HTTPException(
                status_code=400,
                detail="GRN Number Already Exists."
            )

        # -----------------------------------
        # Purchase Order Validation
        # -----------------------------------

        purchase_order = repository.get_purchase_order(
            db,
            request.purchase_order_id
        )

        if not purchase_order:
            raise HTTPException(
                status_code=404,
                detail="Purchase Order Not Found."
            )

        # -----------------------------------
        # Vendor Validation
        # -----------------------------------

        vendor = repository.get_vendor(
            db,
            request.vendor_id
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor Not Found."
            )

        # -----------------------------------
        # Employee Validation
        # -----------------------------------

        employee = repository.get_employee(
            db,
            request.received_by
        )

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee Not Found."
            )

        # -----------------------------------
        # Create GRN Header
        # -----------------------------------

        receipt = GoodsReceipt(
            grn_number=request.grn_number,
            purchase_order_id=request.purchase_order_id,
            vendor_id=request.vendor_id,
            received_date=request.received_date,
            received_by=request.received_by,
            status=request.status,
            remarks=request.remarks,
            total_amount=0
        )

        repository.create(
            db,
            receipt
        )

        total = 0

        # -----------------------------------
        # Create GRN Items
        # -----------------------------------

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
                item.accepted_quantity *
                item.unit_price
            )

            receipt_item = GoodsReceiptItem(
                goods_receipt_id=receipt.id,
                product_id=item.product_id,
                ordered_quantity=item.ordered_quantity,
                received_quantity=item.received_quantity,
                accepted_quantity=item.accepted_quantity,
                rejected_quantity=item.rejected_quantity,
                unit_price=item.unit_price,
                subtotal=subtotal
            )

            repository.create_item(
                db,
                receipt_item
            )

            # -----------------------------------
            # Inventory Update
            # -----------------------------------

            product.stock_quantity = (
                product.stock_quantity or 0
            ) + item.accepted_quantity

            total += subtotal

        receipt.total_amount = total

        db.commit()

        db.refresh(
            receipt
        )

        return receipt

    # -----------------------------------
    # Get All
    # -----------------------------------

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(
            db
        )

    # -----------------------------------
    # Get By ID
    # -----------------------------------

    def get_by_id(
        self,
        db: Session,
        receipt_id: int
    ):

        receipt = repository.get_by_id(
            db,
            receipt_id
        )

        if not receipt:
            raise HTTPException(
                status_code=404,
                detail="Goods Receipt Not Found."
            )

        return receipt

    # -----------------------------------
    # Delete
    # -----------------------------------

    def delete(
        self,
        db: Session,
        receipt_id: int
    ):

        receipt = repository.get_by_id(
            db,
            receipt_id
        )

        if not receipt:
            raise HTTPException(
                status_code=404,
                detail="Goods Receipt Not Found."
            )

        repository.delete(
            db,
            receipt
        )

        return {
            "message": "Goods Receipt Deleted Successfully."
        }


service = GoodsReceiptService()