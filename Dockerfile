FROM python:3.11-slim

WORKDIR /app

COPY project_test .

CMD ["python","project_test"]