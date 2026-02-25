from django.db import models

# Create your models here.
from django.db import models

class MenuCategory(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    description = models.TextField()
    price_per_person = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='menus/')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class RentalCategory(models.Model):
    name = models.CharField(max_length=120)

    def __str__(self):
        return self.name


class RentalItem(models.Model):
    category = models.ForeignKey(RentalCategory, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity_total = models.PositiveIntegerField()
    image = models.ImageField(upload_to='rentals/')
    requires_maintenance = models.BooleanField(default=False)

    def __str__(self):
        return self.name