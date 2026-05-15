# Here's an example of how to define a User model
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)

