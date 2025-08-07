#!/bin/bash

# Docker entrypoint script for development environment
# This script skips tests for faster development iteration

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

# Start the development server
# Uses Django's built-in server with hot reload for development
echo "Starting development server..."
exec python manage.py runserver 0.0.0.0:8000