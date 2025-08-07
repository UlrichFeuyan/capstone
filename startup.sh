#!/bin/sh

# Appliquer les migrations de base de données
echo "Applying database migrations..."
alembic upgrade head

# Démarrer l'application
echo "Starting application..."
uvicorn app.main:app --host 0.0.0.0 --port 8000
