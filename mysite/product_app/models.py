from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    category_image = models.ImageField(upload_to='category_images')
    category_name = models.CharField(max_length=225, unique=True)

    def __str__(self):
        return self.category_name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    product_name = models.CharField(max_length=225)
    price = models.IntegerField()
    article_number = models.CharField(max_length=100, unique=True)
    is_official = models.BooleanField(default=False)
    video = models.FileField(upload_to='product_videos/', null=True, blank=True)
    created_date  = models.DateTimeField(auto_now_add=True)
    owner = models.IntegerField()
    product_type = models.BooleanField()

    def __str__(self):
        return self.product_name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    product_image = models.ImageField(upload_to='product_images')
