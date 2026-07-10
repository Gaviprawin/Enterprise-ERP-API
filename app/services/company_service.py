from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.company_model import Company
from app.repositories.company_repository import CompanyRepository
from app.schemas.company_schema import CompanyCreate, CompanyUpdate

repository = CompanyRepository()


class CompanyService:

    def create_company(
        self,
        db: Session,
        request: CompanyCreate
    ):

        existing_name = repository.get_by_name(db, request.name)

        if existing_name:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Company name already exists."
            )

        existing_email = repository.get_by_email(db, request.email)

        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Company email already exists."
            )

        company = Company(
            name=request.name,
            email=request.email,
            phone=request.phone,
            address=request.address
        )

        return repository.create(db, company)

    def get_all_companies(self, db: Session):
        return repository.get_all(db)

    def get_company_by_id(
        self,
        db: Session,
        company_id: int
    ):

        company = repository.get_by_id(db, company_id)

        if not company:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Company not found."
            )

        return company

    def update_company(
        self,
        db: Session,
        company_id: int,
        request: CompanyUpdate
    ):

        company = repository.get_by_id(db, company_id)

        if not company:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Company not found."
            )

        update_data = request.model_dump(exclude_unset=True)

        if "name" in update_data:
            existing = repository.get_by_name(db, update_data["name"])
            if existing and existing.id != company.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Company name already exists."
                )

        if "email" in update_data:
            existing = repository.get_by_email(db, update_data["email"])
            if existing and existing.id != company.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Company email already exists."
                )

        for key, value in update_data.items():
            setattr(company, key, value)

        return repository.update(db, company)

    def delete_company(
        self,
        db: Session,
        company_id: int
    ):

        company = repository.get_by_id(db, company_id)

        if not company:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Company not found."
            )

        return repository.delete(db, company)


service = CompanyService()