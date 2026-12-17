# Результаты проверки ЛР7

Проверки 17.12.2026:

| Проверка | Результат | Подтверждение |
| --- | --- | --- |
| Full tests в main | 6 passed | https://github.com/azwsdq/DevOps-labs/actions/runs/50059033299 |
| PR с намеренной ошибкой | 1 failed, 5 passed; BLOCKED | https://github.com/azwsdq/DevOps-labs/pull/1 |
| Исправленный PR | 6 passed; CLEAN | https://github.com/azwsdq/DevOps-labs/pull/2 |
| Build and Delivery, повторный запуск после добавления секрета | success | https://github.com/azwsdq/DevOps-labs/actions/runs/50059127064 |
| Запуск опубликованного образа | GET /api/v1/users/ → HTTP 200, [] | Локальный контейнер с отдельной тестовой БД |

Опубликованный образ: `azwsdq/my-app:latest`.

Digest проверенного образа: `sha256:84372c8ff931e78cb11f783815d1ae8b871f612cf4722d5cca0a10dce29855af`.

`pr-failed.json` и `pr-passed.json` — состояния PR, полученные из GitHub после завершения проверок и до добавления отчёта. Первый PR закрыт по методичке. В исправленном PR демонстрационная ошибка уже устранена.
