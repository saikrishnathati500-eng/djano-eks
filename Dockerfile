
FROM python:3.9-slim

# Python configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Application directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy Django application
COPY . .

# Collect static files
RUN DJANGO_SECRET_KEY=build-only-placeholder \
    python manage.py collectstatic --noinput

# Django/Gunicorn port
EXPOSE 8000

# Start application
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "3", "myproject.wsgi:application"]

