import asyncio

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from app.core.config import settings
from app.db.base import Base
from app.db.sessions import get_session
from app.main import app
from app.models.ticket import Ticket  # noqa: F401

TEST_URL = settings.test_database_url
if not TEST_URL or not TEST_URL.endswith("_test"):
    raise RuntimeError("TEST_DATABASE_URL must be set and must end with _test")

engine = create_async_engine(TEST_URL, poolclass=NullPool)
TestSession = async_sessionmaker(engine, expire_on_commit=False)


async def override_get_session():
    async with TestSession() as session:
        yield session


async def reset_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


@pytest.fixture(autouse=True)
def fresh_database():
    asyncio.run(reset_tables())
    app.dependency_overrides[get_session] = override_get_session
    yield
    app.dependency_overrides.clear()


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c
