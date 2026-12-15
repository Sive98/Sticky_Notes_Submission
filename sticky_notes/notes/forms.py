from django import forms
from .models import StickyNote


class StickyNoteForm(forms.ModelForm):
    class Meta:
        model = StickyNote
        fields = ["title", "content"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Enter a title"}),
            "content": forms.Textarea(attrs={"rows": 5, "placeholder": "Write your note..."}),
        }
