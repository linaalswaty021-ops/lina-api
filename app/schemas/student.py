from pydantic import BaseModel, Field, field_validator, ConfigDict, EmailStr
from datetime import datetime

class StudentCreate(BaseModel):
    name: str
    email: EmailStr | None = None
    age: int = Field(ge=18, le=60)
    phone: str | None = None
    major_id: int

    @field_validator('phone', mode='before')
    @classmethod
    def format_phone(cls, value: str) -> str:
        if isinstance(value, str) and value.startswith('00'):
            return '+' + value[2:]
        return value

class StudentRead(BaseModel):
    id: int
    name: str
    age: int
    major_id: int
    email: EmailStr | None
    phone: str | None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)

class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3)
    age: int | None = Field(default=None, ge=18, le=60)
    phone: str | None = None
    major_id: int | None = None
    email: EmailStr | None = None