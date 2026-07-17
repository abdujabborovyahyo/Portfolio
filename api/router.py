"""FastAPI routes backed by the Django ORM.

Django ORM calls are synchronous, so they are wrapped with
``sync_to_async`` to run safely inside the async FastAPI handlers.
"""
from asgiref.sync import sync_to_async
from django.conf import settings
from django.core.mail import send_mail
from fastapi import APIRouter

from core.models import Message, Project, Skill

from .schemas import MessageIn, MessageOut, ProjectOut, SkillOut

router = APIRouter(prefix="/v1", tags=["portfolio"])


@sync_to_async
def _list_projects() -> list[dict]:
    projects = []
    for project in Project.objects.all():
        projects.append(
            {
                "id": project.id,
                "title": project.title,
                "slug": project.slug,
                "description": project.description,
                "tech_tags": project.tech_list,
                "github_url": project.github_url,
                "live_url": project.live_url,
                "image_url": project.image_url,
                "featured": project.featured,
                "created_at": project.created_at,
            }
        )
    return projects


@sync_to_async
def _list_skills() -> list[Skill]:
    return list(Skill.objects.all())


@sync_to_async
def _create_message(payload: MessageIn) -> Message:
    message = Message.objects.create(
        name=payload.name,
        email=payload.email,
        subject=payload.subject,
        body=payload.body,
    )
    send_mail(
        subject=message.subject or f"New portfolio message from {message.name}",
        message=(
            f"Name: {message.name}\n"
            f"Email: {message.email}\n\n"
            f"{message.body}"
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.CONTACT_NOTIFY_EMAIL],
        fail_silently=True,
    )
    return message


@router.get("/projects", response_model=list[ProjectOut])
async def list_projects() -> list[dict]:
    """Return all portfolio projects."""
    return await _list_projects()


@router.get("/skills", response_model=list[SkillOut])
async def list_skills() -> list[Skill]:
    """Return all skills."""
    return await _list_skills()


@router.post("/messages", response_model=MessageOut, status_code=201)
async def create_message(payload: MessageIn) -> Message:
    """Store a contact-form submission and notify the site owner."""
    return await _create_message(payload)
