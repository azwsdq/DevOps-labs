from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from user_backend.__main__ import app
from user_backend.db.session import Database, engine
from user_backend.models.base import Base
from user_backend.models.user import User
from user_backend.settings import settings


USER_URL = "/api/v1/users"
EXISTING_USER = {"id": 1, "name": "Ivan Ivanov", "age": 20, "male": True}
NEW_USER = {"name": "Anna Petrova", "age": 21, "male": False}


@pytest.fixture
def client() -> Iterator[TestClient]:
    # DB_* must point to a separate disposable test database.
    assert settings.DB_NAME == "lab7_tests", "Use only the disposable lab7_tests database"
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with Database() as db:
        db.query(User).delete()
        db.add(User(name=EXISTING_USER["name"], age=EXISTING_USER["age"], male=EXISTING_USER["male"]))
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        with Database() as db:
            db.query(User).delete()


def test_get_existed_user(client: TestClient) -> None:
    response = client.get(f"{USER_URL}/1")
    assert response.status_code == 200
    assert response.json() == EXISTING_USER


def test_get_unexisted_user(client: TestClient) -> None:
    response = client.get(f"{USER_URL}/999999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user(client: TestClient) -> None:
    response = client.post(f"{USER_URL}/", json=NEW_USER)
    assert response.status_code == 201
    user_id = response.json()
    assert type(user_id) is int
    saved = client.get(f"{USER_URL}/{user_id}")
    assert saved.status_code == 200
    assert saved.json() == {"id": user_id, **NEW_USER}


def test_get_users(client: TestClient) -> None:
    response = client.get(f"{USER_URL}/")
    assert response.status_code == 200
    assert response.json() == [EXISTING_USER]


def test_update_user(client: TestClient) -> None:
    response = client.put(f"{USER_URL}/1", json={"name": "Ivan Petrov", "age": 22, "male": False})
    assert response.status_code == 204
    assert response.content == b""
    saved = client.get(f"{USER_URL}/1")
    assert saved.status_code == 200
    assert saved.json() == {**EXISTING_USER, "name": "Ivan Petrov", "age": 22, "male": False}


def test_delete_user(client: TestClient) -> None:
    response = client.delete(USER_URL, params={"user_id": 1})
    assert response.status_code == 204
    assert response.content == b""
    deleted = client.get(f"{USER_URL}/1")
    assert deleted.status_code == 404
    assert deleted.json() == {"detail": "User not found"}
