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


class VendorPayment(Base):

    __tablename__ = "vendor_payments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    payment_number = Column(
        String(50),
        unique=True,
        nullable=False
    )

    purchase_order_id = Column(
        Integer,
        ForeignKey("purchase_orders.id"),
        nullable=False
    )

    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id"),
        nullable=False
    )

    payment_date = Column(
        Date,
        nullable=False
    )

    payment_method = Column(
        String(50),
        nullable=False
    )

    reference_number = Column(
        String(100),
        nullable=True
    )

    amount = Column(
        Float,
        nullable=False
    )

    currency = Column(
        String(10),
        default="INR"
    )

    payment_status = Column(
        String(50),
        default="PENDING"
    )

    remarks = Column(
        String(255),
        nullable=True
    )


    vendor = relationship(
        "Vendor",
        back_populates="vendor_payments"
    )


    purchase_order = relationship(
        "PurchaseOrder",
        back_populates="vendor_payments"
    )