from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.purchase_order_repository import repository

from app.models.purchase_order_model import PurchaseOrder
from app.models.purchase_order_item_model import PurchaseOrderItem

from app.schemas.purchase_order_schema import PurchaseOrderCreate


class PurchaseOrderService:

    def create(
    self,
    db: Session,
    request: PurchaseOrderCreate
    ):

        if repository.get_by_number(db, request.po_number):
            raise HTTPException(
            status_code=400,
            detail="PO Number Already Exists."
            )

        vendor = repository.get_vendor(
            db,
            request.vendor_id
        )

        if not vendor:
            raise HTTPException(
            status_code=404,
            detail="Vendor Not Found."
            )

        quotation = repository.get_quotation(
            db,
            request.quotation_id
        )

        if not quotation:
            raise HTTPException(
            status_code=404,
            detail="Purchase Quotation Not Found."
            )

        purchase_order = PurchaseOrder(
            po_number=request.po_number,
            quotation_id=request.quotation_id,
            vendor_id=request.vendor_id,
            order_date=request.order_date,
            expected_delivery=request.expected_delivery,
            status=request.status,
            remarks=request.remarks,
            total_amount=0
        )

        db.add(purchase_order)
        db.flush()

        total = 0

        for item in request.items:

            product = repository.get_product(
            db,
            item.product_id
            )

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} Not Found."
                )

            subtotal = (
                item.quantity *
                item.unit_price
            )

            db.add(
                PurchaseOrderItem(
                    purchase_order_id=purchase_order.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    subtotal=subtotal
                )
            )

            total += subtotal

        purchase_order.total_amount = total

        db.commit()
        db.refresh(purchase_order)

        return purchase_order
    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        purchase_order_id: int
    ):

        purchase_order = repository.get_by_id(
            db,
            purchase_order_id
        )

        if not purchase_order:
            raise HTTPException(
                status_code=404,
                detail="Purchase Order Not Found."
            )

        return purchase_order

    def delete(
        self,
        db: Session,
        purchase_order_id: int
    ):

        purchase_order = repository.get_by_id(
            db,
            purchase_order_id
        )

        if not purchase_order:
            raise HTTPException(
                status_code=404,
                detail="Purchase Order Not Found."
            )

        repository.delete(
            db,
            purchase_order
        )

        return {
            "message": "Purchase Order Deleted Successfully."
        }


service = PurchaseOrderService()