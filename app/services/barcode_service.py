from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.barcode_model import Barcode
from app.models.product_model import Product

from app.repositories.barcode_repository import repository
from app.schemas.barcode_schema import (
    BarcodeCreate,
    BarcodeUpdate
)


class BarcodeService:

    def create(
        self,
        db: Session,
        request: BarcodeCreate
    ):

        if repository.get_by_barcode(
            db,
            request.barcode
        ):
            raise HTTPException(
                status_code=400,
                detail="Barcode Already Exists."
            )

        product = db.query(Product).filter(
            Product.id == request.product_id
        ).first()

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product Not Found."
            )

        barcode = Barcode(**request.model_dump())

        return repository.create(
            db,
            barcode
        )

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        barcode_id: int
    ):

        barcode = repository.get_by_id(
            db,
            barcode_id
        )

        if not barcode:
            raise HTTPException(
                status_code=404,
                detail="Barcode Not Found."
            )

        return barcode

    def update(
        self,
        db: Session,
        barcode_id: int,
        request: BarcodeUpdate
    ):

        barcode = repository.get_by_id(
            db,
            barcode_id
        )

        if not barcode:
            raise HTTPException(
                status_code=404,
                detail="Barcode Not Found."
            )

        for key, value in request.model_dump().items():
            setattr(barcode, key, value)

        return repository.update(
            db,
            barcode
        )

    def delete(
        self,
        db: Session,
        barcode_id: int
    ):

        barcode = repository.get_by_id(
            db,
            barcode_id
        )

        if not barcode:
            raise HTTPException(
                status_code=404,
                detail="Barcode Not Found."
            )

        repository.delete(
            db,
            barcode
        )

        return {
            "message": "Barcode Deleted Successfully"
        }


service = BarcodeService()