
from typing import List
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from ._common import router, get_current_user, get_db, User
from ..db.models import Attendance
from ..schemas import AttendanceCreate, AttendanceOut

@router.post("/attendance", response_model=AttendanceOut, tags=["Attendance"])
def create_attendance(item: AttendanceCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    a = Attendance(**item.dict())
    db.add(a)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(status_code=400, detail="Attendance for this student/date already exists")
    db.refresh(a)
    return a

@router.get("/attendance", response_model=List[AttendanceOut], tags=["Attendance"])
def list_attendance(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Attendance).all()
