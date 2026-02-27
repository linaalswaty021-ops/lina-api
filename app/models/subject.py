from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import mapped_column, relationship, Mapped
from app.dbs.base import Base


class Subject(Base):
    __tablename__ = "subjects"

    id = mapped_column(Integer, primary_key=True)

    name = mapped_column(
        String(length=100), unique=True, index=True
    )

    major_id = mapped_column(ForeignKey("majors.id", ondelete="CASCADE"), nullable=False, index=True)

    # التعديل هنا: نستخدم اسم الكلاس كنص "Major" و "Mark" لمنع الخطوط الحمراء والتعارض
    major: Mapped['Major'] = relationship("Major", back_populates="subjects")
    marks: Mapped[list['Mark']] = relationship("Mark", back_populates="subject", cascade="all, delete-orphan")