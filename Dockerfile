FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

ENV CONTAINER_NAME=docker-node

CMD ["python", "app.py"]
