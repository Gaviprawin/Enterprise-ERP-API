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


class SupplierPayment(Base):

    __tablename__ = "supplier_payments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id"),
        nullable=False
    )

    purchase_id = Column(
        Integer,
        ForeignKey("purchases.id"),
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
    # CHEQUE
    # UPI
    # BANK_TRANSFER
    # CARD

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

    vendor = relationship(
        "Vendor"
    )

    purchase = relationship(
        "Purchase"
    )