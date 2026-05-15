from fastapi import FastAPI, Response, status, HTTPException, Query, Depends, APIRouter
from typing import Annotated
from sqlmodel import select

from sqlalchemy import func

from ..database import SessionDep
from ..schemas import Hero as HeroResponse
from ..schemas import HeroOut
from ..models import Hero, User, Vote
from ..utils import get_current_user

# Simple router
# router = APIRouter()
# Prefixed by a more complex router with prefix and tags
router = APIRouter(prefix="/heroes", tags=["Heroes"])
# router = APIRouter(prefix="/heroes")

# Read heroes
# @router.get("/", response_model=list[HeroResponse])
@router.get("/", response_model=list[HeroOut])
def read_heroes(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
    search: str | None = Query(default=None, min_length=3, max_length=50)
) -> list[Hero]:
    # Shows all heroes to any user, logged or not
    # heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()

    # Shows search results to any user, logged or not
    # query = select(Hero)
    # if search:
    #     query = query.where(Hero.name.contains(search))
    # heroes = session.exec(query.offset(offset).limit(limit)).all()

    query = select(Hero, func.count(Vote.hero_id).label("vote_count")).join(Vote, Vote.hero_id == Hero.id, isouter=True).group_by(Hero.id)
    if search:
        query = query.where(Hero.name.contains(search))
    heroes = session.exec(query.offset(offset).limit(limit)).all()

    ## testing raw sql query
    # results = session.query(Hero, func.count(Vote.hero_id).label("vote_count")).join(Vote, Vote.hero_id == Hero.id, isouter=True).group_by(Hero.id).filter(Hero.name.contains(search)).limit(limit).offset(offset).all()
    # print(f"Results ====>: {results}")

    # Only shows heroes created by the logged-in user. must implement authentication and authorization
    # get_current_user = Depends(get_current_user)
    # heroes = [hero for hero in heroes if hero.user_id == get_current_user.id]
    
    # print(heroes)

    return heroes
    # return results

# Create hero
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=HeroResponse)
def create_hero(hero: Hero, session: SessionDep, get_current_user: Annotated[User, Depends(get_current_user)]) -> Hero:
    hero.user_id = get_current_user.id
    session.add(hero)
    session.commit()
    session.refresh(hero)
    print(f"Current user: {get_current_user.username}")
    return hero

# Read one hero
@router.get("/{hero_id}", response_model=HeroOut)
def read_hero(hero_id: int, session: SessionDep) -> Hero:
    # hero = session.get(Hero, hero_id)

    # Select hero with vote count
    query = select(Hero, func.count(Vote.hero_id).label("vote_count")).join(Vote, Vote.hero_id == Hero.id, isouter=True).where(Hero.id == hero_id).group_by(Hero.id)
    hero = session.exec(query).first()

    if not hero:
        raise HTTPException(status_code=404, detail=f"Hero with ID {hero_id} not found")
    return hero

# Delete a hero
@router.delete("/{hero_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hero(hero_id: int, session: SessionDep, get_current_user: Annotated[User, Depends(get_current_user)]):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail=f"Hero with ID {hero_id} not found")
    
    # Check if the current user is the owner of the hero
    if hero.user_id != get_current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this hero")
    
    session.delete(hero)
    session.commit()
    # return {"ok": True}
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# Update a hero
@router.put("/{hero_id}", response_model=HeroResponse)
def update_hero(hero_id: int, hero: Hero, session: SessionDep, get_current_user: Annotated[User, Depends(get_current_user)]) -> Hero:
    existing_hero = session.get(Hero, hero_id)
    if not existing_hero:
        raise HTTPException(status_code=404, detail=f"Hero with ID {hero_id} not found")

    # Check if the current user is the owner of the hero
    print(f"Current user ID: {get_current_user.id}, Hero's user ID: {existing_hero.user_id}")
    if existing_hero.user_id != get_current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this hero")
    
    existing_hero.name = hero.name
    existing_hero.age = hero.age
    existing_hero.secret_name = hero.secret_name
    session.add(existing_hero)
    session.commit()
    session.refresh(existing_hero)
    return existing_hero