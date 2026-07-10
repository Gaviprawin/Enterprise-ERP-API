from datetime import date

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


class Shipment(Base):

    __tablename__ = "shipments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    shipment_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    sales_order_id = Column(
        Integer,
        ForeignKey("sales_orders.id"),
        nullable=False
    )

    shipment_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    expected_delivery = Column(
        Date,
        nullable=True
    )

    carrier = Column(
        String(100),
        nullable=True
    )

    tracking_number = Column(
        String(150),
        unique=True,
        nullable=True
    )

    shipping_method = Column(
        String(50),
        nullable=True
    )
    # AIR
    # ROAD
    # SEA
    # COURIER

    status = Column(
        String(30),
        default="PENDING"
    )
    # PENDING
    # PACKED
    # SHIPPED
    # IN_TRANSIT
    # DELIVERED
    # FAILED
    # RETURNED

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

    sales_order = relationship(
        "SalesOrder",
        back_populates="shipments"
    )

    items = relationship(
        "ShipmentItem",
        back_populates="shipment",
        cascade="all, delete-orphan"
    )