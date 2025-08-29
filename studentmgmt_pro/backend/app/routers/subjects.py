
from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from ._common import router, get_current_user, get_db, User
from ..db.models import Subject
from ..schemas import SubjectCreate, SubjectOut

@router.post("/subjects", response_model=SubjectOut, tags=["Subjects"])
def create_subject(item: SubjectCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    sub = Subject(**item.dict())
    db.add(sub); db.commit(); db.refresh(sub); return sub

@router.get("/subjects", response_model=List[SubjectOut], tags=["Subjects"])
def list_subjects(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Subject).all()
