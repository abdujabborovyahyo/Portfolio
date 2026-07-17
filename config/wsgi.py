"""WSGI config for the Portfolio project.

Exposes the WSGI callable as a module-level variable named ``application``.
This entrypoint serves only the Django side (no FastAPI). Use the ASGI
entrypoint (``config.asgi``) to serve Django together with FastAPI.
"""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_wsgi_application()
