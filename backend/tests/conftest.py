import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

os.environ["DATABASE_URL"] = "sqlite:///./test.db"
os.environ["REDIS_URL"] = "redis://localhost:6379/15"
os.environ["JWT_SECRET"] = "test-secret"
os.environ["TELEGRAM_BOT_TOKEN"] = "test-token"

from app.database import Base, SessionLocal, engine  # noqa: E402
from app.deps.auth import get_current_user  # noqa: E402
from app.main import app  # noqa: E402
from app.models import User  # noqa: E402


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
    test_db = Path("test.db")
    if test_db.exists():
        test_db.unlink()


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr("app.main.check_database_connection", lambda: True)
    monkeypatch.setattr("app.main.redis_client.ping", lambda: True)
    return TestClient(app)


@pytest.fixture
def auth_client(client):
    db = SessionLocal()
    user = User(telegram_id=1, first_name="Test", username="tester")
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    app.dependency_overrides[get_current_user] = lambda: user
    yield client
    app.dependency_overrides.clear()
