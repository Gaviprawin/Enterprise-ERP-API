from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import relationship

from app.database.base import Base


class InventoryReconciliation(Base):

    __tablename__ = "inventory_reconciliations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    system_quantity = Column(
        Integer,
        nullable=False
    )

    physical_quantity = Column(
        Integer,
        nullable=False
    )

    difference = Column(
        Integer,
        nullable=False
    )

    remarks = Column(
        String(255)
    )

    reconciled_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    warehouse = relationship(
        "Warehouse"
    )

    product = relationship(
        "Product"
    )