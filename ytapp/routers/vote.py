from fastapi import FastAPI, Response, status, HTTPException, Query, Depends, APIRouter

from typing import Annotated

from ..database import SessionDep
from ..schemas import Vote as VoteSchema
from ..models import Hero, Vote

from ..utils import get_current_user

router = APIRouter(prefix="/vote", tags=["Votes"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(vote: VoteSchema, session: SessionDep, get_current_user: Annotated[int, Depends(get_current_user)]):
    # Check if the hero exists
    hero = session.get(Hero, vote.hero_id)
    if not hero:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Hero with ID {vote.hero_id} not found")

    # Check if the user has already voted for this hero
    existing_vote = session.get(Vote, (get_current_user.id, vote.hero_id))
    if existing_vote:
        if vote.dir == 1:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User has already liked this hero")
        else:
            session.delete(existing_vote)
            session.commit()
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    else:
        if vote.dir == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vote does not exist")
        new_vote = Vote(user_id=get_current_user.id, hero_id=vote.hero_id)
        session.add(new_vote)
        session.commit()
        return Response(status_code=status.HTTP_201_CREATED)