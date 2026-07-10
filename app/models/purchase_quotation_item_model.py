from sqlalchemy import (
    Column,
    Integer,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class PurchaseQuotationItem(Base):

    __tablename__ = "purchase_quotation_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    quotation_id = Column(
        Integer,
        ForeignKey("purchase_quotations.id"),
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

    quoted_price = Column(
        Float,
        nullable=False
    )

    subtotal = Column(
        Float,
        nullable=False
    )

    quotation = relationship(
        "PurchaseQuotation",
        back_populates="items"
    )

    product = relationship(
        "Product"
    )