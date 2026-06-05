# notes/tests.py
from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteModelTest(TestCase):
    def setUp(self):
        # Create a Note object for testing
        Note.objects.create(title="Test Note", content="This is a test note.")

    def test_note_has_title(self):
        # Test that a Note object has the expected title
        note = Note.objects.get(id=1)
        self.assertEqual(note.title, "Test Note")

    def test_note_has_content(self):
        # Test that a Note object has the expected content
        note = Note.objects.get(id=1)
        self.assertEqual(note.content, "This is a test note.")


class NoteViewTest(TestCase):
    def setUp(self):
        # Create a Note object for testing views
        Note.objects.create(title="Test Note", content="This is a test note.")

    def test_note_list_view(self):
        # Test the note-list view
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_note_detail_view(self):
        # Test the note-detail view
        note = Note.objects.get(id=1)
        response = self.client.get(reverse("note_detail", args=[str(note.id)]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test note.")

    def test_note_update_view(self):
        # Test the note-update view with a form submission
        note = Note.objects.get(id=1)
        response = self.client.post(
            reverse("note_update", args=[str(note.id)]),
            {
                "title": "Updated Note",
                "content": "This note has been updated.",
            },
        )
        # The view redirects to note_list on success
        self.assertEqual(response.status_code, 302)

        # Check the note was actually updated
        note = Note.objects.get(id=1)
        self.assertEqual(note.title, "Updated Note")
        self.assertEqual(note.content, "This note has been updated.")

    def test_note_delete_view(self):
        # Test the note-delete
        length_before = Note.objects.count()
        note = Note.objects.get(id=1)
        response = self.client.post(
            reverse("note_delete", args=[str(note.id)])
        )
        self.assertEqual(response.status_code, 302)

        length_after = Note.objects.count()

        # Check the note was removed
        self.assertEqual(length_after, length_before - 1)
