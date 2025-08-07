#!/bin/bash

# Docker entrypoint script for production deployment
# This script ensures the application is properly initialized before starting

# Wait for PostgreSQL to be available
# This prevents Django from trying to connect before the database is ready
echo "Waiting for PostgreSQL..."
while ! nc -z db 5432; do
  sleep 0.1
done
echo "PostgreSQL started"

# Run database migrations
# This ensures the database schema is up to date
echo "Running migrations..."
python manage.py makemigrations
python manage.py migrate

# Run all tests to ensure code quality
# The server will only start if all tests pass
echo "Running tests..."
pytest -v

# Check if tests passed and start server accordingly
if [ $? -eq 0 ]; then
    echo "All tests passed! Starting server..."
    # Start the production server with Gunicorn
    exec gunicorn config.wsgi:application --bind 0.0.0.0:8000
else
    echo "Tests failed! Check the output above."
    exit 1
fi