from fastapi import APIRouter, HTTPException, status

from user_server.schemas.user import CreateUser, UserInfo
from user_server.fake_db import db

router = APIRouter()


USER_NOT_FOUND = "User not found"
EMAIL_EXISTS = "User with this email already exists"


@router.get(
    "",
    status_code=status.HTTP_200_OK,
    response_model=UserInfo,
    responses={404: {"description": USER_NOT_FOUND}},
)
async def get_user(email: str) -> UserInfo:
    """Получение пользователя по email"""
    user = db.get_user_by_email(email)
    if user is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, USER_NOT_FOUND)
    return UserInfo(
        id=user['id'],
        name=user['name'],
        email=user['email']
    )


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=int,
    responses={409: {"description": EMAIL_EXISTS}},
)
async def create_user(data: CreateUser) -> int:
    """Создание пользователя"""
    if db.get_user_by_email(data.email) is not None:
        raise HTTPException(status.HTTP_409_CONFLICT, EMAIL_EXISTS)
    return db.create_user(data.name, data.email)


@router.patch(
    "",
    status_code=status.HTTP_200_OK,
    response_model=int,
    responses={404: {"description": USER_NOT_FOUND}},
)
async def update_user(data: CreateUser) -> int:
    """Изменение имени пользователя"""
    user = db.get_user_by_email(data.email)
    if user is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, USER_NOT_FOUND)
    db.update_user_by_email(data.email, data.name)
    return user['id']


@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(email: str) -> None:
    """Удаление пользователя"""
    db.delete_user_by_email(email)
