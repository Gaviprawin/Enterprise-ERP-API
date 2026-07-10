from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database.database import get_db
from app.dependencies.permission_dependency import require_permission

from app.schemas.company_schema import (
    CompanyCreate,
    CompanyUpdate,
    CompanyResponse
)

from app.services.company_service import service

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)


@router.post(
    "/",
    response_model=CompanyResponse
)
def create_company(
    request: CompanyCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("company:create")
    )
):
    return service.create_company(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[CompanyResponse]
)
def get_all_companies(
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("company:view")
    )
):
    return service.get_all_companies(db)


@router.get(
    "/{company_id}",
    response_model=CompanyResponse
)
def get_company(
    company_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("company:view")
    )
):
    return service.get_company_by_id(
        db,
        company_id
    )


@router.put(
    "/{company_id}",
    response_model=CompanyResponse
)
def update_company(
    company_id: int,
    request: CompanyUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("company:update")
    )
):
    return service.update_company(
        db,
        company_id,
        request
    )


@router.delete("/{company_id}")
def delete_company(
    company_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("company:delete")
    )
):
    service.delete_company(
        db,
        company_id
    )

    return {
        "message": "Company deleted successfully."
    }