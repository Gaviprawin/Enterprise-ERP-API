from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    ForeignKey
)
from sqlalchemy.orm import relationship

from app.database.base import Base


class Batch(Base):

    __tablename__ = "batches"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id"),
        nullable=False
    )

    batch_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    manufacture_date = Column(Date)

    expiry_date = Column(Date)

    quantity = Column(
        Integer,
        default=0
    )

    product = relationship(
        "Product",
        backref="batches"
    )

    warehouse = relationship(
        "Warehouse",
        backref="batches"
    )