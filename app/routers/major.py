from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dbs.deps import get_db
from app.models import Major
from pydantic import BaseModel

router = APIRouter(prefix="/majors", tags=["majors"])

# Schema لبيانات التخصص
class MajorCreate(BaseModel):
    name: str

@router.post("", status_code=status.HTTP_201_CREATED)
def create_major(payload: MajorCreate, db: Session = Depends(get_db)):
    new_major = Major(name=payload.name)
    db.add(new_major)
    db.commit()
    db.refresh(new_major)
    return new_major

@router.get("")
def get_all_majors(db: Session = Depends(get_db)):
    return db.query(Major).all()