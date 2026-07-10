from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.models.category_model import Category
from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate
)

from app.repositories.category_repository import repository


class CategoryService:

    def create_category(
        self,
        db: Session,
        request: CategoryCreate
    ):

        existing = repository.get_by_name(
            db,
            request.name
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Category already exists."
            )

        category = Category(**request.model_dump())

        return repository.create(db, category)

    def get_all(self, db: Session):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        category_id: int
    ):

        category = repository.get_by_id(
            db,
            category_id
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found."
            )

        return category

    def update_category(
        self,
        db: Session,
        category_id: int,
        request: CategoryUpdate
    ):

        category = repository.get_by_id(
            db,
            category_id
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found."
            )

        for key, value in request.model_dump(
            exclude_unset=True
        ).items():
            setattr(category, key, value)

        repository.update(db)

        return category

    def delete_category(
        self,
        db: Session,
        category_id: int
    ):

        category = repository.get_by_id(
            db,
            category_id
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found."
            )

        repository.delete(db, category)

        return {
            "message": "Category deleted successfully."
        }


service = CategoryService()