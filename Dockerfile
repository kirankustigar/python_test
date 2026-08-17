FROM python:3.11-slim

WORKDIR /app

# Environment constants configuration
ENV COMPANY_NAME=DXC_Technology
ENV CONFIG_URL=https://github.com

# FIXED 1: Added space and target dot for file destination
COPY requirements.txt .

# Package library engine setup 
RUN pip install --no-cache-dir -r requirements.txt

# FIXED 2: Updated file parameter to match your actual python code file name 
COPY project_demo.py .

# FIXED 3: Added space right after the CMD keyword
CMD ["python", "project_demo.py"]
