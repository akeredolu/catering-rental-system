from django.db import models

# Create your models here.
# OPERATIONS APP (Staff & Logistics)
from django.db import models
from bookings.models import Event

class Staff(models.Model):
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

class StaffAssignment(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    role_notes = models.TextField(blank=True)