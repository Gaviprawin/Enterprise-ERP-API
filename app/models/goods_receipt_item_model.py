from sqlalchemy import (
    Column,
    Integer,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class GoodsReceiptItem(Base):

    __tablename__ = "goods_receipt_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    goods_receipt_id = Column(
        Integer,
        ForeignKey("goods_receipts.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    ordered_quantity = Column(
        Float,
        nullable=False
    )

    received_quantity = Column(
        Float,
        nullable=False
    )

    accepted_quantity = Column(
        Float,
        nullable=False
    )

    rejected_quantity = Column(
        Float,
        default=0
    )

    unit_price = Column(
        Float,
        nullable=False
    )

    subtotal = Column(
        Float,
        nullable=False
    )

    goods_receipt = relationship(
        "GoodsReceipt",
        back_populates="items"
    )

    product = relationship(
        "Product",
        backref="goods_receipt_items"
    )