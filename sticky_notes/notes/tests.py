"""Test the sticky notes models, forms, views and URLs."""

from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import resolve, reverse
from django.utils import timezone

from .forms import StickyNoteForm
from .models import StickyNote


class StickyNoteModelTests(TestCase):
    """Test the StickyNote model."""

    def test_string_representation_is_title(self):
        """Check that a note's string representation is its title."""
        note = StickyNote.objects.create(
            title="Study plan",
            content="Revise Django."
        )
        self.assertEqual(str(note), "Study plan")

    def test_note_stores_title_and_content(self):
        """Check that a note stores its fields and timestamps."""
        note = StickyNote.objects.create(
            title="Reminder",
            content="Submit assignment."
        )
        self.assertEqual(note.title, "Reminder")
        self.assertEqual(note.content, "Submit assignment.")
        self.assertIsNotNone(note.created_at)
        self.assertIsNotNone(note.updated_at)

    def test_notes_are_ordered_newest_first(self):
        """Check that notes are ordered from newest to oldest."""
        StickyNote.objects.filter(pk=self._create_old_note().pk).update(
            created_at=timezone.now() - timedelta(days=1)
        )

        newer_note = StickyNote.objects.create(
            title="Newer note",
            content="This is newer."
        )

        notes = list(StickyNote.objects.all())

        self.assertEqual(notes[0].pk, newer_note.pk)
        self.assertEqual(notes[1].title, "Study plan")

    def _create_old_note(self):
        """Create an older note for ordering tests."""
        return StickyNote.objects.create(
            title="Study plan",
            content="Older note."
        )


class StickyNoteFormTests(TestCase):
    """Test sticky note form validation."""

    def test_form_accepts_valid_input(self):
        """Check that the form accepts valid input."""
        form = StickyNoteForm(data={
            "title": "Valid note",
            "content": "This is valid content."
        })

        self.assertTrue(form.is_valid())

    def test_form_rejects_empty_title(self):
        """Check that the form rejects an empty title."""
        form = StickyNoteForm(data={
            "title": "",
            "content": "Some content."
        })

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_form_rejects_empty_content(self):
        """Check that the form rejects empty content."""
        form = StickyNoteForm(data={
            "title": "Valid title",
            "content": ""
        })

        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_form_rejects_title_longer_than_200_characters(self):
        """Check that the form rejects titles exceeding 200 characters."""
        form = StickyNoteForm(data={
            "title": "A" * 201,
            "content": "Some content."
        })

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_form_accepts_title_of_exactly_200_characters(self):
        """Check that the form accepts a 200-character title."""
        form = StickyNoteForm(data={
            "title": "A" * 200,
            "content": "Some content."
        })

        self.assertTrue(form.is_valid())


class StickyNoteViewTests(TestCase):
    """Test the sticky note views and CRUD operations."""

    def setUp(self):
        """Create a note used by the view tests."""
        self.note = StickyNote.objects.create(
            title="First note",
            content="This is a test note."
        )

    def test_homepage_displays_notes(self):
        """Check that the homepage displays saved notes."""
        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "First note")

    def test_homepage_displays_newest_notes_first(self):
        """Check that the homepage displays newest notes first."""
        StickyNote.objects.filter(pk=self.note.pk).update(
            created_at=timezone.now() - timedelta(days=1)
        )

        newer_note = StickyNote.objects.create(
            title="Newest note",
            content="This is the newest note."
        )

        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["notes"][0].pk,
            newer_note.pk
        )

    def test_homepage_displays_empty_state(self):
        """Check that the homepage displays its empty state."""
        StickyNote.objects.all().delete()

        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "You have no sticky notes yet."
        )

    def test_create_note_get_displays_form(self):
        """Check that a GET request displays the creation form."""
        response = self.client.get(reverse("note_create"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create a note")

    def test_create_note_post_saves_note(self):
        """Check that a POST request creates a new note."""
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "New note",
                "content": "Created during testing."
            }
        )

        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(
            StickyNote.objects.filter(title="New note").exists()
        )

    def test_invalid_note_submission_does_not_save(self):
        """Check that an invalid note is not saved."""
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "",
                "content": "Content without a title."
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(StickyNote.objects.count(), 1)
        self.assertIn("title", response.context["form"].errors)

    def test_empty_content_submission_does_not_save(self):
        """Check that a note with empty content is not saved."""
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "Valid title",
                "content": ""
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(StickyNote.objects.count(), 1)
        self.assertIn("content", response.context["form"].errors)

    def test_title_longer_than_200_characters_is_rejected(self):
        """Check that a title exceeding 200 characters is rejected."""
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "A" * 201,
                "content": "Some content."
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(StickyNote.objects.count(), 1)
        self.assertIn("title", response.context["form"].errors)

    def test_note_detail_displays_note(self):
        """Check that the detail page displays the selected note."""
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This is a test note.")

    def test_update_note_changes_saved_values(self):
        """Check that editing a note updates its saved values."""
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {
                "title": "Updated title",
                "content": "Updated content."
            }
        )

        self.assertRedirects(
            response,
            reverse("note_detail", args=[self.note.pk])
        )

        self.note.refresh_from_db()

        self.assertEqual(self.note.title, "Updated title")
        self.assertEqual(self.note.content, "Updated content.")

    def test_invalid_edit_does_not_change_saved_note(self):
        """Check that invalid edits do not change a saved note."""
        original_title = self.note.title
        original_content = self.note.content

        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {
                "title": "",
                "content": "Updated content."
            }
        )

        self.assertEqual(response.status_code, 200)

        self.note.refresh_from_db()

        self.assertEqual(self.note.title, original_title)
        self.assertEqual(self.note.content, original_content)
        self.assertIn("title", response.context["form"].errors)

    def test_updated_at_changes_when_note_is_edited(self):
        """Check that editing a note updates its timestamp."""
        original_updated_at = self.note.updated_at
        future_time = original_updated_at + timedelta(seconds=5)

        with patch(
            "django.db.models.fields.timezone.now",
            return_value=future_time
        ):
            response = self.client.post(
                reverse("note_update", args=[self.note.pk]),
                {
                    "title": "Timestamp updated",
                    "content": "Updated content."
                }
            )

        self.assertRedirects(
            response,
            reverse("note_detail", args=[self.note.pk])
        )

        self.note.refresh_from_db()

        self.assertGreater(
            self.note.updated_at,
            original_updated_at
        )

    def test_edit_nonexistent_note_returns_404(self):
        """Check that editing a missing note returns HTTP 404."""
        response = self.client.get(
            reverse("note_update", args=[99999])
        )

        self.assertEqual(response.status_code, 404)

    def test_delete_note_get_shows_confirmation(self):
        """Check that a GET request displays deletion confirmation."""
        response = self.client.get(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Are you sure")

    def test_delete_note_post_removes_note(self):
        """Check that a POST request deletes the selected note."""
        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(
            StickyNote.objects.filter(pk=self.note.pk).exists()
        )

    def test_delete_nonexistent_note_returns_404(self):
        """Check that deleting a missing note returns HTTP 404."""
        response = self.client.post(
            reverse("note_delete", args=[99999])
        )

        self.assertEqual(response.status_code, 404)

    def test_missing_note_detail_returns_404(self):
        """Check that a missing note detail returns HTTP 404."""
        response = self.client.get(
            reverse("note_detail", args=[99999])
        )

        self.assertEqual(response.status_code, 404)


class StickyNoteURLTests(TestCase):
    """Test sticky note URL resolution."""

    def test_note_urls_resolve_to_correct_views(self):
        """Check that all note URLs resolve to their expected views."""
        test_cases = [
            ("note_list", [], "note_list"),
            ("note_create", [], "note_create"),
            ("note_detail", [1], "note_detail"),
            ("note_update", [1], "note_update"),
            ("note_delete", [1], "note_delete"),
        ]

        for url_name, args, expected_view in test_cases:
            with self.subTest(url_name=url_name):
                url = reverse(url_name, args=args)
                match = resolve(url)

                self.assertEqual(
                    match.func.__name__,
                    expected_view
                )
