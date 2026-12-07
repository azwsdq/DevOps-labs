#1. Укажите базовый образ python 3.12
FROM python:3.12-slim
WORKDIR /app
RUN pip install pdm
#2. Скопируйте файлы pdm
COPY pyproject.toml pdm.lock ./
#3. Скопируйте исходный код приложения
COPY . .
#4. Установите зависимости и приложение, используя pdm install --prod
RUN pdm install --prod
#5. Укажите точку входа в приложение python модуль user_backend
ENTRYPOINT [ "pdm", "run", "python", "-m", "user_backend" ]
