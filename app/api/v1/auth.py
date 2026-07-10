from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.auth_schema import UserRegister, UserLogin, Token, UserResponse
from app.services.auth_service import service
from app.dependencies.auth_dependency import get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from app.models.user_model import User
from app.schemas.auth_schema import ChangePassword,ForgotPasswordRequest,ForgotPasswordResponse,ResetPasswordRequest
# from app.dependencies.permission_dependency import require_permission

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse)
def register(
    request: UserRegister,
    db: Session = Depends(get_db)
):
    return service.register(db, request)


@router.post("/login", response_model=Token)
def login(
    request: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    return service.login(
        db,
        request.username,
        request.password
    )

@router.get(
    "/me",
    response_model=UserResponse
)
def me(
    current_user: User = Depends(get_current_user)
):
    return current_user

# @router.get("/secure")
# def secure_api(
#     current_user=Depends(require_permission("employee:view"))
# ):
#     return {
#         "message": "You have permission to access this API.",
#         "user": current_user.email
#     }

@router.post("/change-password")
def change_password(
    request: ChangePassword,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.change_password(
        db,
        current_user,
        request.current_password,
        request.new_password
    )

@router.post("/forgot-password")
def forgot_password(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    return service.forgot_password(
        db,
        request.email
    )

@router.post("/reset-password")
def reset_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):

    return service.reset_password(
        db,
        request.token,
        request.new_password
    )

@router.post("/logout")
def logout(
    current_user: User = Depends(get_current_user)
):
    return {
        "message": f"{current_user.email} logged out successfully."
    }