from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict
from typing import Optional


class EmployeeCreate(BaseModel):

    company_id: int
    branch_id: int
    department_id: int
    team_id: int

    first_name: str
    last_name: Optional[str] = None

    email: str
    phone: str

    designation: str

    date_of_joining: date

    salary: Decimal


class EmployeeUpdate(BaseModel):

    company_id: Optional[int] = None
    branch_id: Optional[int] = None
    department_id: Optional[int] = None
    team_id: Optional[int] = None

    first_name: Optional[str] = None
    last_name: Optional[str] = None

    email: Optional[str] = None
    phone: Optional[str] = None

    designation: Optional[str] = None

    date_of_joining: Optional[date] = None

    salary: Optional[Decimal] = None

    status: Optional[str] = None


class EmployeeResponse(BaseModel):

    id: int
    employee_code: str

    company_id: int
    branch_id: int
    department_id: int
    team_id: int

    first_name: str
    last_name: Optional[str]

    email: str
    phone: str

    designation: str

    date_of_joining: date

    salary: Decimal

    status: str

    model_config = ConfigDict(from_attributes=True)