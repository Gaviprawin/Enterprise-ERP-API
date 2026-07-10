from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.employee_model import Employee
from app.models.purchase_request_model import PurchaseRequest
from app.models.purchase_request_item_model import PurchaseRequestItem

from app.repositories.purchase_request_repository import repository

from app.schemas.purchase_request_schema import (
    PurchaseRequestCreate,
    PurchaseRequestUpdate
)


class PurchaseRequestService:

    # ----------------------------------------
    # Create Purchase Request
    # ----------------------------------------

    def create(
        self,
        db: Session,
        request: PurchaseRequestCreate
    ):

        # ------------------------------
        # Duplicate Request Number
        # ------------------------------

        if repository.get_by_number(
            db,
            request.request_no
        ):
            raise HTTPException(
                status_code=400,
                detail="Purchase Request Number Already Exists."
            )

        # ------------------------------
        # Employee Validation
        # ------------------------------

        employee = (
            db.query(Employee)
            .filter(
                Employee.id == request.employee_id
            )
            .first()
        )

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee Not Found."
            )

        total_amount = 0

        purchase_request = PurchaseRequest(

            request_no=request.request_no,

            employee_id=request.employee_id,

            request_date=request.request_date,

            priority=request.priority,

            status=request.status,

            remarks=request.remarks,

            total_amount=0

        )

        repository.create_request(
            db,
            purchase_request
        )

        # ------------------------------
        # Request Items
        # ------------------------------

        for item in request.items:

            product = repository.get_product(
                db,
                item.product_id
            )

            if not product:

                db.rollback()

                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} Not Found."
                )

            subtotal = (
                item.quantity *
                item.estimated_price
            )

            request_item = PurchaseRequestItem(

                purchase_request_id=purchase_request.id,

                product_id=item.product_id,

                quantity=item.quantity,

                estimated_price=item.estimated_price,

                subtotal=subtotal

            )

            repository.create_request_item(
                db,
                request_item
            )

            total_amount += subtotal

        purchase_request.total_amount = total_amount

        db.commit()

        db.refresh(
            purchase_request
        )

        return purchase_request

    # ----------------------------------------
    # Get All
    # ----------------------------------------

    def get_all(
        self,
        db: Session
    ):
        return repository.get_all(db)

    # ----------------------------------------
    # Get By ID
    # ----------------------------------------

    def get_by_id(
        self,
        db: Session,
        request_id: int
    ):

        purchase_request = repository.get_by_id(
            db,
            request_id
        )

        if not purchase_request:
            raise HTTPException(
                status_code=404,
                detail="Purchase Request Not Found."
            )

        return purchase_request

    # ----------------------------------------
    # Update
    # ----------------------------------------

    def update(
        self,
        db: Session,
        request_id: int,
        request: PurchaseRequestUpdate
    ):

        purchase_request = repository.get_by_id(
            db,
            request_id
        )

        if not purchase_request:
            raise HTTPException(
                status_code=404,
                detail="Purchase Request Not Found."
            )

        purchase_request.priority = request.priority
        purchase_request.status = request.status
        purchase_request.remarks = request.remarks

        return repository.update(
            db,
            purchase_request
        )

    # ----------------------------------------
    # Delete
    # ----------------------------------------

    def delete(
        self,
        db: Session,
        request_id: int
    ):

        purchase_request = repository.get_by_id(
            db,
            request_id
        )

        if not purchase_request:
            raise HTTPException(
                status_code=404,
                detail="Purchase Request Not Found."
            )

        repository.delete(
            db,
            purchase_request
        )

        return {
            "message": "Purchase Request Deleted Successfully"
        }


service = PurchaseRequestService()