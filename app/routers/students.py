from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from starlette import status
from app.dbs.deps import get_db
from app.models import Student, Major
from app.schemas.student import StudentRead, StudentCreate

router = APIRouter(prefix="/students", tags=["students"])

@router.post("", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    if not db.get(Major, payload.major_id):
        raise HTTPException(status_code=404, detail="Major not found")

    student_data = payload.model_dump()
    student = Student(
        **student_data,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )

    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@router.get("", response_model=list[StudentRead])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()

@router.get("/{student_id}", response_model=StudentRead)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student