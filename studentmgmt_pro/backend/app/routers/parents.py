
from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from ._common import router, get_current_user, get_db, User
from ..db.models import Parent
from ..schemas import ParentCreate, ParentOut

@router.post("/parents", response_model=ParentOut, tags=["Parents"])
def create_parent(item: ParentCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    p = Parent(**item.dict())
    db.add(p); db.commit(); db.refresh(p); return p

@router.get("/parents", response_model=List[ParentOut], tags=["Parents"])
def list_parents(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Parent).all()
