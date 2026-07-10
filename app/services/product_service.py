from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.product_model import Product
from app.repositories.product_repository import repository
from app.schemas.product_schema import ProductCreate, ProductUpdate
from app.core.logger import logger


class ProductService:

    def create_product(self, db: Session, request: ProductCreate):

        logger.info("Creating Product")

        if repository.get_by_sku(db, request.sku):
            raise HTTPException(400, "SKU already exists")

        product = Product(**request.model_dump())
        logger.info("Product Created Successfully")

        return repository.create(db, product)
    
        

    def get_all(self, db: Session):
        return repository.get_all(db)

    def get_by_id(self, db: Session, product_id: int):

        product = repository.get_by_id(db, product_id)

        if not product:
            raise HTTPException(404, "Product Not Found")

        return product

    def update_product(self, db: Session, product_id: int, request: ProductUpdate):

        product = repository.get_by_id(db, product_id)

        if not product:
            raise HTTPException(404, "Product Not Found")

        for key, value in request.model_dump(exclude_unset=True).items():
            setattr(product, key, value)

        return repository.update(db, product)

    def delete_product(self, db: Session, product_id: int):

        product = repository.get_by_id(db, product_id)

        if not product:
            raise HTTPException(404, "Product Not Found")

        repository.delete(db, product)

        return {
            "message": "Product Deleted Successfully"
        }


service = ProductService()