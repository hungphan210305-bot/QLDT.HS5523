
from typing import List
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from ._common import router, get_current_user, get_db, User
from ..db.models import Grade
from ..schemas import GradeCreate, GradeOut

@router.post("/grades", response_model=GradeOut, tags=["Grades"])
def create_grade(item: GradeCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    g = Grade(**item.dict())
    db.add(g)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(status_code=400, detail="Duplicate grade for student/subject/term")
    db.refresh(g)
    return g

@router.get("/grades", response_model=List[GradeOut], tags=["Grades"])
def list_grades(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Grade).all()
