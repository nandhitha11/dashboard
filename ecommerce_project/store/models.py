from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.FloatField()
    discount_price = models.FloatField(blank=True, null=True)
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
    available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    def get_price(self):
        return self.discount_price if self.discount_price else self.price

class Offer(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    discount_percent = models.IntegerField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
