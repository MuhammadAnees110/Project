from django.contrib import admin
from .models import Page, Announcement


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('slug', 'title', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('slug', 'title')


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
