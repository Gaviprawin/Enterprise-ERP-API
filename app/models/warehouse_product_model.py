from sqlalchemy import (
    Column,
    Integer,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class WarehouseProduct(Base):

    __tablename__ = "warehouse_products"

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

    quantity = Column(
        Integer,
        default=0
    )

    warehouse = relationship(
        "Warehouse",
        backref="products"
    )

    product = relationship(
        "Product"
    )