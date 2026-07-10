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


class PurchaseQuotation(Base):

    __tablename__ = "purchase_quotations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    quotation_no = Column(
        String(100),
        unique=True,
        nullable=False
    )

    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id"),
        nullable=False
    )

    request_id = Column(
        Integer,
        ForeignKey("purchase_requests.id"),
        nullable=False
    )

    quotation_date = Column(
        Date,
        default=date.today,
        nullable=False
    )

    validity_date = Column(
        Date,
        nullable=False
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
        String(500)
    )

    # Relationships
    vendor = relationship(
        "Vendor",
        backref="purchase_quotations"
    )

    purchase_request = relationship(
        "PurchaseRequest",
        backref="purchase_quotations"
    )

    items = relationship(
        "PurchaseQuotationItem",
        back_populates="quotation",
        cascade="all, delete-orphan"
    )