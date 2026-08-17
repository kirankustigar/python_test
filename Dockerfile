FROM python:3.11-slim

WORKDIR /app

ENV COMPANY_NAME=amazon_weblogic
ENV CONFIG_URL=https://amazon.com

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY project_aws.py .

CMD ["python", "project_aws.py"]
