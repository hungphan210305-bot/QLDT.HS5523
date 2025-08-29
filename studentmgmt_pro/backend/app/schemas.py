
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date

# Auth
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(BaseModel):
    username: str
    password: str
    full_name: Optional[str] = None

class UserOut(BaseModel):
    id: int
    username: str
    full_name: Optional[str] = None
    role: str
    class Config: from_attributes = True

# Core entities
class ParentBase(BaseModel):
    name: str
    phone: Optional[str] = None
    email: Optional[str] = None

class ParentCreate(ParentBase): pass
class ParentOut(ParentBase):
    id: int
    class Config: from_attributes = True

class ClassBase(BaseModel):
    name: str
    homeroom_teacher: Optional[str] = None

class ClassCreate(ClassBase): pass
class ClassOut(ClassBase):
    id: int
    class Config: from_attributes = True

class StudentBase(BaseModel):
    full_name: str
    dob: Optional[date] = None
    classroom_id: Optional[int] = None
    parent_id: Optional[int] = None

class StudentCreate(StudentBase): pass
class StudentOut(StudentBase):
    id: int
    class Config: from_attributes = True

class SubjectBase(BaseModel):
    name: str

class SubjectCreate(SubjectBase): pass
class SubjectOut(SubjectBase):
    id: int
    class Config: from_attributes = True

class GradeBase(BaseModel):
    student_id: int
    subject_id: int
    score: float = Field(ge=0, le=10)
    term: str

class GradeCreate(GradeBase): pass
class GradeOut(GradeBase):
    id: int
    class Config: from_attributes = True

class AttendanceBase(BaseModel):
    student_id: int
    date: str  # YYYY-MM-DD
    status: str
    note: Optional[str] = None

class AttendanceCreate(AttendanceBase): pass
class AttendanceOut(AttendanceBase):
    id: int
    class Config: from_attributes = True
