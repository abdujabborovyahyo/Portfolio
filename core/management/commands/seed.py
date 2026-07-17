"""Seed the database with sample skills and projects.

Usage::

    python manage.py seed
"""
from django.core.management.base import BaseCommand

from core.models import Project, Skill

SKILLS = [
    ("Python", Skill.Category.LANGUAGE, 95, 1),
    ("Django", Skill.Category.FRAMEWORK, 92, 2),
    ("FastAPI", Skill.Category.FRAMEWORK, 90, 3),
    ("Django REST Framework", Skill.Category.FRAMEWORK, 88, 4),
    ("PostgreSQL", Skill.Category.DATABASE, 87, 5),
    ("Redis", Skill.Category.DATABASE, 80, 6),
    ("Docker", Skill.Category.TOOL, 85, 7),
    ("Celery", Skill.Category.TOOL, 82, 8),
    ("Git", Skill.Category.TOOL, 90, 9),
    ("SQL", Skill.Category.LANGUAGE, 88, 10),
]

PROJECTS = [
    {
        "title": "Realtime Analytics API",
        "slug": "realtime-analytics-api",
        "description": (
            "A high-throughput event ingestion and analytics service built "
            "with FastAPI and PostgreSQL, streaming aggregated metrics to "
            "dashboards via WebSockets."
        ),
        "tech_tags": "FastAPI, PostgreSQL, Redis, Docker, WebSockets",
        "github_url": "https://github.com/yourname/realtime-analytics-api",
        "live_url": "",
        "featured": True,
        "order": 1,
    },
    {
        "title": "E-Commerce Backend",
        "slug": "ecommerce-backend",
        "description": (
            "A production-grade e-commerce platform with a Django admin, "
            "Stripe payments, inventory management and an async order "
            "pipeline powered by Celery."
        ),
        "tech_tags": "Django, DRF, PostgreSQL, Celery, Stripe",
        "github_url": "https://github.com/yourname/ecommerce-backend",
        "live_url": "",
        "featured": True,
        "order": 2,
    },
    {
        "title": "Task Orchestration Engine",
        "slug": "task-orchestration-engine",
        "description": (
            "A distributed task scheduler exposing a REST API to define, "
            "queue and monitor background jobs with retries, priorities and "
            "detailed observability."
        ),
        "tech_tags": "FastAPI, Celery, Redis, Docker, Prometheus",
        "github_url": "https://github.com/yourname/task-orchestration-engine",
        "live_url": "",
        "featured": True,
        "order": 3,
    },
    {
        "title": "Content Management API",
        "slug": "content-management-api",
        "description": (
            "A headless CMS with role-based access control, versioned "
            "content, full-text search and a Django admin for editorial "
            "workflows."
        ),
        "tech_tags": "Django, DRF, PostgreSQL, Elasticsearch",
        "github_url": "https://github.com/yourname/content-management-api",
        "live_url": "",
        "featured": True,
        "order": 4,
    },
]


class Command(BaseCommand):
    help = "Populate the database with sample skills and projects."

    def handle(self, *args, **options):
        created_skills = 0
        for name, category, proficiency, order in SKILLS:
            _, created = Skill.objects.update_or_create(
                name=name,
                defaults={
                    "category": category,
                    "proficiency": proficiency,
                    "order": order,
                },
            )
            created_skills += int(created)

        created_projects = 0
        for data in PROJECTS:
            _, created = Project.objects.update_or_create(
                slug=data["slug"], defaults=data
            )
            created_projects += int(created)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete. Skills: {Skill.objects.count()} "
                f"(+{created_skills} new), "
                f"Projects: {Project.objects.count()} "
                f"(+{created_projects} new)."
            )
        )

