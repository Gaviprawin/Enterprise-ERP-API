from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.stock_movement_model import StockMovement

from app.repositories.stock_movement_repository import repository

from app.schemas.stock_movement_schema import (
    StockMovementCreate
)


class StockMovementService:

    def create(
        self,
        db: Session,
        request: StockMovementCreate
    ):

        movement = StockMovement(

            warehouse_id=request.warehouse_id,

            product_id=request.product_id,

            movement_type=request.movement_type,

            quantity=request.quantity,

            reference=request.reference,

            remarks=request.remarks

        )

        return repository.create(
            db,
            movement
        )

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        movement_id: int
    ):

        movement = repository.get_by_id(
            db,
            movement_id
        )

        if not movement:

            raise HTTPException(
                status_code=404,
                detail="Stock Movement Not Found."
            )

        return movement

    def delete(
        self,
        db: Session,
        movement_id: int
    ):

        movement = repository.get_by_id(
            db,
            movement_id
        )

        if not movement:

            raise HTTPException(
                status_code=404,
                detail="Stock Movement Not Found."
            )

        repository.delete(
            db,
            movement
        )

        return {
            "message": "Stock Movement Deleted Successfully"
        }


service = StockMovementService()