from sqlalchemy.orm import Session

from app.models.warehouse_product_model import WarehouseProduct


class WarehouseProductRepository:

    def create(
        self,
        db: Session,
        stock: WarehouseProduct
    ):
        db.add(stock)
        db.commit()
        db.refresh(stock)
        return stock

    def get_all(
        self,
        db: Session
    ):
        return db.query(WarehouseProduct).all()

    def get_by_id(
        self,
        db: Session,
        stock_id: int
    ):
        return (
            db.query(WarehouseProduct)
            .filter(
                WarehouseProduct.id == stock_id
            )
            .first()
        )

    def get_stock(
        self,
        db: Session,
        warehouse_id: int,
        product_id: int
    ):
        return (
            db.query(WarehouseProduct)
            .filter(
                WarehouseProduct.warehouse_id == warehouse_id,
                WarehouseProduct.product_id == product_id
            )
            .first()
        )

    def update(
        self,
        db: Session,
        stock: WarehouseProduct
    ):
        db.commit()
        db.refresh(stock)
        return stock

    def delete(
        self,
        db: Session,
        stock: WarehouseProduct
    ):
        db.delete(stock)
        db.commit()


repository = WarehouseProductRepository()