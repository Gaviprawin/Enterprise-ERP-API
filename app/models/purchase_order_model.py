from datetime import date

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class PurchaseOrder(Base):

    __tablename__ = "purchase_orders"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    po_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    quotation_id = Column(
        Integer,
        ForeignKey("purchase_quotations.id"),
        nullable=False
    )

    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id"),
        nullable=False
    )

    order_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    expected_delivery = Column(
        Date,
        nullable=False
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
        String(500),
        nullable=True
    )

    quotation = relationship(
        "PurchaseQuotation",
        backref="purchase_orders"
    )

    vendor = relationship(
        "Vendor",
        backref="purchase_orders"
    )

    items = relationship(
        "PurchaseOrderItem",
        back_populates="purchase_order",
        cascade="all, delete-orphan"
    )

    vendor_payments = relationship(
        "VendorPayment",
        back_populates="purchase_order"
    )