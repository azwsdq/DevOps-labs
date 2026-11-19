from typing import TypedDict

from typing_extensions import NotRequired


class UserRecord(TypedDict):
    id: int
    name: str
    email: str
    activated: NotRequired[bool]


class Database:
    def __init__(self) -> None:
        self._users: list[UserRecord] = [
            {
                'id': 1,
                'name': 'Ivan Ivanov',
                'email': 'i.i.ivanov@mail.com',
            },
            {
                'id': 2,
                'name': 'Petr Petrov',
                'email': 'p.p.petrov@mail.com',
            }
        ]

        self._id = len(self._users)

    def get_user_by_email(self, email: str) -> UserRecord | None:
        for user in self._users:
            if user['email'] == email:
                return user
        return None

    def create_user(self, name: str, email: str) -> int:
        self._id += 1
        self._users.append(
            {
                'id': self._id,
                'name': name,
                'email': email,
                'activated': False
            }
        )
        return self._id

    def delete_user_by_email(self, email: str) -> None:
        for user in self._users:
            if user['email'] == email:
                self._users.remove(user)
                return

    def update_user_by_email(self, email: str, name: str) -> None:
        for user in self._users:
            if user['email'] == email:
                user['name'] = name
                return


db = Database()
