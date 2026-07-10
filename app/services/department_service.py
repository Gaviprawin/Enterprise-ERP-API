from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.department_model import Department

from app.repositories.department_repository import repository
from app.repositories.branch_repository import BranchRepository

from app.schemas.department_schema import (
    DepartmentCreate,
    DepartmentUpdate
)

branch_repository = BranchRepository()


class DepartmentService:

    def create_department(
        self,
        db: Session,
        request: DepartmentCreate
    ):

        # Check Branch Exists
        branch = branch_repository.get_by_id(
            db,
            request.branch_id
        )

        if not branch:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Branch not found."
            )

        # Duplicate Department Check
        existing = repository.get_by_name(
            db,
            request.branch_id,
            request.name
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Department already exists in this branch."
            )

        department = Department(
            branch_id=request.branch_id,
            name=request.name
        )

        return repository.create(
            db,
            department
        )

    def get_all_departments(
        self,
        db: Session
    ):
        return repository.get_all(db)

    def get_department_by_id(
        self,
        db: Session,
        department_id: int
    ):

        department = repository.get_by_id(
            db,
            department_id
        )

        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found."
            )

        return department

    def update_department(
        self,
        db: Session,
        department_id: int,
        request: DepartmentUpdate
    ):

        department = repository.get_by_id(
            db,
            department_id
        )

        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found."
            )

        update_data = request.model_dump(
            exclude_unset=True
        )

        # Validate branch if changed
        if "branch_id" in update_data:
            branch = branch_repository.get_by_id(
                db,
                update_data["branch_id"]
            )

            if not branch:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Branch not found."
                )

        # Check duplicate name if name/branch changed
        branch_id = update_data.get("branch_id", department.branch_id)
        dept_name = update_data.get("name", department.name)

        existing = repository.get_by_name(
            db,
            branch_id,
            dept_name
        )

        if existing and existing.id != department.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Department already exists in this branch."
            )

        for key, value in update_data.items():
            setattr(department, key, value)

        return repository.update(
            db,
            department
        )

    def delete_department(
        self,
        db: Session,
        department_id: int
    ):

        department = repository.get_by_id(
            db,
            department_id
        )

        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found."
            )

        repository.delete(
            db,
            department
        )

        return {
            "message": "Department deleted successfully."
        }


service = DepartmentService()