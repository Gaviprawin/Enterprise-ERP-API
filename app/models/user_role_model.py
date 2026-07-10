from sqlalchemy import Column, ForeignKey, Integer

from app.database.base import Base


class UserRole(Base):
    __tablename__ = "user_roles"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    role_id = Column(Integer, ForeignKey("roles.id"))