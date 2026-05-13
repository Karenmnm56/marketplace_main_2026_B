from django.contrib import admin
from .models import (
    User,
    Genre,
    Actor,
    Movie,
    Watchlist,
    WatchlistItem
)

admin.site.register(User)
admin.site.register(Genre)
admin.site.register(Actor)
admin.site.register(Movie)
admin.site.register(Watchlist)
admin.site.register(WatchlistItem)
