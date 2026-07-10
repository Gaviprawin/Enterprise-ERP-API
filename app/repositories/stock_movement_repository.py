from sqlalchemy.orm import Session

from app.models.stock_movement_model import StockMovement


class StockMovementRepository:

    def create(
        self,
        db: Session,
        movement: StockMovement
    ):
        db.add(movement)
        db.commit()
        db.refresh(movement)
        return movement

    def get_all(
        self,
        db: Session
    ):
        return db.query(StockMovement).all()

    def get_by_id(
        self,
        db: Session,
        movement_id: int
    ):
        return (
            db.query(StockMovement)
            .filter(
                StockMovement.id == movement_id
            )
            .first()
        )

    def delete(
        self,
        db: Session,
        movement: StockMovement
    ):
        db.delete(movement)
        db.commit()


repository = StockMovementRepository()