from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from app.services.employee_service import service

from app.dependencies.permission_dependency import (
    require_permission
)

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.post(
    "/",
    response_model=EmployeeResponse
)
def create_employee(
    request: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_permission("employee:create"))
):
    return service.create_employee(db, request)


@router.get(
    "/",
    response_model=List[EmployeeResponse]
)
def get_all(
    db: Session = Depends(get_db),
    current_user=Depends(require_permission("employee:view"))
):
    return service.get_all(db)


@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_permission("employee:view"))
):
    return service.get_by_id(db, employee_id)


@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    request: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_permission("employee:update"))
):
    return service.update_employee(
        db,
        employee_id,
        request
    )


@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_permission("employee:delete"))
):
    return service.delete_employee(
        db,
        employee_id
    )