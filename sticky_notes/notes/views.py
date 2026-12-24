"""Handle the sticky note application views."""

from django.shortcuts import get_object_or_404, redirect, render

from .forms import StickyNoteForm
from .models import StickyNote


def note_list(request):
    """Display all sticky notes."""
    notes = StickyNote.objects.all()
    return render(request, "notes/note_list.html", {"notes": notes})


def note_create(request):
    """Create a new sticky note using submitted form data."""
    if request.method == "POST":
        form = StickyNoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = StickyNoteForm()

    return render(
        request,
        "notes/note_form.html",
        {"form": form, "page_title": "Create a note"}
    )


def note_detail(request, pk):
    """Display the details of a selected sticky note."""
    note = get_object_or_404(StickyNote, pk=pk)
    return render(request, "notes/note_detail.html", {"note": note})


def note_update(request, pk):
    """Update an existing sticky note."""
    note = get_object_or_404(StickyNote, pk=pk)

    if request.method == "POST":
        form = StickyNoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("note_detail", pk=note.pk)
    else:
        form = StickyNoteForm(instance=note)

    return render(
        request,
        "notes/note_form.html",
        {"form": form, "page_title": "Edit note"}
    )


def note_delete(request, pk):
    """Delete a sticky note after a POST request."""
    note = get_object_or_404(StickyNote, pk=pk)

    if request.method == "POST":
        note.delete()
        return redirect("note_list")

    return render(
        request,
        "notes/note_confirm_delete.html",
        {"note": note}
    )
