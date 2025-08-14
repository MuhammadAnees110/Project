from django.contrib import admin
from .models import AvailabilitySlot, Consultation


@admin.register(AvailabilitySlot)
class AvailabilitySlotAdmin(admin.ModelAdmin):
    list_display = ('designer', 'start_datetime', 'end_datetime', 'is_booked')
    list_filter = ('designer', 'is_booked')


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('user', 'designer', 'scheduled_datetime', 'status')
    list_filter = ('status', 'designer')
