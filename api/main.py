"""The FastAPI application mounted under ``/api`` by the ASGI entrypoint.

Django must already be configured before importing this module (the ASGI
entrypoint guarantees this) because the router imports Django models.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .router import router

fastapi_app = FastAPI(
    title="Portfolio API",
    description="High-performance API for the portfolio site (projects, "
    "skills and contact messages).",
    version="1.0.0",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
    redoc_url="/api/redoc",
)

fastapi_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes are exposed under /api/v1/... (prefix here + /v1 in the router).
fastapi_app.include_router(router, prefix="/api")


@fastapi_app.get("/api/health", tags=["meta"])
async def health() -> dict[str, str]:
    """Simple health-check endpoint."""
    return {"status": "ok"}
