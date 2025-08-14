from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'user', 'product', 'designer', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']

    def validate(self, attrs):
        if not attrs.get('product') and not attrs.get('designer'):
            raise serializers.ValidationError('Either product or designer must be provided')
        return attrs