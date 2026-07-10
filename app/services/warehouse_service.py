from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.warehouse_model import Warehouse

from app.schemas.warehouse_schema import (
    WarehouseCreate,
    WarehouseUpdate
)

from app.repositories.warehouse_repository import repository


class WarehouseService:

    def create(
        self,
        db: Session,
        request: WarehouseCreate
    ):

        if repository.get_by_code(db, request.code):

            raise HTTPException(
                status_code=400,
                detail="Warehouse Code Already Exists."
            )

        warehouse = Warehouse(
            name=request.name,
            code=request.code,
            location=request.location,
            manager=request.manager,
            contact_number=request.contact_number,
            status=request.status
        )

        return repository.create(
            db,
            warehouse
        )

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        warehouse_id: int
    ):

        warehouse = repository.get_by_id(
            db,
            warehouse_id
        )

        if not warehouse:

            raise HTTPException(
                status_code=404,
                detail="Warehouse Not Found."
            )

        return warehouse

    def update(
        self,
        db: Session,
        warehouse_id: int,
        request: WarehouseUpdate
    ):

        warehouse = repository.get_by_id(
            db,
            warehouse_id
        )

        if not warehouse:

            raise HTTPException(
                status_code=404,
                detail="Warehouse Not Found."
            )

        warehouse.name = request.name
        warehouse.code = request.code
        warehouse.location = request.location
        warehouse.manager = request.manager
        warehouse.contact_number = request.contact_number
        warehouse.status = request.status

        return repository.update(
            db,
            warehouse
        )

    def delete(
        self,
        db: Session,
        warehouse_id: int
    ):

        warehouse = repository.get_by_id(
            db,
            warehouse_id
        )

        if not warehouse:

            raise HTTPException(
                status_code=404,
                detail="Warehouse Not Found."
            )

        repository.delete(
            db,
            warehouse
        )

        return {
            "message": "Warehouse Deleted Successfully"
        }


service = WarehouseService()