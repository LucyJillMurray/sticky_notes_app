from django.db import models


class Note(models.Model):
    """Model representing a single sticky note.

    Fields:
    - title: string for the note title with a maximum length of 255 characters.
    - content: TextField for the note content.

    Methods:
    - __str__: Returns a string representation of the note

    :param models.Model: Django's base model class.
    """

    title = models.CharField(max_length=255)
    content = models.TextField()

    def __str__(self):
        return self.title
