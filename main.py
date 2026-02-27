import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlalchemy import text  # السطر الجديد المطلوب

from app.core.config import settings
from app.utilities.logging_client import logger

# استيراد الراوترات
from app.routers.marks import router as MarksRouter
from app.routers.students import router as StudentsRouter
from app.routers.major import router as MajorsRouter
from app.routers.subject import router as SubjectsRouter

from app.dbs.deps import SessionLocal
from app.models.major import Major


def seed_data():
    db = SessionLocal()
    try:
        # 1. إضافة التخصصات إذا لم تكن موجودة
        if db.query(Major).count() == 0:
            majors_list = [
                "Artificial Intelligence",
                "Cyber Security",
                "Medicine",
                "Mechanical Engineering",
                "Pilot"
            ]
            majors = [Major(name=m) for m in majors_list]
            db.add_all(majors)
            db.commit()

            print("\n--- Available Majors List ---")
            for index, name in enumerate(majors_list, 1):
                print(f"ID: {index} -> {name}")
            print("------------------------------\n")

        # 2. تصحيح عداد الـ ID للجداول (حل مشكلة الـ UniqueViolation)
        # سيقوم الكود بالبحث عن أعلى ID مستخدم ويبدأ العد منه للعمليات القادمة
        tables = ["subjects", "majors", "students", "marks"]
        for table in tables:
            db.execute(text(
                f"SELECT setval(pg_get_serial_sequence('{table}', 'id'), coalesce(max(id), 0) + 1, false) FROM {table};"))

        db.commit()
        print("Database Sequences Synchronized Successfully!")

    except Exception as e:
        logger.error(f"Error during seeding/sequence reset: {e}")
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    seed_data()
    yield


app = FastAPI(title="Base School", lifespan=lifespan)

# ربط الراوترات الأربعة
app.include_router(router=MarksRouter)
app.include_router(router=StudentsRouter)
app.include_router(router=MajorsRouter)
app.include_router(router=SubjectsRouter)

logger.info("Server Started")


def main():
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=settings.RELOAD)


if __name__ == "__main__":
    main()