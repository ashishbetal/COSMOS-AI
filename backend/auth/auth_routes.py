from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from repositories.audit_repository import create_log
from auth.hashing import verify_password, hash_password
from auth.jwt_handler import create_access_token
from auth.rbac import require_role
from core.roles import Role
from database import get_db
from repositories.audit_repository import create_log
from repositories.user_repository import (
    get_user_by_email,
    get_user_by_username,
    create_user,
)
from schemas.user import UserCreate

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.get("/admin-test")
def admin_test(
    current_user=Depends(require_role(Role.ADMIN))
):
    return {
        "message": "Welcome Admin!",
        "user": current_user
    }


@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):

    if get_user_by_username(db, user.username):
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    if get_user_by_email(db, user.email):
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    hashed_password = hash_password(user.password)

    new_user = create_user(
        db=db,
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )

    return {
        "message": "User created successfully",
        "username": new_user.username,
        "email": new_user.email
    }

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = get_user_by_username(db, form_data.username)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    if not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        {
            "sub": user.username,
            "role": user.role
        }
    )

    # Log successful login
    create_log(
        db=db,
        username=user.username,
        action="User Login",
        status="Success"
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }