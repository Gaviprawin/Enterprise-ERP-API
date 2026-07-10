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


class SalesOrder(Base):

    __tablename__ = "sales_orders"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    sales_order_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    quotation_id = Column(
        Integer,
        ForeignKey("sales_quotations.id"),
        nullable=False
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    order_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    expected_delivery = Column(
        Date,
        nullable=True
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
        default="PENDING"
    )
    # PENDING
    # CONFIRMED
    # PROCESSING
    # SHIPPED
    # DELIVERED
    # CANCELLED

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

    quotation = relationship(
        "SalesQuotation",
        back_populates="sales_orders"
    )

    customer = relationship(
        "Customer",
        backref="sales_orders"
    )

    items = relationship(
        "SalesOrderItem",
        back_populates="sales_order",
        cascade="all, delete-orphan"
    )

    shipments = relationship(
        "Shipment",
        back_populates="sales_order"
    )