from fastapi import FastAPI, Response, status, HTTPException, Query, Depends, APIRouter
from typing import Annotated
from sqlmodel import select
from fastapi.security import OAuth2PasswordRequestForm

from ..database import SessionDep
from ..schemas import UserLogin
from ..models import User
from ..utils import verify_password, my_create_access_token, Token

router = APIRouter(tags=["Authentication"])

@router.post("/login", response_model=Token)
# def login(user_login: UserLogin, session: SessionDep):
# def login(user_login: OAuth2PasswordRequestForm = Depends(), session: SessionDep):
def login(
    session: SessionDep, # Moved to the front
    user_login: OAuth2PasswordRequestForm = Depends() # Default argument last
):
    user = session.exec(select(User).where(User.username == user_login.username)).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incorrect username or password")

    if not verify_password(user_login.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incorrect username or password")

    access_token = my_create_access_token(data={"sub": user.username, "id": user.id})
    # return {"message": "Login successful"}
    return {"access_token": access_token, "token_type": "bearer"}

