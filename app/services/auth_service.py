from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_reset_token,
    verify_reset_token
)
from app.models.user_model import User
from app.repositories.auth_repository import AuthRepository
from app.schemas.auth_schema import (
    UserRegister,
    UserLogin,
    ForgotPasswordRequest,
    ResetPasswordRequest,
    ChangePasswordRequest
)
from app.schemas.auth_schema import ChangePassword

repository = AuthRepository()


class AuthService:

    def register(self, db: Session, request: UserRegister):

        existing = repository.get_user_by_email(db, request.email)

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

        user = User(
            full_name=request.full_name,
            email=request.email,
            password=hash_password(request.password),
        )

        return repository.create_user(db, user)

    def login(self,db: Session,email: str,password: str):

        user = repository.get_user_by_email(
            db,
            email
            )

        if not user:

            raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
            )

        if not verify_password(
        password,
        user.password
        ):

            raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
            )

        token = create_access_token(
        {
            "sub": user.email
        }
    )

        return {
        "access_token": token,
        "token_type": "bearer"
    }

    def change_password(
        self,
        db: Session,
        current_user: User,
        current_password: str,
        new_password: str
        ):

        if not verify_password(
        current_password,
        current_user.password
        ):
            raise HTTPException(
                status_code=400,
                detail="Current password is incorrect"
            )

        current_user.password = hash_password(new_password)

        db.commit()
        db.refresh(current_user)

        return {
            "message": "Password changed successfully"
        }


    def forgot_password(
        self,
        db: Session,
        email: str
        ):

        user = repository.get_user_by_email(
        db,
        email
        )

        if not user:
            raise HTTPException(
            status_code=404,
            detail="User not found"
            )

        token = create_reset_token(user.email)

        return {
            "message": "Password reset token generated",
            "reset_token": token
        }
    
    def reset_password(
        self,
        db: Session,
        token: str,
        new_password: str
    ):

        email = verify_reset_token(token)

        if not email:
            raise HTTPException(
                status_code=400,
                detail="Invalid or expired token"
            )

        user = repository.get_user_by_email(
            db,
            email
        )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        user.password = hash_password(new_password)

        repository.update_password(
            db,
            user
        )

        return {
            "message": "Password reset successful"
            }   
    
        


service = AuthService()

