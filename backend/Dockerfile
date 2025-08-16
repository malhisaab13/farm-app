FROM python:3.11-slim

# OS deps for pyodbc / ODBC driver
RUN apt-get update && apt-get install -y --no-install-recommends \
    unixodbc unixodbc-dev curl gnupg ca-certificates build-essential \
 && rm -rf /var/lib/apt/lists/*

# MS ODBC Driver 18 for SQL Server
RUN curl https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > /usr/share/keyrings/msprod.gpg \
 && echo "deb [arch=amd64 signed-by=/usr/share/keyrings/msprod.gpg] https://packages.microsoft.com/debian/12/prod bookworm main" > /etc/apt/sources.list.d/msprod.list \
 && apt-get update && ACCEPT_EULA=Y apt-get install -y msodbcsql18 \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
ENV PYTHONPATH=/app
COPY pyproject.toml /app/
RUN pip install --upgrade pip && pip install -e .
COPY app /app/app
COPY alembic.ini /app/
COPY alembic /app/alembic

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
