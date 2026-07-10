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


class Sale(Base):

    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    invoice_no = Column(
        String(100),
        unique=True,
        nullable=False
    )

    sale_date = Column(
        Date,
        default=date.today
    )

    total_amount = Column(
        Float,
        default=0
    )

    status = Column(
        String(30),
        default="PENDING"
    )

    customer = relationship(
        "Customer",
        backref="sales"
    )

    items = relationship(
        "SaleItem",
        back_populates="sale",
        cascade="all, delete-orphan"
    )