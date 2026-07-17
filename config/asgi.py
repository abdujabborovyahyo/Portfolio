"""ASGI config for the Portfolio project.

Serves the Django application together with the FastAPI application.
Django is configured first, then the FastAPI app (which uses the Django ORM)
is mounted under ``/api``. All other paths are handled by Django.
"""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Initialise Django before importing anything that touches the ORM.
django_application = get_asgi_application()

# Import after Django setup so FastAPI routes can use Django models.
from api.main import fastapi_app  # noqa: E402


async def application(scope, receive, send):
    """Route ``/api`` requests to FastAPI and everything else to Django."""
    if scope["type"] == "http" and scope.get("path", "").startswith("/api"):
        await fastapi_app(scope, receive, send)
    else:
        await django_application(scope, receive, send)
