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


class StockTransaction(Base):

    __tablename__ = "stock_transactions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    inventory_id = Column(
        Integer,
        ForeignKey("inventory.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    transaction_type = Column(
        String(30),
        nullable=False
    )
    # IN
    # OUT
    # ADJUSTMENT
    # RETURN

    quantity = Column(
        Integer,
        nullable=False
    )

    reference_type = Column(
        String(50),
        nullable=True
    )
    # PURCHASE
    # SALES
    # SHIPMENT
    # MANUAL

    reference_id = Column(
        Integer,
        nullable=True
    )

    transaction_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    remarks = Column(
        String(500),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    # inventory = relationship(
    #     "Inventory",
    #     back_populates="transactions"
    # )

    product = relationship(
        "Product"
    )