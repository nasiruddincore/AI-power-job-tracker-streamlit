from datetime import datetime
from pathlib import Path
from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    create_engine,
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATA_DIR / "job_tracker.db"
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

STAGES = [
    "SAVED",
    "APPLIED",
    "OA",
    "SCREEN",
    "TECH",
    "HM",
    "OFFER",
    "ACCEPTED",
    "REJECT",
    "WITHDRAWN",
]


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(120), nullable=True)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    applications = relationship(
        "Application", back_populates="user", cascade="all, delete-orphan"
    )
    contacts = relationship(
        "Contact", back_populates="user", cascade="all, delete-orphan"
    )


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    company_name = Column(String(160), nullable=False)
    role_title = Column(String(160), nullable=False)
    location = Column(String(120), nullable=True)
    source = Column(String(100), nullable=True)
    url = Column(String(500), nullable=True)
    salary_note = Column(String(160), nullable=True)
    stage = Column(String(32), default="SAVED", nullable=False, index=True)
    status_note = Column(Text, nullable=True)
    jd_text = Column(Text, nullable=True)
    skills_csv = Column(Text, default="", nullable=False)
    resume_ref = Column(String(300), nullable=True)
    cover_ref = Column(String(300), nullable=True)
    notes_text = Column(Text, default="", nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    user = relationship("User", back_populates="applications")
    tasks = relationship(
        "Task", back_populates="application", cascade="all, delete-orphan"
    )


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(
        Integer, ForeignKey("applications.id"), nullable=False, index=True
    )
    title = Column(String(200), nullable=False)
    due_at = Column(DateTime, nullable=False)
    done = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    application = relationship("Application", back_populates="tasks")


class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    company_name = Column(String(160), nullable=False)
    name = Column(String(160), nullable=False)
    email = Column(String(255), nullable=True)
    title = Column(String(160), nullable=True)
    notes = Column(Text, nullable=True)

    user = relationship("User", back_populates="contacts")


def init_db() -> None:
    Base.metadata.create_all(bind=engine)