"""Configure sticky note administration in Django."""

from django.contrib import admin

from .models import StickyNote


@admin.register(StickyNote)
class StickyNoteAdmin(admin.ModelAdmin):
    """Customise the administration interface for sticky notes."""

    list_display = ("title", "created_at", "updated_at")
    search_fields = ("title", "content")
