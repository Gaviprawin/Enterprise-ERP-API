from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.schemas.search_schema import GlobalSearchResponse

from app.database.database import get_db
from app.services.search_service import SearchService

router = APIRouter(
    prefix="/search",
    tags=["Global Search"]
)

service = SearchService()



@router.get(
    "/",
    response_model=GlobalSearchResponse
)
def global_search(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):
    return service.global_search(
        db=db,
        query=q
    )