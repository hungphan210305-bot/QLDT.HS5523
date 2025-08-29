
from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from ._common import router, get_current_user, get_db, User
from ..db.models import Student
from ..schemas import StudentCreate, StudentOut

@router.post("/students", response_model=StudentOut, tags=["Students"])
def create_student(item: StudentCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    s = Student(**item.dict())
    db.add(s); db.commit(); db.refresh(s); return s

@router.get("/students", response_model=List[StudentOut], tags=["Students"])
def list_students(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Student).all()
