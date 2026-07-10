from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.department_schema import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse
)

from app.services.department_service import service

from app.dependencies.permission_dependency import (
    require_permission
)

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


@router.post(
    "/",
    response_model=DepartmentResponse
)
def create_department(
    request: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("department:create")
    )
):
    return service.create_department(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[DepartmentResponse]
)
def get_all_departments(
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("department:view")
    )
):
    return service.get_all_departments(db)


@router.get(
    "/{department_id}",
    response_model=DepartmentResponse
)
def get_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("department:view")
    )
):
    return service.get_department_by_id(
        db,
        department_id
    )


@router.put(
    "/{department_id}",
    response_model=DepartmentResponse
)
def update_department(
    department_id: int,
    request: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("department:update")
    )
):
    return service.update_department(
        db,
        department_id,
        request
    )


@router.delete("/{department_id}")
def delete_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("department:delete")
    )
):
    return service.delete_department(
        db,
        department_id
    )