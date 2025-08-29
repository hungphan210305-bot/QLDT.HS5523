
from typing import List
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from ._common import router, get_current_user, get_db, User
from ..db.models import ClassRoom
from ..schemas import ClassCreate, ClassOut

@router.post("/classes", response_model=ClassOut, tags=["Classes"])
def create_class(item: ClassCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if db.query(ClassRoom).filter(ClassRoom.name == item.name).first():
        raise HTTPException(status_code=400, detail="Class name already exists")
    c = ClassRoom(**item.dict())
    db.add(c); db.commit(); db.refresh(c); return c

@router.get("/classes", response_model=List[ClassOut], tags=["Classes"])
def list_classes(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(ClassRoom).all()
