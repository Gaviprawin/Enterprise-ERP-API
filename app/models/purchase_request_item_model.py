from sqlalchemy import (
    Column,
    Integer,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class PurchaseRequestItem(Base):

    __tablename__ = "purchase_request_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    purchase_request_id = Column(
        Integer,
        ForeignKey("purchase_requests.id"),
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

    estimated_price = Column(
        Float,
        nullable=False
    )

    subtotal = Column(
        Float,
        default=0
    )

    purchase_request = relationship(
        "PurchaseRequest",
        back_populates="items"
    )

    product = relationship(
        "Product"
    )