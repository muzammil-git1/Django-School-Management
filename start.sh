#!/bin/bash

echo "Starting Celery Worker..."
# Start the Celery worker in the background. 
# We limit concurrency to 1 to save memory on the 512MB free tier.
celery -A config worker --concurrency=1 -l INFO &

echo "Starting Gunicorn Web Server..."
# Start the Django web server
gunicorn config.wsgi:application --bind 0.0.0.0:${PORT:-8000}
