from sqlalchemy import Integer, DateTime, String, ForeignKey, func
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.dbs.base import Base


class Student(Base):
    __tablename__ = "students"

    id = mapped_column(Integer(), primary_key=True)
    name = mapped_column(String(length=100), index=True, nullable=False)
    age = mapped_column(Integer(), nullable=False)
    email = mapped_column(String(length=100), unique=True, index=True, nullable=False)
    phone = mapped_column(String(length=100), nullable=True)
    major_id = mapped_column(ForeignKey("majors.id", ondelete="CASCADE"), nullable=False, index=True)

    major: Mapped["Major"] = relationship(back_populates="students")
    marks: Mapped[list["Mark"]] = relationship(back_populates="student", cascade="all, delete-orphan")

    created_at = mapped_column(DateTime(timezone=False), nullable=False, server_default=func.now())
    updated_at = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )