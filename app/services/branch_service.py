from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.branch_model import Branch

from app.repositories.branch_repository import repository
from app.repositories.company_repository import CompanyRepository

from app.schemas.branch_schema import (
    BranchCreate,
    BranchUpdate
)

company_repository = CompanyRepository()


class BranchService:

    def create_branch(
        self,
        db: Session,
        request: BranchCreate
    ):

        company = company_repository.get_by_id(
            db,
            request.company_id
        )

        if not company:
            raise HTTPException(
                status_code=404,
                detail="Company not found"
            )

        existing = repository.get_by_name(
            db,
            request.company_id,
            request.name
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Branch already exists."
            )

        branch = Branch(
            company_id=request.company_id,
            name=request.name,
            city=request.city,
            state=request.state
        )

        return repository.create(db, branch)

    def get_all_branches(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_branch_by_id(
        self,
        db: Session,
        branch_id: int
    ):

        branch = repository.get_by_id(
            db,
            branch_id
        )

        if not branch:
            raise HTTPException(
                status_code=404,
                detail="Branch not found."
            )

        return branch

    def update_branch(
        self,
        db: Session,
        branch_id: int,
        request: BranchUpdate
    ):

        branch = repository.get_by_id(
            db,
            branch_id
        )

        if not branch:
            raise HTTPException(
                status_code=404,
                detail="Branch not found."
            )

        update_data = request.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(branch, key, value)

        return repository.update(
            db,
            branch
        )

    def delete_branch(
        self,
        db: Session,
        branch_id: int
    ):

        branch = repository.get_by_id(
            db,
            branch_id
        )

        if not branch:
            raise HTTPException(
                status_code=404,
                detail="Branch not found."
            )

        repository.delete(
            db,
            branch
        )

        return {
            "message": "Branch deleted successfully."
        }


service = BranchService()