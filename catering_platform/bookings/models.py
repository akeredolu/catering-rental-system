from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Event(models.Model):
    EVENT_TYPES = (
        ('wedding', 'Wedding'),
        ('corporate', 'Corporate'),
        ('birthday', 'Birthday'),
        ('other', 'Other'),
    )

    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    event_date = models.DateField()
    guest_count = models.PositiveIntegerField()
    location = models.CharField(max_length=255)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.event_type} - {self.event_date}"
    
    
# Quote & Booking Orders
class Quote(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    valid_until = models.DateField()
    approved = models.BooleanField(default=False)

    def __str__(self):
        return f"Quote #{self.id}"
    
class Booking(models.Model):
    STATUS = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )

    event = models.OneToOneField(Event, on_delete=models.CASCADE)
    quote = models.ForeignKey(Quote, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=20, choices=STATUS, default='pending')
    deposit_paid = models.BooleanField(default=False)
    
    menu_approved = models.BooleanField(default=False)
    rental_approved = models.BooleanField(default=False)
    contract_signed = models.BooleanField(default=False)

    def __str__(self):
        return f"Booking {self.id}"
    
    
# Items Selected in Booking
from services.models import MenuItem, RentalItem

class BookingMenuItem(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

class BookingRentalItem(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    rental_item = models.ForeignKey(RentalItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    

from django.db import models

class EventTimeline(models.Model):
    booking = models.ForeignKey("Booking", on_delete=models.CASCADE, related_name="timeline")
    title = models.CharField(max_length=200)
    time = models.TimeField()
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['time']  # Automatically order events by time

    def __str__(self):
        return f"{self.time} - {self.title}"
    
    
# bookings/models.py
class ChatMessage(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    
   
class Guest(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='guests')
    name = models.CharField(max_length=100)
    meal_choice = models.CharField(max_length=100, blank=True)