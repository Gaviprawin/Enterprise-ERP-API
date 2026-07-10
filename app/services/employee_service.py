from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.employee_model import Employee

from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate
)

from app.repositories.employee_repository import repository

from app.repositories.company_repository import CompanyRepository
from app.repositories.branch_repository import BranchRepository
from app.repositories.department_repository import DepartmentRepository
from app.repositories.team_repository import TeamRepository


company_repository = CompanyRepository()
branch_repository = BranchRepository()
department_repository = DepartmentRepository()
team_repository = TeamRepository()


class EmployeeService:

    def generate_employee_code(self, db: Session):

        last_employee = repository.get_last_employee(db)

        if not last_employee:
            return "EMP000001"

        number = int(last_employee.employee_code.replace("EMP", ""))

        return f"EMP{number + 1:06d}"


    def create_employee(
        self,
        db: Session,
        request: EmployeeCreate
    ):

        if not company_repository.get_by_id(db, request.company_id):
            raise HTTPException(
                status_code=404,
                detail="Company not found."
            )

        if not branch_repository.get_by_id(db, request.branch_id):
            raise HTTPException(
                status_code=404,
                detail="Branch not found."
            )

        if not department_repository.get_by_id(db, request.department_id):
            raise HTTPException(
                status_code=404,
                detail="Department not found."
            )

        if not team_repository.get_by_id(db, request.team_id):
            raise HTTPException(
                status_code=404,
                detail="Team not found."
            )

        if repository.get_by_email(db, request.email):
            raise HTTPException(
                status_code=400,
                detail="Email already exists."
            )

        if repository.get_by_phone(db, request.phone):
            raise HTTPException(
                status_code=400,
                detail="Phone already exists."
            )

        employee = Employee(

            employee_code=self.generate_employee_code(db),

            company_id=request.company_id,
            branch_id=request.branch_id,
            department_id=request.department_id,
            team_id=request.team_id,

            first_name=request.first_name,
            last_name=request.last_name,

            email=request.email,
            phone=request.phone,

            designation=request.designation,

            date_of_joining=request.date_of_joining,

            salary=request.salary,

            status="ACTIVE"
        )

        return repository.create(db, employee)


    def get_all(self, db: Session):
        return repository.get_all(db)


    def get_by_id(
        self,
        db: Session,
        employee_id: int
    ):

        employee = repository.get_by_id(db, employee_id)

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found."
            )

        return employee


    def update_employee(
        self,
        db: Session,
        employee_id: int,
        request: EmployeeUpdate
    ):

        employee = repository.get_by_id(db, employee_id)

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found."
            )

        update_data = request.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(employee, key, value)

        return repository.update(db, employee)


    def delete_employee(
        self,
        db: Session,
        employee_id: int
    ):

        employee = repository.get_by_id(db, employee_id)

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found."
            )

        repository.delete(db, employee)

        return {
            "message": "Employee deleted successfully."
        }


service = EmployeeService()