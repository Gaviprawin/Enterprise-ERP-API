from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.models.vendor_model import Vendor
from app.schemas.vendor_schema import (
    VendorCreate,
    VendorUpdate
)

from app.repositories.vendor_repository import repository


class VendorService:

    def create_vendor(
        self,
        db: Session,
        request: VendorCreate
    ):

        existing = repository.get_by_email(
            db,
            request.email
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Vendor email already exists."
            )

        vendor = Vendor(**request.model_dump())

        return repository.create(db, vendor)

    def get_all(self, db: Session):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        vendor_id: int
    ):

        vendor = repository.get_by_id(
            db,
            vendor_id
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor not found."
            )

        return vendor

    def update_vendor(
        self,
        db: Session,
        vendor_id: int,
        request: VendorUpdate
    ):

        vendor = repository.get_by_id(
            db,
            vendor_id
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor not found."
            )

        for key, value in request.model_dump(
            exclude_unset=True
        ).items():
            setattr(vendor, key, value)

        repository.update(db)

        return vendor

    def delete_vendor(
        self,
        db: Session,
        vendor_id: int
    ):

        vendor = repository.get_by_id(
            db,
            vendor_id
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor not found."
            )

        repository.delete(db, vendor)

        return {
            "message": "Vendor deleted successfully."
        }


service = VendorService()