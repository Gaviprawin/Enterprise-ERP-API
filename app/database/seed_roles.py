from app.database.database import SessionLocal
from app.models.role_model import Role

db = SessionLocal()

roles = [
    "SUPER_ADMIN",
    "ADMIN",
    "HR",
    "FINANCE",
    "SALES",
    "EMPLOYEE"
]

for role_name in roles:
    existing = db.query(Role).filter(Role.name == role_name).first()

    if not existing:
        role = Role(
            name=role_name,
            description=f"{role_name} Role"
        )
        db.add(role)

db.commit()
db.close()

print("✅ Roles Seeded Successfully")