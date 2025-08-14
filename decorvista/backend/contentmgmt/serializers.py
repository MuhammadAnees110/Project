from rest_framework import serializers
from .models import Page, Announcement


class PageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = ['id', 'slug', 'title', 'body', 'is_active', 'updated_at']
        read_only_fields = ['id', 'updated_at']


class AnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields = ['id', 'title', 'body', 'published_at']
        read_only_fields = ['id', 'published_at']