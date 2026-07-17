"""Forms for the portfolio site."""
from django import forms

from .models import Message

INPUT_CLASSES = (
    "w-full rounded-lg border border-slate-300 bg-white px-4 py-3 text-slate-900 "
    "shadow-sm transition placeholder:text-slate-400 focus:border-indigo-500 "
    "focus:outline-none focus:ring-2 focus:ring-indigo-200 "
    "dark:border-slate-700 dark:bg-slate-900 dark:text-slate-100 "
    "dark:placeholder:text-slate-500 dark:focus:border-indigo-500 "
    "dark:focus:ring-indigo-500/30"
)


class ContactForm(forms.ModelForm):
    """Public contact form that stores a :class:`~core.models.Message`."""

    class Meta:
        model = Message
        fields = ["name", "email", "subject", "body"]
        widgets = {
            "name": forms.TextInput(
                attrs={"class": INPUT_CLASSES, "placeholder": "Your name"}
            ),
            "email": forms.EmailInput(
                attrs={"class": INPUT_CLASSES, "placeholder": "you@example.com"}
            ),
            "subject": forms.TextInput(
                attrs={"class": INPUT_CLASSES, "placeholder": "Subject (optional)"}
            ),
            "body": forms.Textarea(
                attrs={
                    "class": INPUT_CLASSES,
                    "rows": 5,
                    "placeholder": "Your message...",
                }
            ),
        }

    def clean_body(self) -> str:
        body = self.cleaned_data["body"].strip()
        if len(body) < 10:
            raise forms.ValidationError(
                "Please provide a message of at least 10 characters."
            )
        return body
