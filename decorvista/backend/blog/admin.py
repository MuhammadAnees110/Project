from django.contrib import admin
from .models import BlogTag, Post


@admin.register(BlogTag)
class BlogTagAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_published', 'created_at')
    list_filter = ('is_published',)
    search_fields = ('title',)
    prepopulated_fields = {"slug": ("title",)}
