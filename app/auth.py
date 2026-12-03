import hashlib
import os
from sqlalchemy.orm import Session
from app.db import User


def hash_password(password: str, salt: str | None = None) -> str:
    if salt is None:
        salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000
    ).hex()
    return f"{salt}${digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, digest = stored_hash.split("$", 1)
    except ValueError:
        return False
    computed = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000
    ).hex()
    return computed == digest


def register_user(
    db: Session, email: str, password: str, name: str | None = None
) -> tuple[bool, str, User | None]:
    clean_email = email.strip().lower()
    if "@" not in clean_email or len(password) < 6:
        return (
            False,
            "Enter a valid email and a password of at least 6 characters.",
            None,
        )

    existing = db.query(User).filter(User.email == clean_email).first()
    if existing:
        return False, "An account with that email already exists.", None

    user = User(
        email=clean_email,
        name=(name or "").strip() or clean_email.split("@")[0],
        password_hash=hash_password(password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return True, "Account created. You are signed in.", user


def login_user(
    db: Session, email: str, password: str
) -> tuple[bool, str, User | None]:
    clean_email = email.strip().lower()
    user = db.query(User).filter(User.email == clean_email).first()
    if not user or not verify_password(password, user.password_hash):
        return False, "Invalid email or password.", None
    return True, "Signed in successfully.", user