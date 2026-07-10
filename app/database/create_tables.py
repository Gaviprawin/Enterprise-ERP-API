from app.database.database import engine
from app.database.base import Base

from app.models import (
    company_model,
    branch_model,
    department_model,
    user_model,
    role_model,
    permission_model,
    user_role_model,
    role_permission_model
)
Base.metadata.create_all(bind=engine)

print("Tables Created Successfully")