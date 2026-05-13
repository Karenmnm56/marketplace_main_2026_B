import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser


# =========================
# 👤 Usuario
# =========================
class User(AbstractUser):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    is_critic = models.BooleanField(default=False)

    def __str__(self):
        return self.username


# =========================
# 🎭 Género
# =========================
class Genre(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# =========================
# 🎬 Actor
# =========================
class Actor(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=150)

    birth_date = models.DateField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name


# =========================
# 🍿 Película
# =========================
class Movie(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    title = models.CharField(max_length=150)

    description = models.TextField()

    release_year = models.PositiveIntegerField()

    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        default=0.0
    )

    director = models.CharField(
        max_length=150,
        blank=True
    )

    actors = models.ManyToManyField(
        Actor,
        related_name='movies'
    )

    genres = models.ManyToManyField(
        Genre,
        related_name='movies'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# =========================
# 📋 Watchlist
# =========================
class Watchlist(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='watchlists'
    )

    movies = models.ManyToManyField(
        Movie,
        through='WatchlistItem',
        related_name='watchlists'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Watchlist {self.id}"


# =========================
# 🎞️ Watchlist Item
# =========================
class WatchlistItem(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    watchlist = models.ForeignKey(
        Watchlist,
        on_delete=models.CASCADE
    )

    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE
    )

    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('watchlist', 'movie')

    def __str__(self):
        return f"{self.movie} added on {self.added_at}"