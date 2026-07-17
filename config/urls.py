"""Root URL configuration for the Portfolio Django project.

Note: the FastAPI application is mounted under ``/api`` at the ASGI layer
(see ``config/asgi.py``), so no ``/api`` route is declared here.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Serve static assets from the source directory during development so
    # they are available under both runserver (WSGI) and uvicorn (ASGI).
    for static_dir in settings.STATICFILES_DIRS:
        urlpatterns += static(settings.STATIC_URL, document_root=static_dir)
