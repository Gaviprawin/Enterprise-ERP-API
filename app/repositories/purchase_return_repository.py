from sqlalchemy.orm import Session

from app.models.purchase_return_model import PurchaseReturn
from app.models.purchase_return_item_model import PurchaseReturnItem

from app.models.goods_receipt_model import GoodsReceipt
from app.models.vendor_model import Vendor
from app.models.product_model import Product


class PurchaseReturnRepository:

    # ---------------------------------------------------------
    # Purchase Return
    # ---------------------------------------------------------

    def create(
        self,
        db: Session,
        purchase_return: PurchaseReturn
    ):

        db.add(
            purchase_return
        )

        db.commit()

        db.refresh(
            purchase_return
        )

        return purchase_return

    def get_all(
        self,
        db: Session
    ):

        return (
            db.query(PurchaseReturn)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        return_id: int
    ):

        return (
            db.query(PurchaseReturn)
            .filter(
                PurchaseReturn.id == return_id
            )
            .first()
        )

    def get_by_number(
        self,
        db: Session,
        return_number: str
    ):

        return (
            db.query(PurchaseReturn)
            .filter(
                PurchaseReturn.return_number == return_number
            )
            .first()
        )

    def delete(
        self,
        db: Session,
        purchase_return: PurchaseReturn
    ):

        db.delete(
            purchase_return
        )

        db.commit()

    # ---------------------------------------------------------
    # Purchase Return Items
    # ---------------------------------------------------------

    def create_item(
        self,
        db: Session,
        item: PurchaseReturnItem
    ):

        db.add(
            item
        )

        db.commit()

        db.refresh(
            item
        )

        return item

    # ---------------------------------------------------------
    # Validations
    # ---------------------------------------------------------

    def get_goods_receipt(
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


repository = PurchaseReturnRepository()