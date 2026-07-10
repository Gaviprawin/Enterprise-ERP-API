from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.branch_schema import (
    BranchCreate,
    BranchUpdate,
    BranchResponse
)

from app.services.branch_service import service

from app.dependencies.permission_dependency import (
    require_permission
)

router = APIRouter(
    prefix="/branches",
    tags=["Branches"]
)


@router.post(
    "/",
    response_model=BranchResponse
)
def create_branch(
    request: BranchCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("branch:create")
    )
):
    return service.create_branch(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[BranchResponse]
)
def get_all_branches(
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("branch:view")
    )
):
    return service.get_all_branches(db)


@router.get(
    "/{branch_id}",
    response_model=BranchResponse
)
def get_branch(
    branch_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("branch:view")
    )
):
    return service.get_branch_by_id(
        db,
        branch_id
    )


@router.put(
    "/{branch_id}",
    response_model=BranchResponse
)
def update_branch(
    branch_id: int,
    request: BranchUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("branch:update")
    )
):
    return service.update_branch(
        db,
        branch_id,
        request
    )


@router.delete("/{branch_id}")
def delete_branch(
    branch_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("branch:delete")
    )
):
    return service.delete_branch(
        db,
        branch_id
    )