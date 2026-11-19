from importlib import import_module
from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from user_server.fake_db.database import Database
from user_server.main import app


USER_URL = "/api/v1/user"
EXISTING_EMAIL = "i.i.ivanov@mail.com"
EXISTING_USER = {
    "id": 1,
    "name": "Ivan Ivanov",
    "email": EXISTING_EMAIL,
}
NEW_USER = {"name": "Anna Petrova", "email": "anna@example.com"}


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    user_router = import_module("user_server.routers.user")
    monkeypatch.setattr(user_router, "db", Database())
    with TestClient(app) as test_client:
        yield test_client


def test_get_existed_user(client: TestClient) -> None:
    response = client.get(USER_URL, params={"email": EXISTING_EMAIL})

    assert response.status_code == 200
    assert response.json() == EXISTING_USER


def test_get_unexisted_user(client: TestClient) -> None:
    response = client.get(USER_URL, params={"email": NEW_USER["email"]})

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user_with_valid_email(client: TestClient) -> None:
    response = client.post(USER_URL, json=NEW_USER)

    assert response.status_code == 201
    user_id = response.json()
    assert type(user_id) is int

    saved = client.get(USER_URL, params={"email": NEW_USER["email"]})
    assert saved.status_code == 200
    assert saved.json() == {"id": user_id, **NEW_USER}


def test_create_user_with_exist_email(client: TestClient) -> None:
    duplicate = {"name": NEW_USER["name"], "email": EXISTING_EMAIL}
    response = client.post(USER_URL, json=duplicate)

    assert response.status_code == 409
    assert response.json() == {"detail": "User with this email already exists"}

    saved = client.get(USER_URL, params={"email": EXISTING_EMAIL})
    assert saved.status_code == 200
    assert saved.json() == EXISTING_USER


def test_update_user_name(client: TestClient) -> None:
    updated = {"name": "Ivan Petrov", "email": EXISTING_EMAIL}
    response = client.patch(USER_URL, json=updated)

    assert response.status_code == 200
    assert response.json() == EXISTING_USER["id"]

    saved = client.get(USER_URL, params={"email": updated["email"]})
    assert saved.status_code == 200
    assert saved.json() == {"id": EXISTING_USER["id"], **updated}


def test_delete_user(client: TestClient) -> None:
    params = {"email": EXISTING_EMAIL}
    response = client.delete(USER_URL, params=params)

    assert response.status_code == 204
    assert response.content == b""

    deleted = client.get(USER_URL, params=params)
    assert deleted.status_code == 404
    assert deleted.json() == {"detail": "User not found"}
