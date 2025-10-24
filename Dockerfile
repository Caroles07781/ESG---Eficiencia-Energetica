FROM python:3.11-slim

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONPATH=/code \
    APP_ENV=production \
    POSTGRES_HOST=localhost \
    POSTGRES_PORT=5432

EXPOSE 8000

CMD ["uvicorn", "api_src.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
