from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class Vendor(Base):

    __tablename__ = "vendors"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    company_id = Column(
        Integer,
        ForeignKey("companies.id"),
        nullable=False
    )

    name = Column(
        String(150),
        nullable=False
    )

    contact_person = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=False
    )

    phone = Column(
        String(20),
        nullable=False
    )

    address = Column(
        String(255),
        nullable=True
    )

    gst_number = Column(
        String(50),
        nullable=True
    )

    is_active = Column(
        Boolean,
        default=True
    )

    company = relationship(
        "Company",
        backref="vendors"
    )

    vendor_payments = relationship(
        "VendorPayment",
        back_populates="vendor"
    )