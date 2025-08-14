from django.contrib import admin
from .models import Tag, Inspiration, FavoriteInspiration


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Inspiration)
class InspirationAdmin(admin.ModelAdmin):
    list_display = ('title', 'room_type', 'theme', 'color_scheme', 'created_at')
    list_filter = ('room_type', 'theme', 'color_scheme')
    search_fields = ('title',)


@admin.register(FavoriteInspiration)
class FavoriteInspirationAdmin(admin.ModelAdmin):
    list_display = ('user', 'inspiration', 'created_at')
