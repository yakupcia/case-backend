#!/bin/bash
# Script to generate and run migrations in Docker

echo "Making migrations..."
docker-compose exec web python manage.py makemigrations

echo "Running migrations..."
docker-compose exec web python manage.py migrate

echo "Migrations completed!"

