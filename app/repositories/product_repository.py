from sqlalchemy.orm import Session

from app.models.product_model import Product


class ProductRepository:

    def create(self, db: Session, product: Product):
        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    def get_all(self, db: Session):
        return db.query(Product).all()

    def get_by_id(self, db: Session, product_id: int):
        return db.query(Product).filter(Product.id == product_id).first()

    def get_by_sku(self, db: Session, sku: str):
        return db.query(Product).filter(Product.sku == sku).first()

    def update(self, db: Session, product: Product):
        db.commit()
        db.refresh(product)
        return product

    def delete(self, db: Session, product: Product):
        db.delete(product)
        db.commit()


repository = ProductRepository()