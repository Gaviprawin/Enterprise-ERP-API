from sqlalchemy import (
    Column,
    Integer,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class SalesQuotationItem(Base):

    __tablename__ = "sales_quotation_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    quotation_id = Column(
        Integer,
        ForeignKey("sales_quotations.id"),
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

    unit_price = Column(
        Float,
        nullable=False
    )

    discount = Column(
        Float,
        default=0
    )

    tax = Column(
        Float,
        default=0
    )

    total_price = Column(
        Float,
        nullable=False
    )

    quotation = relationship(
        "SalesQuotation",
        back_populates="items"
    )

    product = relationship(
        "Product",
        backref="sales_quotation_items"
    )