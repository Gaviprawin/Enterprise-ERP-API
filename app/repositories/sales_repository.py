from sqlalchemy.orm import Session

from app.models.sales_model import Sale
from app.models.sale_item_model import SaleItem
from app.models.product_model import Product


class SalesRepository:

    def create_sale(
        self,
        db: Session,
        sale: Sale
    ):
        db.add(sale)
        db.flush()
        return sale

    def create_sale_item(
        self,
        db: Session,
        item: SaleItem
    ):
        db.add(item)

    def get_all(
        self,
        db: Session
    ):
        return db.query(Sale).all()

    def get_by_id(
        self,
        db: Session,
        sale_id: int
    ):
        return (
            db.query(Sale)
            .filter(Sale.id == sale_id)
            .first()
        )

    def get_by_invoice(
        self,
        db: Session,
        invoice_no: str
    ):
        return (
            db.query(Sale)
            .filter(Sale.invoice_no == invoice_no)
            .first()
        )

    def delete(
        self,
        db: Session,
        sale: Sale
    ):
        db.delete(sale)
        db.commit()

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

    def reduce_stock(
        self,
        product: Product,
        quantity: int
    ):
        product.stock_quantity -= quantity


repository = SalesRepository()