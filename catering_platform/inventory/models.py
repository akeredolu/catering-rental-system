from django.db import models

# Create your models here.
# Track rental availability & maintenance.
from django.db import models
from services.models import RentalItem

class InventoryLog(models.Model):
    rental_item = models.ForeignKey(RentalItem, on_delete=models.CASCADE)
    quantity_available = models.PositiveIntegerField()
    date = models.DateField()

class MaintenanceRecord(models.Model):
    rental_item = models.ForeignKey(RentalItem, on_delete=models.CASCADE)
    issue = models.TextField()
    resolved = models.BooleanField(default=False)
    reported_at = models.DateTimeField(auto_now_add=True)
    

