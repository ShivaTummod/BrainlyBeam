

# Create your models here.
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    size = models.IntegerField()  # assuming numeric size (like shoe size or shirt size)

    def __str__(self):
        return f"{self.name} - ₹{self.price} - Size {self.size}"
