from sqlalchemy import (
    Column,
    Integer,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class ShipmentItem(Base):

    __tablename__ = "shipment_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    shipment_id = Column(
        Integer,
        ForeignKey("shipments.id"),
        nullable=False
    )

    sales_order_item_id = Column(
        Integer,
        ForeignKey("sales_order_items.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    quantity = Column(
        Integer,
        nullable=False
    )

    shipped_quantity = Column(
        Integer,
        default=0
    )

    unit_price = Column(
        Float,
        nullable=False
    )

    total = Column(
        Float,
        nullable=False
    )

    shipment = relationship(
        "Shipment",
        back_populates="items"
    )

    sales_order_item = relationship(
        "SalesOrderItem"
    )

    product = relationship(
        "Product"
    )