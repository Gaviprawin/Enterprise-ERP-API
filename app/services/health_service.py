from sqlalchemy import text
from sqlalchemy.orm import Session


class HealthService:

    def check_health(
        self,
        db: Session
    ):

        try:

            db.execute(text("SELECT 1"))

            database = "UP"

        except Exception:

            database = "DOWN"

        return {

            "application": "UP",

            "database": database

        }


service = HealthService()