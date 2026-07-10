from datetime import date

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class PurchaseReturn(Base):

    __tablename__ = "purchase_returns"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    return_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    goods_receipt_id = Column(
        Integer,
        ForeignKey("goods_receipts.id"),
        nullable=False
    )

    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id"),
        nullable=False
    )

    return_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    reason = Column(
        String(500),
        nullable=True
    )

    status = Column(
        String(30),
        default="PENDING"
    )

    total_amount = Column(
        Float,
        default=0
    )

    remarks = Column(
        String(500),
        nullable=True
    )

    goods_receipt = relationship(
        "GoodsReceipt",
        backref="purchase_returns"
    )

    vendor = relationship(
        "Vendor",
        backref="purchase_returns"
    )

    items = relationship(
        "PurchaseReturnItem",
        back_populates="purchase_return",
        cascade="all, delete-orphan"
    )