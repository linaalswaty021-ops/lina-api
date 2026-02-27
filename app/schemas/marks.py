from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class MarkCreate(BaseModel):
    subject_id: int
    score: float = Field(ge=0, le=100)

class MarkUpdate(BaseModel):
    score: float = Field(ge=0, le=100)

class MarkRead(BaseModel):
    id: int
    subject_id: int
    student_id: int
    score: float
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)