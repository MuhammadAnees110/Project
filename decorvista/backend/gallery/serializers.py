from rest_framework import serializers
from .models import Tag, Inspiration, FavoriteInspiration


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']


class InspirationSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(queryset=Tag.objects.all(), many=True, write_only=True, required=False, source='tags')

    class Meta:
        model = Inspiration
        fields = ['id', 'title', 'image', 'room_type', 'theme', 'color_scheme', 'tags', 'tag_ids', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        tags = validated_data.pop('tags', [])
        insp = Inspiration.objects.create(**validated_data)
        if tags:
            insp.tags.set(tags)
        return insp

    def update(self, instance, validated_data):
        tags = validated_data.pop('tags', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if tags is not None:
            instance.tags.set(tags)
        return instance


class FavoriteInspirationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteInspiration
        fields = ['id', 'user', 'inspiration', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']