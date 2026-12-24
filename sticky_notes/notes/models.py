"""Define the sticky note data model."""

from django.db import models


class StickyNote(models.Model):
    """Represent an individual sticky note."""

    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        """Define the default ordering for sticky notes."""

        ordering = ["-created_at"]

    def __str__(self):
        """Return the title of the sticky note."""
        return self.title
