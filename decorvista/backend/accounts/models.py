from django.db import models
from django.contrib.auth import get_user_model


class Profile(models.Model):
    class Role(models.TextChoices):
        HOMEOWNER = 'HOMEOWNER', 'Homeowner'
        DESIGNER = 'DESIGNER', 'Designer'
        ADMIN = 'ADMIN', 'Admin'

    user = models.OneToOneField(get_user_model(), on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.HOMEOWNER)
    contact_number = models.CharField(max_length=20)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class InteriorDesigner(models.Model):
    user = models.OneToOneField(get_user_model(), on_delete=models.CASCADE, related_name='designer_profile')
    years_of_experience = models.PositiveIntegerField(default=0)
    specialization = models.CharField(max_length=255, blank=True)
    portfolio_url = models.URLField(blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Designer: {self.user.get_full_name() or self.user.username}"


class Design(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='designs')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    data = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} by {self.user.username}"
