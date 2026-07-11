from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Project root (expense-ai)
PROJECT_ROOT = Path(__file__).resolve().parent

# Database file
DATABASE_PATH = PROJECT_ROOT / "expense.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

print(f"Using database: {DATABASE_PATH}")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False,  # Change to True if you want to see SQL queries
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


class Base(DeclarativeBase):
    pass


def create_tables():
    """
    Create all database tables.
    """
    import app.models  # Registers SQLAlchemy models

    Base.metadata.create_all(bind=engine)