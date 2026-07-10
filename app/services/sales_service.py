from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.sales_model import Sale
from app.models.sale_item_model import SaleItem
from app.models.customer_model import Customer

from app.repositories.sales_repository import repository
from app.schemas.sales_schema import SaleCreate


class SalesService:

    def create_sale(
        self,
        db: Session,
        request: SaleCreate
    ):

        if repository.get_by_invoice(db, request.invoice_no):
            raise HTTPException(
                status_code=400,
                detail="Invoice Number Already Exists."
            )

        customer = (
            db.query(Customer)
            .filter(Customer.id == request.customer_id)
            .first()
        )

        if not customer:
            raise HTTPException(
                status_code=404,
                detail="Customer Not Found."
            )

        sale = Sale(
            customer_id=request.customer_id,
            invoice_no=request.invoice_no,
            sale_date=request.sale_date,
            total_amount=0,
            status=request.status
        )

        repository.create_sale(db, sale)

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

            if product.stock_quantity < item.quantity:
                db.rollback()
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient Stock for Product {product.id}"
                )

            subtotal = item.quantity * item.selling_price

            sale_item = SaleItem(
                sale_id=sale.id,
                product_id=item.product_id,
                quantity=item.quantity,
                selling_price=item.selling_price,
                subtotal=subtotal
            )

            repository.create_sale_item(
                db,
                sale_item
            )

            repository.reduce_stock(
                product,
                item.quantity
            )

            total += subtotal

        sale.total_amount = total

        db.commit()
        db.refresh(sale)

        return sale

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        sale_id: int
    ):
        sale = repository.get_by_id(
            db,
            sale_id
        )

        if not sale:
            raise HTTPException(
                status_code=404,
                detail="Sale Not Found."
            )

        return sale

    def delete_sale(
        self,
        db: Session,
        sale_id: int
    ):
        sale = repository.get_by_id(
            db,
            sale_id
        )

        if not sale:
            raise HTTPException(
                status_code=404,
                detail="Sale Not Found."
            )

        repository.delete(
            db,
            sale
        )

        return {
            "message": "Sale Deleted Successfully"
        }


service = SalesService()