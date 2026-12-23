"""Configure the sticky notes Django application."""

from django.apps import AppConfig


class NotesConfig(AppConfig):
    """Define the configuration for the notes application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "notes"
