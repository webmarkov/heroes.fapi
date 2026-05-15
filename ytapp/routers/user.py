# import jwt
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# from jwt.exceptions import InvalidTokenError
# from pwdlib import PasswordHash

from typing import Annotated
# from datetime import datetime, timedelta, timezone

# from pydantic import BaseModel

from fastapi import FastAPI, Response, status, HTTPException, Query, Depends, APIRouter

from ..database import SessionDep

# custom response return
from ..schemas import UserCreate, UserOutput
from ..models import User

from ..utils import hash_the_password, Token

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/token")
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> Token:
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")

# Users operations
# Create user
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserOutput)
def create_user(user: UserCreate, session: SessionDep) -> User:
    # DUMMY_HASH = password_hash.hash(user.password_hash)
    # user.password_hash = DUMMY_HASH

    hashed_pwd = hash_the_password(user.password_hash)
    user.password_hash = hashed_pwd

    print(user.password_hash)

    new_user = User(**user.dict())
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user
    # Email validation does not work from model, but it works from schema. So we need to use schema for request body and model for database operations.
    # session.add(user)
    # session.commit()
    # session.refresh(user)
    # return user

# Get user by ID
@router.get("/{user_id}", response_model=UserOutput)
def read_user(user_id: int, session: SessionDep) -> User:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")
    return user