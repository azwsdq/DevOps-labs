# Лабораторная работа № 4. Тестирование Python-приложений

Приложение FastAPI хранит пользователей в памяти и поддерживает GET, POST, PATCH и DELETE по адресу `/api/v1/user`.

## Подготовка окружения

Команды выполняются из каталога `lab4`. Нужен Python 3.10.

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install . pytest httpx
```

Установка по файлу блокировки с uv:

```bash
uv sync --locked
source .venv/bin/activate
```

Обычная синхронизация uv устанавливает группу `test` по умолчанию. С PDM можно использовать `pdm install -G test`.

## Запуск приложения и проверок

```bash
python -m uvicorn user_server.main:app --host 127.0.0.1 --port 8080
```

Swagger UI доступен по адресу <http://127.0.0.1:8080/docs>.

```bash
python -m pytest -v
python -m flake8 src tests
python -m mypy src
python -m mypy --strict src tests
```

Тесты работают без запущенного Uvicorn. Каждый тест получает новый экземпляр базы в памяти.
