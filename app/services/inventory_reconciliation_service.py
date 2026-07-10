from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.inventory_reconciliation_model import InventoryReconciliation

from app.repositories.inventory_reconciliation_repository import repository

from app.schemas.inventory_reconciliation_schema import (
    InventoryReconciliationCreate,
    InventoryReconciliationUpdate
)


class InventoryReconciliationService:

    def create(
        self,
        db: Session,
        request: InventoryReconciliationCreate
    ):

        product = repository.get_product(
            db,
            request.product_id
        )

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product Not Found"
            )

        system_qty = product.stock_quantity

        difference = (
            request.physical_quantity
            - system_qty
        )

        reconciliation = InventoryReconciliation(
            warehouse_id=request.warehouse_id,
            product_id=request.product_id,
            system_quantity=system_qty,
            physical_quantity=request.physical_quantity,
            difference=difference,
            remarks=request.remarks
        )

        product.stock_quantity = request.physical_quantity

        return repository.create(
            db,
            reconciliation
        )

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        reconciliation_id: int
    ):
        reconciliation = repository.get_by_id(
            db,
            reconciliation_id
        )

        if not reconciliation:
            raise HTTPException(
                status_code=404,
                detail="Record Not Found"
            )

        return reconciliation

    def update(
        self,
        db: Session,
        reconciliation_id: int,
        request: InventoryReconciliationUpdate
    ):

        reconciliation = repository.get_by_id(
            db,
            reconciliation_id
        )

        if not reconciliation:
            raise HTTPException(
                status_code=404,
                detail="Record Not Found"
            )

        product = repository.get_product(
            db,
            reconciliation.product_id
        )

        reconciliation.physical_quantity = request.physical_quantity

        reconciliation.difference = (
            request.physical_quantity
            - reconciliation.system_quantity
        )

        reconciliation.remarks = request.remarks

        product.stock_quantity = request.physical_quantity

        return repository.update(
            db,
            reconciliation
        )

    def delete(
        self,
        db: Session,
        reconciliation_id: int
    ):

        reconciliation = repository.get_by_id(
            db,
            reconciliation_id
        )

        if not reconciliation:
            raise HTTPException(
                status_code=404,
                detail="Record Not Found"
            )

        repository.delete(
            db,
            reconciliation
        )

        return {
            "message":
            "Inventory Reconciliation Deleted Successfully"
        }


service = InventoryReconciliationService()