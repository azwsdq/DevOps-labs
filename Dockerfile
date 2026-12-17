FROM python:3.12-slim
WORKDIR /app
RUN pip install pdm
COPY lab6/backend/pyproject.toml lab6/backend/pdm.lock ./
COPY lab6/backend/ ./
RUN pdm install --prod
ENTRYPOINT ["pdm", "run", "python", "-m", "user_backend"]
