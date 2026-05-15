from datetime import datetime
from pydantic import EmailStr
from sqlmodel import Field, SQLModel, String, Relationship

class User(SQLModel, table=True):
    __tablename__ = "users"
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True)
    # email: str = Field(index=True, unique=True)
    email: EmailStr = Field(index=True, unique=True)
    password_hash: str
    created_at: datetime = Field(default=datetime.utcnow(), nullable=False)
    updated_at: datetime = Field(default=datetime.utcnow(), nullable=False)
    # heroes: list["Hero"] = Relationship(back_populates="user", cascade_delete=True)
    heroes: list["Hero"] = Relationship(back_populates="owner")

class Hero(SQLModel, table=True):
    __tablename__ = "heroes"
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    age: int | None = Field(default=None, index=True)
    secret_name: str
    created_at: datetime = Field(default=datetime.utcnow(), nullable=False)
    updated_at: datetime = Field(default=datetime.utcnow(), nullable=False)
    # owner_id: int | None = Field(default=None, foreign_key="users.id")
    user_id: int | None = Field(default=None, foreign_key="users.id", ondelete="CASCADE")
    # owner: User | None = Relationship(back_populates="user")

    # Using slqalchemy relationship instead of sqlmodel's Relationship to handle cascade delete properly
    # user = relationship("User", backref="heroes", cascade="all, delete")
    owner: User | None = Relationship(back_populates="heroes")

class Vote(SQLModel, table=True):
    __tablename__ = "votes"
    user_id: int | None = Field(default=None, foreign_key="users.id", primary_key=True, ondelete="CASCADE")
    hero_id: int | None = Field(default=None, foreign_key="heroes.id", primary_key=True, ondelete="CASCADE")
    # created_at: datetime = Field(default=datetime.utcnow(), nullable=False)