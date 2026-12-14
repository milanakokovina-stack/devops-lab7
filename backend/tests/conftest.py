
import os
from importlib import import_module

os.environ.setdefault("DB_ADDR", "localhost")
os.environ.setdefault("DB_USER", "postgres")
os.environ.setdefault("DB_PASSWORD", "postgres")
os.environ.setdefault("DB_PORT", "5432")
os.environ.setdefault("DB_NAME", "test_db")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from user_backend.__main__ import app
from user_backend.models.base import Base
from user_backend.models.user import User

user_router = import_module("user_backend.routers.user")


@pytest.fixture
def client(tmp_path, monkeypatch):
    database_url = f"sqlite:///{tmp_path}/test.db"

    engine = create_engine(
        database_url,
        connect_args={"check_same_thread": False}
    )

    Base.metadata.create_all(bind=engine)

    original_database = user_router.Database

    def test_database():
        return original_database(database_url)

    monkeypatch.setattr(user_router, "Database", test_database)

    with TestClient(app) as test_client:
        yield test_client

    Base.metadata.drop_all(bind=engine)
    engine.dispose()

