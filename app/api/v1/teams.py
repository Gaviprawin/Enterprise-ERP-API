from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.team_schema import (
    TeamCreate,
    TeamUpdate,
    TeamResponse
)

from app.services.team_service import service

from app.dependencies.permission_dependency import (
    require_permission
)

router = APIRouter(
    prefix="/teams",
    tags=["Teams"]
)


@router.post(
    "/",
    response_model=TeamResponse
)
def create_team(
    request: TeamCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("team:create")
    )
):
    return service.create_team(db, request)


@router.get(
    "/",
    response_model=List[TeamResponse]
)
def get_all_teams(
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("team:view")
    )
):
    return service.get_all_teams(db)


@router.get(
    "/{team_id}",
    response_model=TeamResponse
)
def get_team(
    team_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("team:view")
    )
):
    return service.get_team_by_id(db, team_id)


@router.put(
    "/{team_id}",
    response_model=TeamResponse
)
def update_team(
    team_id: int,
    request: TeamUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("team:update")
    )
):
    return service.update_team(
        db,
        team_id,
        request
    )


@router.delete("/{team_id}")
def delete_team(
    team_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_permission("team:delete")
    )
):
    return service.delete_team(db, team_id)