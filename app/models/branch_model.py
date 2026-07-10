from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.base import Base


class Branch(Base):
    __tablename__ = "branches"

    id = Column(Integer, primary_key=True)

    company_id = Column(Integer, ForeignKey("companies.id"))

    name = Column(String(150))

    city = Column(String(100))

    state = Column(String(100))