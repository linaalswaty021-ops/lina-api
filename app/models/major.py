from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.dbs.base import Base

SCHEMA="training"
class Major(Base):
    __tablename__ = "majors"
    id = mapped_column(Integer(), primary_key=True, index=True)
    name = mapped_column(String(length=100), unique=True, index=True)

    # التعديل: إضافة list لأن التخصص له مواد وطلاب كثر
    subjects: Mapped[list["Subject"]] = relationship(back_populates="major", cascade="all, delete-orphan")
    students: Mapped[list["Student"]] = (relationship(back_populates="major", cascade="all, delete-orphan"))