from sqlalchemy.orm import Session

from app.models.sales_order_model import SalesOrder
from app.schemas.sales_order_schema import (
    SalesOrderCreate,
    SalesOrderUpdate
)


class SalesOrderRepository:

    def create(
        self,
        db: Session,
        request: SalesOrderCreate
    ):

        sales_order = SalesOrder(
            sales_order_number=request.sales_order_number,
            quotation_id=request.quotation_id,
            customer_id=request.customer_id,
            order_date=request.order_date,
            expected_delivery=request.expected_delivery,
            subtotal=request.subtotal,
            discount=request.discount,
            tax=request.tax,
            total_amount=request.total_amount,
            currency=request.currency,
            status=request.status,
            remarks=request.remarks
        )

        db.add(sales_order)
        db.commit()
        db.refresh(sales_order)

        return sales_order

    def get_all(
        self,
        db: Session
    ):

        return (
            db.query(SalesOrder)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        sales_order_id: int
    ):

        return (
            db.query(SalesOrder)
            .filter(
                SalesOrder.id == sales_order_id
            )
            .first()
        )

    def get_by_sales_order_number(
        self,
        db: Session,
        sales_order_number: str
    ):

        return (
            db.query(SalesOrder)
            .filter(
                SalesOrder.sales_order_number == sales_order_number
            )
            .first()
        )

    def update(
        self,
        db: Session,
        sales_order: SalesOrder,
        request: SalesOrderUpdate
    ):

        update_data = request.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                sales_order,
                key,
                value
            )

        db.commit()
        db.refresh(sales_order)

        return sales_order

    def delete(
        self,
        db: Session,
        sales_order: SalesOrder
    ):

        db.delete(sales_order)
        db.commit()

        return {
            "message": "Sales Order deleted successfully."
        }


repository = SalesOrderRepository()