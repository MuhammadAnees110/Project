from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=220, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    product_name = models.CharField(max_length=255)
    brand = models.CharField(max_length=255, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    dimensions = models.CharField(max_length=255, blank=True)
    materials = models.CharField(max_length=255, blank=True)

    categories = models.ManyToManyField(Category, through='ProductCategory', related_name='products', blank=True)

    def __str__(self):
        return self.product_name


class ProductCategory(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.CharField(max_length=255, blank=True)

    class Meta:
        unique_together = ('product', 'category')

    def __str__(self):
        return f"{self.product} -> {self.category}"
