# Лабораторная работа №7

Источник задания: `../Лабораторная работа №7.pdf`. Использован backend из ЛР6 и тесты из ЛР4 (ветка `lab04`, `lab4/tests/test_user.py`). Дополнительные справочные источники не использовались.

## Файлы

- `../lab6/backend/tests/test_user.py` — адаптированные проверки получения, создания, списка, изменения и удаления пользователей. Проверка уникальности email заменена проверкой списка: в модели ЛР6 нет email и ограничения его уникальности.
- `../.github/workflows/regression.yml` — файл `test_user.py` при PR в `main`.
- `../.github/workflows/tests.yml` — все тесты при push в `main`.
- `../.github/workflows/build-and-delivery.yml` — сборка и публикация после успешного `Full tests` в `main`.

Тесты используют отдельный PostgreSQL в Docker. Перед каждым тестом таблицы пересоздаются. Встроена проверка имени БД `lab7_tests`; рабочую БД приложения использовать нельзя.

## Локальная проверка

Из корня репозитория, Python 3.12:

```sh
python -m pip install ./lab6/backend pytest httpx
docker run -d --name lab7-test-db -e POSTGRES_USER=lab7 -e POSTGRES_PASSWORD=lab7 -e POSTGRES_DB=lab7_tests -p 127.0.0.1:55437:5432 postgres:17
docker exec lab7-test-db pg_isready -U lab7 -d lab7_tests
DB_ADDR=127.0.0.1 DB_PORT=55437 DB_USER=lab7 DB_PASSWORD=lab7 DB_NAME=lab7_tests python -m pytest lab6/backend/tests/
docker rm -f lab7-test-db
```

Запускать pytest после готовности PostgreSQL. Имена, пароль и база здесь относятся только к временному тестовому контейнеру.

Корневой Dockerfile собирает backend из lab6/backend. Благодаря этому Build and Delivery использует только шаги входа и сборки/публикации из методички, без дополнительного checkout, head_sha и context. Запуск PostgreSQL в тестовых workflow сохранён по согласованию для существующих тестов ЛР6.

## Настройка Actions по методичке

В Settings → Secrets and variables → Actions задать переменную `DOCKERHUB_USERNAME=azwsdq` и секрет `DOCKERHUB_TOKEN`. Защита `main` должна требовать успешный статус задания `regression` рабочего процесса `Regression test`.

Backend исправлен: получение пользователя, списка и изменение используют `db.scalars(q)` — как уже было сделано в обработчике удаления этого же проекта.

Для демонстрации регрессии в `dev` изменить статус создания пользователя с 201 на 200. Тест `test_create_user` должен упасть. После закрытия PR вернуть 201 и открыть новый PR.
