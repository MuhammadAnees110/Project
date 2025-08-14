from rest_framework import serializers
from .models import AvailabilitySlot, Consultation


class AvailabilitySlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvailabilitySlot
        fields = ['id', 'designer', 'start_datetime', 'end_datetime', 'is_booked']
        read_only_fields = ['id', 'is_booked']


class ConsultationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultation
        fields = ['id', 'user', 'designer', 'scheduled_datetime', 'status', 'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'status', 'created_at', 'updated_at']