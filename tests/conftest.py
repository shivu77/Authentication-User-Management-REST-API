import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Ensure env variables for auth utils are set before imports
os.environ.setdefault("SECRET_KEY", "testsecret")
os.environ.setdefault("ALGORITHM", "HS256")
os.environ.setdefault("ACCESS_TOKEN_EXPIRE_MINUTES", "30")

from app.main import app
from app.config.database import Base, get_db
from app.models import user as user_model  # register models

# In-memory SQLite database shared across connections in tests
engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def db_session():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client(db_session):
    return TestClient(app)


@pytest.fixture
def test_user_data():
    return {"email": "alice@example.com", "username": "alice", "password": "s3cur3pw"}


@pytest.fixture
def create_test_user(db_session):
    def _create(email="alice@example.com", username="alice", password="s3cur3pw"):
        from app.utils.auth import Hasher
        from app.models.user import User
        u = User(email=email, username=username, hashed_password=Hasher.hash_password(password))
        db_session.add(u)
        db_session.commit()
        db_session.refresh(u)
        return u

    return _create


@pytest.fixture
def generate_test_token():
    def _gen(user_id: int):
        from datetime import timedelta
        from app.utils.auth import create_access_token
        return create_access_token({"id": user_id}, expires_delta=timedelta(minutes=30))

    return _gen

