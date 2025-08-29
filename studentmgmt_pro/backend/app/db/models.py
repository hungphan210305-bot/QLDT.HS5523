
from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float, UniqueConstraint
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=True)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="admin")

class Parent(Base):
    __tablename__ = "parents"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone = Column(String, nullable=True)
    email = Column(String, nullable=True)
    students = relationship("Student", back_populates="parent")

class ClassRoom(Base):
    __tablename__ = "classes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    homeroom_teacher = Column(String, nullable=True)
    students = relationship("Student", back_populates="classroom")

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    dob = Column(Date, nullable=True)
    classroom_id = Column(Integer, ForeignKey("classes.id"), nullable=True)
    parent_id = Column(Integer, ForeignKey("parents.id"), nullable=True)
    parent = relationship("Parent", back_populates="students")
    classroom = relationship("ClassRoom", back_populates="students")
    grades = relationship("Grade", back_populates="student", cascade="all, delete")
    attendances = relationship("Attendance", back_populates="student", cascade="all, delete")

class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    grades = relationship("Grade", back_populates="subject")

class Grade(Base):
    __tablename__ = "grades"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    score = Column(Float, nullable=False)
    term = Column(String, nullable=False)  # HK1, HK2
    student = relationship("Student", back_populates="grades")
    subject = relationship("Subject", back_populates="grades")
    __table_args__ = (UniqueConstraint('student_id', 'subject_id', 'term', name='_student_subject_term_uc'),)

class Attendance(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    date = Column(String, nullable=False)  # 'YYYY-MM-DD'
    status = Column(String, nullable=False)  # present/absent/late
    note = Column(String, nullable=True)
    student = relationship("Student", back_populates="attendances")
    __table_args__ = (UniqueConstraint('student_id', 'date', name='_student_date_uc'),)
