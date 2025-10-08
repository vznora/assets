FROM python:3.13-slim

WORKDIR /app
# install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*
# install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# expose the django port
EXPOSE 8003
# command to run django application
CMD ["python", "manage.py", "runserver", "0.0.0.0:8003"]    