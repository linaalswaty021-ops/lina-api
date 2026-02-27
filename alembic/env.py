from __future__ import annotations

import os
import sys
from logging.config import fileConfig

from alembic import context
from dotenv import load_dotenv
from sqlalchemy import engine_from_config, pool

# Ensure project root is importable
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Load .env
load_dotenv(os.path.join(ROOT_DIR, ".env"), override=True)

from app.core.config import settings

# --- التعديل الجوهري هنا ---
from app.dbs.base import Base
# استيراد الموديلات بالأسماء الصحيحة التي أرسلتها في الكود السابق
# إذا كانت الملفات بأسماء مختلفة (مثل students.py بدلاً من student.py) تأكد منها هنا
from app.models.student import Student
from app.models.major import Major
from app.models.marks import Mark
from app.models.subject import Subject

target_metadata = Base.metadata
# --------------------------

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

def get_url() -> str:
    return settings.DATABASE_URL

def run_migrations_offline() -> None:
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    configuration = config.get_section(config.config_ini_section) or {}
    configuration["sqlalchemy.url"] = get_url()

    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
        future=True,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            render_as_batch=True # مفيد لتجنب بعض مشاكل SQLite/Postgres
        )
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()