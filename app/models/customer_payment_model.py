from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Date,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import date

from app.database.base import Base


class CustomerPayment(Base):
    __tablename__ = "customer_payments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    sale_id = Column(
        Integer,
        ForeignKey("sales.id"),
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    payment_method = Column(
        String(30),
        nullable=False
    )
    # CASH
    # CARD
    # UPI
    # BANK_TRANSFER
    # CHEQUE

    payment_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    reference_number = Column(
        String(100),
        nullable=True
    )

    remarks = Column(
        String(500),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    customer = relationship(
        "Customer"
    )

    sale = relationship(
        "Sale"
    )