from sqlalchemy.orm import Session

from app.models.warehouse_model import Warehouse


class WarehouseRepository:

    def create(
        self,
        db: Session,
        warehouse: Warehouse
    ):
        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)
        return warehouse

    def get_all(
        self,
        db: Session
    ):
        return db.query(Warehouse).all()

    def get_by_id(
        self,
        db: Session,
        warehouse_id: int
    ):
        return (
            db.query(Warehouse)
            .filter(Warehouse.id == warehouse_id)
            .first()
        )

    def get_by_code(
        self,
        db: Session,
        code: str
    ):
        return (
            db.query(Warehouse)
            .filter(Warehouse.code == code)
            .first()
        )

    def update(
        self,
        db: Session,
        warehouse: Warehouse
    ):
        db.commit()
        db.refresh(warehouse)
        return warehouse

    def delete(
        self,
        db: Session,
        warehouse: Warehouse
    ):
        db.delete(warehouse)
        db.commit()


repository = WarehouseRepository()