from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from auth.jwt_handler import verify_access_token

# Tells FastAPI where users obtain their token
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme)
):
    return verify_access_token(token)