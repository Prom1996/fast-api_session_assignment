from typing import Dict, Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.api.api_v1.endpoints import sessions
from app.core.config import settings
from app.db.session import SessionLocal
from app.main import app
from app.tests.utils.user import authentication_token_from_email
from app.tests.utils.utils import get_superuser_token_headers


@pytest.fixture(scope="session")
def db() -> Generator:
    yield SessionLocal()


@pytest.fixture(autouse=True)
def clean_stores():
    """Automatically clean stores before and after each test"""
    # Before test
    sessions.session_store.clear()
    sessions.chat_store.clear()

    yield  # Run the test

    # After test
    sessions.session_store.clear()
    sessions.chat_store.clear()

@pytest.fixture(scope="module")
def client() -> Generator:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def superuser_token_headers(client: TestClient) -> Dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="module")
def normal_user_token_headers(client: TestClient, db: Session) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )

@pytest.fixture
def sample_session_data():
    """Sample session data for testing"""
    return {
        "session_user": "test_user"
    }

@pytest.fixture
def sample_chat_message():
    """Sample chat message for testing"""
    return {
        "role": "user",
        "content": "Hello, this is a test message"
    }