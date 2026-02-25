from django.db import models

# Create your models here.
# PAYMENTS & INVOICING
from django.db import models
from bookings.models import Booking

class Invoice(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    issued_date = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)

class Payment(models.Model):
    METHODS = (
        ('card', 'Card'),
        ('bank', 'Bank Transfer'),
    )

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=20, choices=METHODS)
    transaction_ref = models.CharField(max_length=255, blank=True)
    receipt = models.FileField(upload_to='receipts/', blank=True)
    paid_at = models.DateTimeField(auto_now_add=True)