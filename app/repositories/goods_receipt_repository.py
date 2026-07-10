from sqlalchemy.orm import Session

from app.models.goods_receipt_model import GoodsReceipt
from app.models.goods_receipt_item_model import GoodsReceiptItem

from app.models.purchase_order_model import PurchaseOrder
from app.models.vendor_model import Vendor
from app.models.employee_model import Employee
from app.models.product_model import Product


class GoodsReceiptRepository:

    # -----------------------------
    # Goods Receipt
    # -----------------------------

    def get_by_grn_number(
        self,
        db: Session,
        grn_number: str
    ):
        return (
            db.query(GoodsReceipt)
            .filter(
                GoodsReceipt.grn_number == grn_number
            )
            .first()
        )

    def get_by_id(
        self,
        db: Session,
        receipt_id: int
    ):
        return (
            db.query(GoodsReceipt)
            .filter(
                GoodsReceipt.id == receipt_id
            )
            .first()
        )

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(GoodsReceipt)
            .order_by(
                GoodsReceipt.id.desc()
            )
            .all()
        )

    def create(
        self,
        db: Session,
        receipt: GoodsReceipt
    ):
        db.add(receipt)
        db.flush()
        return receipt

    def delete(
        self,
        db: Session,
        receipt: GoodsReceipt
    ):
        db.delete(receipt)
        db.commit()

    # -----------------------------
    # Goods Receipt Item
    # -----------------------------

    def create_item(
        self,
        db: Session,
        item: GoodsReceiptItem
    ):
        db.add(item)
        db.flush()
        return item

    # -----------------------------
    # Validations
    # -----------------------------

    def get_purchase_order(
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

    def get_employee(
        self,
        db: Session,
        employee_id: int
    ):
        return (
            db.query(Employee)
            .filter(
                Employee.id == employee_id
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


repository = GoodsReceiptRepository()