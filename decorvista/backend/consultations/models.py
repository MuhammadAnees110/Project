from django.db import models
from django.contrib.auth import get_user_model
from accounts.models import InteriorDesigner


class AvailabilitySlot(models.Model):
    designer = models.ForeignKey(InteriorDesigner, on_delete=models.CASCADE, related_name='availability_slots')
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    is_booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.designer} {self.start_datetime} - {self.end_datetime}"


class Consultation(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        CONFIRMED = 'CONFIRMED', 'Confirmed'
        CANCELED = 'CANCELED', 'Canceled'
        COMPLETED = 'COMPLETED', 'Completed'

    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='consultations')
    designer = models.ForeignKey(InteriorDesigner, on_delete=models.CASCADE, related_name='consultations')
    scheduled_datetime = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Consultation {self.user} with {self.designer} at {self.scheduled_datetime}"
