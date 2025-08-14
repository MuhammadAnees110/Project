from django.db import models
from django.contrib.auth import get_user_model


class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Inspiration(models.Model):
    class RoomType(models.TextChoices):
        LIVING_ROOM = 'LIVING_ROOM', 'Living Room'
        BEDROOM = 'BEDROOM', 'Bedroom'
        KITCHEN = 'KITCHEN', 'Kitchen'
        BATHROOM = 'BATHROOM', 'Bathroom'
        OFFICE = 'OFFICE', 'Office'
        OUTDOOR = 'OUTDOOR', 'Outdoor'

    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='inspiration/')
    room_type = models.CharField(max_length=20, choices=RoomType.choices)
    theme = models.CharField(max_length=255, blank=True)
    color_scheme = models.CharField(max_length=255, blank=True)
    tags = models.ManyToManyField(Tag, blank=True, related_name='inspirations')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class FavoriteInspiration(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    inspiration = models.ForeignKey(Inspiration, on_delete=models.CASCADE, related_name='favorites')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'inspiration')

    def __str__(self):
        return f"{self.user} ❤ {self.inspiration}"
