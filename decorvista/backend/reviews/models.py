from django.db import models
from django.contrib.auth import get_user_model
from accounts.models import InteriorDesigner
from catalog.models import Product


class Review(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='reviews')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True, related_name='reviews')
    designer = models.ForeignKey(InteriorDesigner, on_delete=models.CASCADE, null=True, blank=True, related_name='reviews')
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if not self.product and not self.designer:
            raise ValueError('Review must be linked to either a product or a designer')

    def __str__(self):
        target = self.product or self.designer
        return f"Review by {self.user} for {target}"
