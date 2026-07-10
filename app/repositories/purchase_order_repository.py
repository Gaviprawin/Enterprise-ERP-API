from sqlalchemy.orm import Session

from app.models.purchase_order_model import PurchaseOrder
from app.models.purchase_order_item_model import PurchaseOrderItem
from app.models.purchase_quotation_model import PurchaseQuotation
from app.models.vendor_model import Vendor
from app.models.product_model import Product


class PurchaseOrderRepository:

    # -------------------------
    # Purchase Order
    # -------------------------

    def create(
        self,
        db: Session,
        purchase_order: PurchaseOrder
    ):
        db.add(purchase_order)
        db.commit()
        db.refresh(purchase_order)
        return purchase_order

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(PurchaseOrder)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        purchase_order_id: int
    ):
        return (
            db.query(PurchaseOrder)
            .filter(
                PurchaseOrder.id == purchase_order_id
            )
            .first()
        )

    def get_by_number(
        self,
        db: Session,
        po_number: str
    ):
        return (
            db.query(PurchaseOrder)
            .filter(
                PurchaseOrder.po_number == po_number
            )
            .first()
        )

    def delete(
        self,
        db: Session,
        purchase_order: PurchaseOrder
    ):
        db.delete(purchase_order)
        db.commit()

    # -------------------------
    # Purchase Order Items
    # -------------------------

    def create_item(
        self,
        db: Session,
        item: PurchaseOrderItem
    ):
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    # -------------------------
    # Validations
    # -------------------------

    def get_vendor(
        self,
        db: Session,
        vendor_id: int
    ):
        return (
            db.query(Vendor)
            .filter(
                Vendor.id == vendor_id
            )
            .first()
        )

    def get_product(
        self,
        db: Session,
        product_id: int
    ):
        return (
            db.query(Product)
            .filter(
                Product.id == product_id
            )
            .first()
        )

    def get_quotation(
        self,
        db: Session,
        quotation_id: int
    ):
        return (
            db.query(PurchaseQuotation)
            .filter(
                PurchaseQuotation.id == quotation_id
            )
            .first()
        )


repository = PurchaseOrderRepository()