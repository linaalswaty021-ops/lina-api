from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.dbs.deps import get_db
from app.models import Subject
from pydantic import BaseModel

router = APIRouter(prefix="/subjects", tags=["subjects"])

# Schema لبيانات المادة
class SubjectCreate(BaseModel):
    name: str
    major_id: int

@router.post("", status_code=status.HTTP_201_CREATED)
def create_subject(payload: SubjectCreate, db: Session = Depends(get_db)):
    new_subject = Subject(name=payload.name, major_id=payload.major_id)
    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)
    return new_subject

@router.get("")
def get_all_subjects(db: Session = Depends(get_db)):
    return db.query(Subject).all()