from sqlalchemy import (
    Column,
    Integer,
    String
)

from app.database.base import Base


class Warehouse(Base):

    __tablename__ = "warehouses"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        unique=True,
        nullable=False
    )

    code = Column(
        String(30),
        unique=True,
        nullable=False
    )

    location = Column(
        String(255),
        nullable=False
    )

    manager = Column(
        String(100),
        nullable=True
    )

    contact_number = Column(
        String(20),
        nullable=True
    )

    status = Column(
        String(20),
        default="ACTIVE"
    )