from sqlalchemy.orm import Session

from app.models.purchase_quotation_model import PurchaseQuotation
from app.models.purchase_quotation_item_model import PurchaseQuotationItem
from app.models.vendor_model import Vendor
from app.models.product_model import Product


class PurchaseQuotationRepository:

    def create(
        self,
        db: Session,
        quotation: PurchaseQuotation
    ):
        db.add(quotation)
        db.flush()
        return quotation

    def create_item(
        self,
        db: Session,
        item: PurchaseQuotationItem
    ):
        db.add(item)

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(PurchaseQuotation)
            .all()
        )

    def get_by_id(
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

    def get_by_number(
        self,
        db: Session,
        quotation_no: str
    ):
        return (
            db.query(PurchaseQuotation)
            .filter(
                PurchaseQuotation.quotation_no == quotation_no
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

    def delete(
        self,
        db: Session,
        quotation: PurchaseQuotation
    ):
        db.delete(quotation)
        db.commit()


repository = PurchaseQuotationRepository()