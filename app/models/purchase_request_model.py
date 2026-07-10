from datetime import date

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class PurchaseRequest(Base):

    __tablename__ = "purchase_requests"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    request_no = Column(
        String(50),
        unique=True,
        nullable=False
    )

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    request_date = Column(
        Date,
        default=date.today
    )

    priority = Column(
        String(20),
        default="MEDIUM"
    )

    status = Column(
        String(30),
        default="PENDING"
    )

    total_amount = Column(
        Float,
        default=0
    )

    remarks = Column(
        String(255)
    )

    employee = relationship(
        "Employee"
    )

    items = relationship(
        "PurchaseRequestItem",
        back_populates="purchase_request",
        cascade="all, delete-orphan"
    )