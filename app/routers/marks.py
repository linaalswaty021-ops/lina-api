from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dbs.deps import get_db
from app.models import Mark, Student, Subject
from app.schemas.marks import MarkCreate, MarkRead

router = APIRouter(prefix="/marks", tags=["marks"])

@router.post("/{student_id}", response_model=MarkRead, status_code=status.HTTP_201_CREATED)
def create_mark(student_id: int, payload: MarkCreate, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    subject = db.get(Subject, payload.subject_id)

    if not subject:
        subjects_to_add = [
            Subject(id=1, name="Math", major_id=student.major_id),
            Subject(id=2, name="Programming", major_id=student.major_id),
            Subject(id=3, name="Database", major_id=student.major_id)
        ]
        for sub in subjects_to_add:
            if not db.get(Subject, sub.id):
                db.add(sub)
        db.commit()
        subject = db.get(Subject, payload.subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject ID not found")

    new_mark = Mark(
        score=payload.score,
        subject_id=payload.subject_id,
        student_id=student_id,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )

    db.add(new_mark)
    try:
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

    db.refresh(new_mark)
    return new_mark

@router.get("", response_model=list[MarkRead])
def get_marks(db: Session = Depends(get_db)):
    return db.query(Mark).all()