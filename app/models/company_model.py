from sqlalchemy import Column, Integer, String, Boolean
from app.database.base import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(150), nullable=False, unique=True)

    email = Column(String(150), unique=True)

    phone = Column(String(20))

    address = Column(String(255))

    is_active = Column(Boolean, default=True)