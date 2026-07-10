from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


class Inventory(Base):

    __tablename__ = "inventory"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False,
        unique=True
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id"),
        nullable=False
    )

    quantity = Column(
        Integer,
        default=0,
        nullable=False
    )

    reserved_quantity = Column(
        Integer,
        default=0,
        nullable=False
    )

    available_quantity = Column(
        Integer,
        default=0,
        nullable=False
    )

    reorder_level = Column(
        Integer,
        default=10,
        nullable=False
    )

    average_cost = Column(
        Float,
        default=0
    )

    status = Column(
        String(30),
        default="IN_STOCK"
    )
    # IN_STOCK
    # LOW_STOCK
    # OUT_OF_STOCK
    # DISCONTINUED

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    product = relationship(
        "Product",
        backref="inventory"
    )

    warehouse = relationship(
        "Warehouse",
        backref="inventory"
    )

    # transactions = relationship(
    #     "StockTransaction",
    #     back_populates="inventory",
    #     cascade="all, delete-orphan"
    # )