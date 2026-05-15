from pydantic import BaseModel, EmailStr
from datetime import datetime

from pydantic.types import conint

# User's schemas
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password_hash: str
    # created_at: datetime

class UserOutput(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime

# Login schema
class UserLogin(BaseModel):
    username: str
    password_hash: str

class Hero(BaseModel):
    name: str
    age: int
    secret_name: str
    created_at: datetime
    user_id: int | None = None
    owner: UserOutput | None = None

class HeroOut(BaseModel):
    Hero: Hero
    vote_count: int
    
# Schema for votes
class Vote(BaseModel):
    # user_id: int
    hero_id: int
    dir: conint(ge=0, le=1)  # 0 for unlike, 1 for like