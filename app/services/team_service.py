from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.team_model import Team

from app.repositories.team_repository import repository
from app.repositories.department_repository import DepartmentRepository

from app.schemas.team_schema import (
    TeamCreate,
    TeamUpdate
)

department_repository = DepartmentRepository()


class TeamService:

    def create_team(
        self,
        db: Session,
        request: TeamCreate
    ):

        department = department_repository.get_by_id(
            db,
            request.department_id
        )

        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found."
            )

        existing = repository.get_by_name(
            db,
            request.department_id,
            request.name
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Team already exists in this department."
            )

        team = Team(
            department_id=request.department_id,
            name=request.name,
            description=request.description
        )

        return repository.create(db, team)

    def get_all_teams(self, db: Session):
        return repository.get_all(db)

    def get_team_by_id(
        self,
        db: Session,
        team_id: int
    ):

        team = repository.get_by_id(
            db,
            team_id
        )

        if not team:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Team not found."
            )

        return team

    def update_team(
        self,
        db: Session,
        team_id: int,
        request: TeamUpdate
    ):

        team = repository.get_by_id(
            db,
            team_id
        )

        if not team:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Team not found."
            )

        update_data = request.model_dump(
            exclude_unset=True
        )

        if "department_id" in update_data:
            department = department_repository.get_by_id(
                db,
                update_data["department_id"]
            )

            if not department:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Department not found."
                )

        department_id = update_data.get(
            "department_id",
            team.department_id
        )

        name = update_data.get(
            "name",
            team.name
        )

        existing = repository.get_by_name(
            db,
            department_id,
            name
        )

        if existing and existing.id != team.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Team already exists."
            )

        for key, value in update_data.items():
            setattr(team, key, value)

        return repository.update(db, team)

    def delete_team(
        self,
        db: Session,
        team_id: int
    ):

        team = repository.get_by_id(
            db,
            team_id
        )

        if not team:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Team not found."
            )

        repository.delete(db, team)

        return {
            "message": "Team deleted successfully."
        }


service = TeamService()