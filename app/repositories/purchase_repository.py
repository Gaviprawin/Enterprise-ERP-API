from sqlalchemy.orm import Session

from app.models.purchase_model import Purchase
from app.models.purchase_item_model import PurchaseItem
from app.models.product_model import Product


class PurchaseRepository:

    # ---------------- Purchase ---------------- #

    def create_purchase(
        self,
        db: Session,
        purchase: Purchase
    ):
        db.add(purchase)
        db.flush()
        return purchase

    def create_purchase_item(
        self,
        db: Session,
        item: PurchaseItem
    ):
        db.add(item)

    def get_all(
        self,
        db: Session
    ):
        return db.query(Purchase).all()

    def get_by_id(
        self,
        db: Session,
        purchase_id: int
    ):
        return (
            db.query(Purchase)
            .filter(Purchase.id == purchase_id)
            .first()
        )

    def get_by_invoice(
        self,
        db: Session,
        invoice_no: str
    ):
        return (
            db.query(Purchase)
            .filter(Purchase.invoice_no == invoice_no)
            .first()
        )

    def update(
        self,
        db: Session,
        purchase: Purchase
    ):
        db.commit()
        db.refresh(purchase)
        return purchase

    def delete(
        self,
        db: Session,
        purchase: Purchase
    ):
        db.delete(purchase)
        db.commit()

    # ---------------- Product ---------------- #

    def get_product(
        self,
        db: Session,
        product_id: int
    ):
        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    def update_stock(
        self,
        product: Product,
        quantity: int
    ):
        product.stock_quantity += quantity


repository = PurchaseRepository()