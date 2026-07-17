"""Pydantic schemas for the FastAPI service."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class SkillOut(BaseModel):
    """Serialized skill."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    proficiency: int


class ProjectOut(BaseModel):
    """Serialized project."""

    id: int
    title: str
    slug: str
    description: str
    tech_tags: list[str]
    github_url: str
    live_url: str
    image_url: str
    featured: bool
    created_at: datetime


class MessageIn(BaseModel):
    """Incoming contact-form payload."""

    name: str = Field(..., min_length=1, max_length=120)
    email: EmailStr
    subject: str = Field("", max_length=200)
    body: str = Field(..., min_length=10)


class MessageOut(BaseModel):
    """Response after a successful contact submission."""

    id: int
    name: str
    email: EmailStr
    subject: str
    created_at: datetime
    detail: str = "Message received. Thank you for reaching out!"
