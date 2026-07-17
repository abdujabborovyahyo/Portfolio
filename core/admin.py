"""Django admin configuration for portfolio content management."""
from django.contrib import admin

from .models import Message, Project, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "order")
    list_editable = ("category", "proficiency", "order")
    list_filter = ("category",)
    search_fields = ("name",)
    ordering = ("order", "name")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "order", "created_at")
    list_editable = ("featured", "order")
    list_filter = ("featured", "created_at")
    search_fields = ("title", "description", "tech_tags")
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "created_at"
    fieldsets = (
        (None, {"fields": ("title", "slug", "description", "tech_tags")}),
        ("Links", {"fields": ("github_url", "live_url", "image_url")}),
        ("Display", {"fields": ("featured", "order", "created_at")}),
    )


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_editable = ("is_read",)
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "body")
    readonly_fields = ("name", "email", "subject", "body", "created_at")
    date_hierarchy = "created_at"

    def has_add_permission(self, request):
        # Messages are created only via the public contact form.
        return False
