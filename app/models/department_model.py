from sqlalchemy import Column, Integer, String, ForeignKey

from app.database.base import Base


class Department(Base):

    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)

    branch_id = Column(
        Integer,
        ForeignKey("branches.id"),
        nullable=False
    )

    name = Column(String(100), nullable=False)