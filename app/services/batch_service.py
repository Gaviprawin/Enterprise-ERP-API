from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.batch_model import Batch
from app.models.product_model import Product
from app.models.warehouse_model import Warehouse

from app.repositories.batch_repository import repository
from app.schemas.batch_schema import (
    BatchCreate,
    BatchUpdate
)


class BatchService:

    def create(
        self,
        db: Session,
        request: BatchCreate
    ):

        if repository.get_by_batch_number(
            db,
            request.batch_number
        ):
            raise HTTPException(
                status_code=400,
                detail="Batch Number Already Exists."
            )

        product = db.query(Product).filter(
            Product.id == request.product_id
        ).first()

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product Not Found."
            )

        warehouse = db.query(Warehouse).filter(
            Warehouse.id == request.warehouse_id
        ).first()

        if not warehouse:
            raise HTTPException(
                status_code=404,
                detail="Warehouse Not Found."
            )

        batch = Batch(**request.model_dump())

        return repository.create(
            db,
            batch
        )

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        batch_id: int
    ):

        batch = repository.get_by_id(
            db,
            batch_id
        )

        if not batch:
            raise HTTPException(
                status_code=404,
                detail="Batch Not Found."
            )

        return batch

    def update(
        self,
        db: Session,
        batch_id: int,
        request: BatchUpdate
    ):

        batch = repository.get_by_id(
            db,
            batch_id
        )

        if not batch:
            raise HTTPException(
                status_code=404,
                detail="Batch Not Found."
            )

        for key, value in request.model_dump().items():
            setattr(batch, key, value)

        return repository.update(
            db,
            batch
        )

    def delete(
        self,
        db: Session,
        batch_id: int
    ):

        batch = repository.get_by_id(
            db,
            batch_id
        )

        if not batch:
            raise HTTPException(
                status_code=404,
                detail="Batch Not Found."
            )

        repository.delete(
            db,
            batch
        )

        return {
            "message": "Batch Deleted Successfully"
        }


service = BatchService()