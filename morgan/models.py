from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=100, unique=True)
    category_image = models.ImageField(upload_to='photo_category/')

    def __str__(self):
        return f'{self.category_name}'


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    product_type = models.BooleanField()
    owner = models.CharField(max_length=100)
    phone_number = PhoneNumberField()
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_image = models.ImageField(upload_to='photo_product/')
    create_date = models.DateTimeField(auto_now_add=True)


def __str__(self):
    return f'{self.product_name}'