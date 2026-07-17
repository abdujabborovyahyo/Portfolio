"""Database models for the portfolio site."""
from django.db import models
from django.utils import timezone


class Skill(models.Model):
    """A technical skill displayed as a badge in the About section."""

    class Category(models.TextChoices):
        LANGUAGE = "language", "Language"
        FRAMEWORK = "framework", "Framework"
        DATABASE = "database", "Database"
        TOOL = "tool", "Tool"
        OTHER = "other", "Other"

    name = models.CharField(max_length=60, unique=True)
    category = models.CharField(
        max_length=20, choices=Category.choices, default=Category.OTHER
    )
    proficiency = models.PositiveSmallIntegerField(
        default=80, help_text="Proficiency from 0 to 100."
    )
    order = models.PositiveIntegerField(
        default=0, help_text="Lower numbers are shown first."
    )

    class Meta:
        ordering = ["order", "name"]

    def __str__(self) -> str:
        return self.name


class Project(models.Model):
    """A showcased portfolio project rendered as a card."""

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True)
    description = models.TextField()
    tech_tags = models.CharField(
        max_length=255,
        help_text="Comma-separated technologies, e.g. 'Django, FastAPI, Redis'.",
    )
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    image_url = models.URLField(blank=True)
    featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(
        default=0, help_text="Lower numbers are shown first."
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self) -> str:
        return self.title

    @property
    def tech_list(self) -> list[str]:
        """Return the technology tags as a cleaned list."""
        return [tag.strip() for tag in self.tech_tags.split(",") if tag.strip()]


class Message(models.Model):
    """A contact-form submission stored in the database."""

    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    body = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} <{self.email}>"
