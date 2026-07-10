from datetime import date

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


class SalesQuotation(Base):

    __tablename__ = "sales_quotations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    quotation_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    quotation_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    valid_until = Column(
        Date,
        nullable=False
    )

    subtotal = Column(
        Float,
        default=0
    )

    discount = Column(
        Float,
        default=0
    )

    tax = Column(
        Float,
        default=0
    )

    total_amount = Column(
        Float,
        default=0
    )

    currency = Column(
        String(10),
        default="INR"
    )

    status = Column(
        String(30),
        default="DRAFT"
    )
    # DRAFT
    # SENT
    # ACCEPTED
    # REJECTED
    # EXPIRED

    remarks = Column(
        String(500),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    customer = relationship(
        "Customer",
        backref="sales_quotations"
    )

    items = relationship(
        "SalesQuotationItem",
        back_populates="quotation",
        cascade="all, delete-orphan"
    )

    sales_orders = relationship(
        "SalesOrder",
        back_populates="quotation"
    )