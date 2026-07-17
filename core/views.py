"""Views for the portfolio site.

The home page renders the Hero, About, Projects and Contact sections.
The contact form supports both a normal POST and an HTMX-powered submission
that swaps in a success partial without a full page reload.
"""
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import render
from django.template.loader import render_to_string
from django.http import HttpResponse

from .forms import ContactForm
from .models import Project, Skill


def _notify_owner(message) -> None:
    """Send an email notification about a new contact message."""
    subject = message.subject or f"New portfolio message from {message.name}"
    body = (
        f"Name: {message.name}\n"
        f"Email: {message.email}\n"
        f"Subject: {message.subject or '(none)'}\n\n"
        f"{message.body}"
    )
    send_mail(
        subject=subject,
        message=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.CONTACT_NOTIFY_EMAIL],
        fail_silently=True,
    )


def home(request):
    """Render the single-page portfolio and handle contact submissions."""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            message = form.save()
            _notify_owner(message)
            if request.headers.get("HX-Request"):
                html = render_to_string(
                    "core/partials/contact_success.html", request=request
                )
                return HttpResponse(html)
            success = True
            form = ContactForm()
        else:
            if request.headers.get("HX-Request"):
                html = render_to_string(
                    "core/partials/contact_form.html",
                    {"form": form},
                    request=request,
                )
                return HttpResponse(html, status=400)
            success = False
    else:
        form = ContactForm()
        success = False

    context = {
        "form": form,
        "success": success,
        "skills": Skill.objects.all(),
        "projects": Project.objects.filter(featured=True),
    }
    return render(request, "core/index.html", context)
