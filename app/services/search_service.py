from sqlalchemy.orm import Session

from app.repositories.search_repository import SearchRepository


class SearchService:

    def __init__(self):
        self.repository = SearchRepository()

    def global_search(
        self,
        db: Session,
        query: str
    ):
        return self.repository.global_search(
            db=db,
            query=query
        )