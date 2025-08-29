
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.core.config import settings
from app.db.database import Base, engine, SessionLocal
from app.db.models import User, Subject
from app.core.security import get_password_hash

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION, swagger_ui_parameters={"persistAuthorization": True})

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
from app.routers import auth as r_auth
from app.routers import parents as r_parents
from app.routers import classes as r_classes
from app.routers import students as r_students
from app.routers import subjects as r_subjects
from app.routers import grades as r_grades
from app.routers import attendance as r_attendance
from app.routers import health as r_health

app.include_router(r_health.router)
app.include_router(r_auth.router)
app.include_router(r_parents.router)
app.include_router(r_classes.router)
app.include_router(r_students.router)
app.include_router(r_subjects.router)
app.include_router(r_grades.router)
app.include_router(r_attendance.router)

# Seed initial data
@app.on_event("startup")
def seed():
    db: Session = SessionLocal()
    try:
        if db.query(User).count() == 0:
            admin = User(username="admin", full_name="Administrator", hashed_password=get_password_hash("admin123"), role="admin")
            db.add(admin)
        if db.query(Subject).count() == 0:
            for s in ["Toán","Văn","Anh","Lý","Hóa","Sinh","Sử","Địa","Tin"]:
                db.add(Subject(name=s))
        db.commit()
    finally:
        db.close()
