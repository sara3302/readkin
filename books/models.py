from django.db import models


class Book(models.Model):
    google_books_id = models.CharField(
        max_length=100,
        unique=True
    )

    title = models.CharField(max_length=255)

    authors = models.CharField(
        max_length=500,
        blank=True
    )

    description = models.TextField(blank=True)

    categories = models.CharField(
        max_length=500,
        blank=True
    )

    cover_image = models.URLField(blank=True)

    published_date = models.CharField(
        max_length=50,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title

# Create your models here.
