from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.base import Base


class SearchAnalytics(Base):

    __tablename__ = "search_analytics"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    keyword = Column(
        String(255),
        nullable=False
    )

    total_results = Column(
        Integer,
        default=0
    )

    searched_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )