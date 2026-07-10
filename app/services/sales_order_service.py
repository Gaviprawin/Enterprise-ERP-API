from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.sales_order_repository import repository
from app.schemas.sales_order_schema import (
    SalesOrderCreate,
    SalesOrderUpdate
)


class SalesOrderService:

    def create(
        self,
        db: Session,
        request: SalesOrderCreate
    ):

        existing = repository.get_by_sales_order_number(
            db,
            request.sales_order_number
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Sales Order Number already exists."
            )

        return repository.create(
            db,
            request
        )

    def get_all(
        self,
        db: Session
    ):

        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        sales_order_id: int
    ):

        sales_order = repository.get_by_id(
            db,
            sales_order_id
        )

        if not sales_order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Sales Order not found."
            )

        return sales_order

    def update(
        self,
        db: Session,
        sales_order_id: int,
        request: SalesOrderUpdate
    ):

        sales_order = repository.get_by_id(
            db,
            sales_order_id
        )

        if not sales_order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Sales Order not found."
            )

        if (
            request.sales_order_number
            and request.sales_order_number != sales_order.sales_order_number
        ):

            existing = repository.get_by_sales_order_number(
                db,
                request.sales_order_number
            )

            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Sales Order Number already exists."
                )

        return repository.update(
            db,
            sales_order,
            request
        )

    def delete(
        self,
        db: Session,
        sales_order_id: int
    ):

        sales_order = repository.get_by_id(
            db,
            sales_order_id
        )

        if not sales_order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Sales Order not found."
            )

        return repository.delete(
            db,
            sales_order
        )


service = SalesOrderService()