from datetime import date

from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Date,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


class Expense(Base):

    __tablename__ = "expenses"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    company_id = Column(
        Integer,
        ForeignKey("companies.id"),
        nullable=False
    )

    category = Column(
        String(100),
        nullable=False
    )
    # RENT
    # SALARY
    # ELECTRICITY
    # INTERNET
    # TRAVEL
    # MAINTENANCE
    # OFFICE_SUPPLIES
    # OTHER

    amount = Column(
        Float,
        nullable=False
    )

    expense_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    payment_method = Column(
        String(30),
        nullable=False
    )
    # CASH
    # UPI
    # CARD
    # BANK_TRANSFER
    # CHEQUE

    reference_number = Column(
        String(100),
        nullable=True
    )

    description = Column(
        String(500),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    company = relationship(
        "Company"
    )