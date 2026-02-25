from django.db import models

# Create your models here.
from django.db import models
from bookings.models import Booking

class ClientDocument(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    file = models.FileField(upload_to="client_docs/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    
class EventTimeline(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    time = models.TimeField()
    notes = models.TextField(blank=True)