
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

#Copy the dependencies
COPY requirements.txt .

#Install the dependencies 
RUN pip install --no-cache-dir -r requirements.txt

#From application to docker
COPY ./app ./app
COPY tests ./tests

EXPOSE 8080

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
