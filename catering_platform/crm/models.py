from django.db import models

# Create your models here.
# CRM APP (Customer Intelligence)
from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class CustomerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    preferences = models.TextField(blank=True)
    allergies = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    repeat_customer = models.BooleanField(default=False)