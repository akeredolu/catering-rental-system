from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from bookings.models import Booking
from accounts.decorators import customer_required

@customer_required
def dashboard(request):
    bookings = Booking.objects.filter(event__customer=request.user)

    return render(request, "portal/dashboard.html", {
        "bookings": bookings
    })
    
    
from django.shortcuts import get_object_or_404
from payments.models import Invoice, Payment

@customer_required
def booking_detail(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, event__customer=request.user)
    invoices = Invoice.objects.filter(booking=booking)
    payments = Payment.objects.filter(booking=booking)

    return render(request, "portal/booking_detail.html", {
        "booking": booking,
        "invoices": invoices,
        "payments": payments
    })