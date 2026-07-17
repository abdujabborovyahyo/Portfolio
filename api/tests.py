"""Tests for the FastAPI endpoints mounted under ``/api``.

The FastAPI handlers reach the database through the Django ORM wrapped in
``sync_to_async``. Those wrapped calls run in a separate worker thread with
its own database connection, so a plain ``TestCase`` (which keeps test data
inside an uncommitted transaction on the main thread) would not expose the
seeded rows to the handlers. ``TransactionTestCase`` commits the data, making
it visible across connections, which is what these tests rely on.
"""
from django.core import mail
from django.test import TransactionTestCase
from fastapi.testclient import TestClient

from api.main import fastapi_app
from core.models import Message, Project, Skill


class ApiEndpointTests(TransactionTestCase):
    """Exercise the public JSON API endpoints end-to-end."""

    def setUp(self) -> None:
        self.client = TestClient(fastapi_app)

        self.skill = Skill.objects.create(
            name="Python",
            category=Skill.Category.LANGUAGE,
            proficiency=95,
            order=1,
        )
        self.project = Project.objects.create(
            title="Realtime Analytics API",
            slug="realtime-analytics-api",
            description="A high-throughput analytics service.",
            tech_tags="FastAPI, PostgreSQL, Redis",
            github_url="https://github.com/yourname/realtime-analytics-api",
            featured=True,
            order=1,
        )

    def test_health_returns_ok(self) -> None:
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_list_skills(self) -> None:
        response = self.client.get("/api/v1/skills")

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 1)
        skill = data[0]
        self.assertEqual(skill["id"], self.skill.id)
        self.assertEqual(skill["name"], "Python")
        self.assertEqual(skill["category"], Skill.Category.LANGUAGE)
        self.assertEqual(skill["proficiency"], 95)

    def test_list_projects(self) -> None:
        response = self.client.get("/api/v1/projects")

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 1)
        project = data[0]
        self.assertEqual(project["id"], self.project.id)
        self.assertEqual(project["title"], "Realtime Analytics API")
        self.assertEqual(project["slug"], "realtime-analytics-api")
        # ``tech_tags`` is serialized as a cleaned list.
        self.assertEqual(
            project["tech_tags"], ["FastAPI", "PostgreSQL", "Redis"]
        )
        self.assertTrue(project["featured"])

    def test_create_message_success(self) -> None:
        payload = {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "subject": "Hello",
            "body": "This is a valid contact message.",
        }

        response = self.client.post("/api/v1/messages", json=payload)

        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data["name"], "Jane Doe")
        self.assertEqual(data["email"], "jane@example.com")
        self.assertEqual(data["subject"], "Hello")
        self.assertIn("detail", data)

        # The message must be persisted to the database.
        self.assertEqual(Message.objects.count(), 1)
        message = Message.objects.get()
        self.assertEqual(message.name, "Jane Doe")
        self.assertEqual(message.email, "jane@example.com")

        # A notification email should be sent to the site owner.
        self.assertEqual(len(mail.outbox), 1)

    def test_create_message_without_optional_subject(self) -> None:
        payload = {
            "name": "John",
            "email": "john@example.com",
            "body": "A message without a subject line.",
        }

        response = self.client.post("/api/v1/messages", json=payload)

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Message.objects.count(), 1)
        self.assertEqual(Message.objects.get().subject, "")

    def test_create_message_invalid_email(self) -> None:
        payload = {
            "name": "Jane",
            "email": "not-an-email",
            "body": "This is a valid length message body.",
        }

        response = self.client.post("/api/v1/messages", json=payload)

        self.assertEqual(response.status_code, 422)
        self.assertEqual(Message.objects.count(), 0)

    def test_create_message_body_too_short(self) -> None:
        payload = {
            "name": "Jane",
            "email": "jane@example.com",
            "body": "short",
        }

        response = self.client.post("/api/v1/messages", json=payload)

        self.assertEqual(response.status_code, 422)
        self.assertEqual(Message.objects.count(), 0)

    def test_create_message_missing_name(self) -> None:
        payload = {
            "email": "jane@example.com",
            "body": "This is a valid length message body.",
        }

        response = self.client.post("/api/v1/messages", json=payload)

        self.assertEqual(response.status_code, 422)
        self.assertEqual(Message.objects.count(), 0)
