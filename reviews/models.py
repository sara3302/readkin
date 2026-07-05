from django.db import models
from django.contrib.auth.models import User
from books.models import Book


class Review(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField()

    review_text = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.book.title} ({self.rating}/5)"

# Create your models here.
