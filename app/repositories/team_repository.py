from sqlalchemy.orm import Session

from app.models.team_model import Team


class TeamRepository:

    def create(self, db: Session, team: Team):
        db.add(team)
        db.commit()
        db.refresh(team)
        return team

    def get_all(self, db: Session):
        return db.query(Team).all()

    def get_by_id(self, db: Session, team_id: int):
        return (
            db.query(Team)
            .filter(Team.id == team_id)
            .first()
        )

    def get_by_name(
        self,
        db: Session,
        department_id: int,
        name: str
    ):
        return (
            db.query(Team)
            .filter(
                Team.department_id == department_id,
                Team.name == name
            )
            .first()
        )

    def update(self, db: Session, team: Team):
        db.commit()
        db.refresh(team)
        return team

    def delete(self, db: Session, team: Team):
        db.delete(team)
        db.commit()


repository = TeamRepository()