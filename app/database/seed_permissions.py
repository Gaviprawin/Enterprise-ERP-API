from app.database.database import SessionLocal
from app.models.permission_model import Permission


permissions = [

    # ---------------- EMPLOYEE ----------------
    "employee:create",
    "employee:view",
    "employee:update",
    "employee:delete",

    # ---------------- COMPANY ----------------
    "company:create",
    "company:view",
    "company:update",
    "company:delete",

    # ---------------- BRANCH ----------------
    "branch:create",
    "branch:view",
    "branch:update",
    "branch:delete",

    # ---------------- DEPARTMENT ----------------
    "department:create",
    "department:view",
    "department:update",
    "department:delete",

    # ---------------- USER ----------------
    "user:create",
    "user:view",
    "user:update",
    "user:delete",

    # ---------------- PRODUCT ----------------
    "product:create",
    "product:view",
    "product:update",
    "product:delete",

    # ---------------- SALES ----------------
    "sales:create",
    "sales:view",

    # ---------------- INVENTORY ----------------
    "inventory:view",
    "inventory:update",

    # ---------------- FINANCE ----------------
    "finance:view",

    # ---------------- TEAM ----------------

    "team:create",
    "team:view",
    "team:update",
    "team:delete",

    # ---------------- EMPLOYEE ----------------

    "employee:create",
    "employee:view",
    "employee:update",
    "employee:delete",

    "customer:create",
    "customer:view",
    "customer:update",
    "customer:delete",

    "vendor:create",
    "vendor:view",
    "vendor:update",
    "vendor:delete",

    "category:create",
    "category:view",
    "category:update",
    "category:delete",

    "product:create",
    "product:view",
    "product:update",
    "product:delete",

    "purchase:create",
    "purchase:view",
    "purchase:update",
    "purchase:delete"

    "sales:create",
    "sales:view",
    "sales:update",
    "sales:delete"

]


def seed_permissions():
    db = SessionLocal()

    try:
        for permission in permissions:

            exists = (
                db.query(Permission)
                .filter(Permission.name == permission)
                .first()
            )

            if not exists:

                db.add(
                    Permission(
                        name=permission,
                        description=permission
                    )
                )

        db.commit()

        print("✅ Permissions Seeded Successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_permissions()