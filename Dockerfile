FROM python:3.11-slim

WORKDIR /app

#environment mention company_name variable and initech variable name if we pass company_name it will print initech 
ENV COMPANY_NAME=Initech

#copies the data from requirements.txt file
COPY requirements.txt .

# Installs the external third-party software libraries (packages) listed inside your requirements file.
RUN pip install --no-cache-dir -r requirements.txt

COPY project_test .

CMD ["python","project_test"]