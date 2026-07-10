from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)
from sqlalchemy.orm import relationship

from app.database.base import Base


class Barcode(Base):

    __tablename__ = "barcodes"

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

    barcode = Column(
        String(100),
        unique=True,
        nullable=False
    )

    barcode_type = Column(
        String(30),
        default="CODE128"
    )

    product = relationship(
        "Product",
        backref="barcodes"
    )