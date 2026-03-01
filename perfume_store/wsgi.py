"""
WSGI config for perfume_store project.
"""
import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perfume_store.settings')
application = get_wsgi_application()
