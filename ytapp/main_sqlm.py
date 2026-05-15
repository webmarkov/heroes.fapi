from fastapi import FastAPI

# for CORS
from fastapi.middleware.cors import CORSMiddleware

from .config import settings

# from .models import Hero, User
from .database import create_db_and_tables

from .routers import hero, user, auth, vote

app = FastAPI()

origins = [
    # "https://www.google.com",
    # "http://localhost.google.com",
    # "http://localhost:8000",
    # "https://www.youtube.com/",
    # "https://localhost.youtube.com/",
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hero.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

print(f"Database hostname: {settings.database_hostname}")
print(f"Database port: {settings.database_port}")
print(f"Database name: {settings.database_name}")
print(f"Database username: {settings.database_username}")

# Not needed anymore since we are using Alembic for migrations
# @app.on_event("startup")
# def on_startup():
#     create_db_and_tables()

@app.get("/")
def root():
    return {"message": "Hello World"}
