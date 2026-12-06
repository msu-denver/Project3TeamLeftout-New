# Description: Build the CampusBoard web application.
# Author: Soul Martin
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && useradd --create-home --uid 10001 campusboard
COPY src/ src/
COPY tests/ tests/
USER campusboard
EXPOSE 5000
CMD ["sh", "-c", "python -m flask --app src.campusboard init-db && exec gunicorn --bind 0.0.0.0:5000 --workers 2 'src.campusboard:create_app()'"]
