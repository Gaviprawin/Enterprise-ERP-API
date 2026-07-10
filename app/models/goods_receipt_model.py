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


class GoodsReceipt(Base):

    __tablename__ = "goods_receipts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    grn_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    purchase_order_id = Column(
        Integer,
        ForeignKey("purchase_orders.id"),
        nullable=False
    )

    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id"),
        nullable=False
    )

    received_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    received_by = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    status = Column(
        String(30),
        default="RECEIVED"
    )

    total_amount = Column(
        Float,
        default=0
    )

    remarks = Column(
        String(500),
        nullable=True
    )

    purchase_order = relationship(
        "PurchaseOrder",
        backref="goods_receipts"
    )

    vendor = relationship(
        "Vendor",
        backref="goods_receipts"
    )

    employee = relationship(
        "Employee",
        backref="goods_receipts"
    )

    items = relationship(
        "GoodsReceiptItem",
        back_populates="goods_receipt",
        cascade="all, delete-orphan"
    )