import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DB_URL", "sqlite://")
    monkeypatch.setenv("DB_ADDR", "localhost")
    monkeypatch.setenv("DB_USER", "test")
    monkeypatch.setenv("DB_PASSWORD", "test")
    monkeypatch.setenv("DB_NAME", "test")

    from user_backend.__main__ import app
    from user_backend.db import session
    from user_backend.models.base import Base

    engine = create_engine(f"sqlite:///{tmp_path / 'users.sqlite3'}")
    try:
        Base.metadata.create_all(engine)
        monkeypatch.setattr(session, "_session", sessionmaker(bind=engine))
        with TestClient(app) as client:
            yield client
    finally:
        engine.dispose()
