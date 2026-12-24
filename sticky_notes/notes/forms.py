"""Define forms for creating and editing sticky notes."""

from django import forms
from .models import StickyNote


class StickyNoteForm(forms.ModelForm):
    """Provide a form for creating and editing sticky notes."""

    class Meta:
        """Define the model fields and widgets used by the form."""

        model = StickyNote
        fields = ["title", "content"]
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "Enter a title"}
            ),
            "content": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "Write your note..."
                }
            ),
        }
