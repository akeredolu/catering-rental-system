# bookings/forms.py
from django import forms

class BookingStep1Form(forms.Form):
    name = forms.CharField(max_length=100)
    guest_count = forms.IntegerField(min_value=1)
    event_date = forms.DateField()
    
    
# bookings/forms.py
from django import forms
from .models import EventTimeline

class EventTimelineForm(forms.ModelForm):
    class Meta:
        model = EventTimeline
        fields = ['title', 'time', 'notes']