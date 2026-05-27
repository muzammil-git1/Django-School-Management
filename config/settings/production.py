import os
import dj_database_url
from .base import *
from .base import env


DEBUG = False

# Render sets RENDER_EXTERNAL_HOSTNAME automatically
RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)
else:
    # Fallback to env ALLOWED_HOSTS if provided
    try:
        ALLOWED_HOSTS = env('ALLOWED_HOSTS').split(',')
    except Exception:
        ALLOWED_HOSTS = ['*']

try:
    CSRF_TRUSTED_ORIGINS = env('CSRF_TRUSTED_ORIGINS').split(',')
except Exception:
    if RENDER_EXTERNAL_HOSTNAME:
        CSRF_TRUSTED_ORIGINS = [f'https://{RENDER_EXTERNAL_HOSTNAME}']
    else:
        CSRF_TRUSTED_ORIGINS = []

DEFAULT_APPS.insert(0, 'whitenoise.runserver_nostatic')
INSTALLED_APPS = DEFAULT_APPS + LOCAL_APPS + THIRD_PARTY_APPS

STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'

# Neon / Render Database Configuration
if 'DATABASE_URL' in os.environ:
    DATABASES['default'] = dj_database_url.config(
        conn_max_age=600,
        conn_health_checks=True,
    )
    # Restore the prometheus engine
    DATABASES['default']['ENGINE'] = 'django_prometheus.db.backends.postgresql'
