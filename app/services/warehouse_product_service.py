from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.warehouse_product_model import WarehouseProduct

from app.repositories.warehouse_product_repository import repository

from app.schemas.warehouse_product_schema import (
    WarehouseProductCreate
)


class WarehouseProductService:

    def create(
        self,
        db: Session,
        request: WarehouseProductCreate
    ):

        stock = repository.get_stock(
            db,
            request.warehouse_id,
            request.product_id
        )

        if stock:

            raise HTTPException(
                status_code=400,
                detail="Product already exists in this warehouse."
            )

        stock = WarehouseProduct(

            warehouse_id=request.warehouse_id,

            product_id=request.product_id,

            quantity=request.quantity

        )

        return repository.create(
            db,
            stock
        )

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        stock_id: int
    ):

        stock = repository.get_by_id(
            db,
            stock_id
        )

        if not stock:

            raise HTTPException(
                status_code=404,
                detail="Stock Not Found."
            )

        return stock

    def update_stock(

        self,

        db: Session,

        stock_id: int,

        quantity: int

    ):

        stock = repository.get_by_id(
            db,
            stock_id
        )

        if not stock:

            raise HTTPException(
                status_code=404,
                detail="Stock Not Found."
            )

        stock.quantity = quantity

        return repository.update(
            db,
            stock
        )

    def delete(
        self,
        db: Session,
        stock_id: int
    ):

        stock = repository.get_by_id(
            db,
            stock_id
        )

        if not stock:

            raise HTTPException(
                status_code=404,
                detail="Stock Not Found."
            )

        repository.delete(
            db,
            stock
        )

        return {
            "message": "Warehouse Stock Deleted Successfully"
        }


service = WarehouseProductService()