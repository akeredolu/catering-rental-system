from django.shortcuts import render
from django.http import JsonResponse
from .forms import BookingStep1Form
from .models import Booking
from services.models import MenuItem, RentalItem
from .utils import calculate_quote
from django.contrib.auth.decorators import login_required

# -------------------------------
# Step 1: Event Details & Booking Form
# -------------------------------
def booking_step1(request):
    if request.method == "POST":
        form = BookingStep1Form(request.POST)
        if form.is_valid():
            request.session['booking_step1'] = form.cleaned_data
            return booking_step2(request)  # automatically go to step 2
    else:
        form = BookingStep1Form()

    return render(request, "bookings/step1.html", {"form": form})

# -------------------------------
# Real-Time Date Availability (HTMX)
# -------------------------------
def check_date(request):
    event_date = request.GET.get("event_date")
    available = True
    if event_date:
        available = not Booking.objects.filter(event_date=event_date).exists()

    return render(request, "bookings/partials/date_status.html", {"available": available})

# -------------------------------
# Step 2: Select Menu Items
# -------------------------------
def booking_step2(request):
    items = MenuItem.objects.filter(is_available=True)
    return render(request, "bookings/step2.html", {"items": items})

# -------------------------------
# Step 3: Select Rentals
# -------------------------------
def booking_step3(request):
    rentals = RentalItem.objects.all()
    return render(request, "bookings/step3.html", {"rentals": rentals})

# -------------------------------
# Step 4: Quote Summary
# -------------------------------
def booking_summary(request):
    step1 = request.session.get("booking_step1", {})
    menu_ids = request.session.get("menu_items", [])
    rental_ids = request.session.get("rental_items", [])
    guest_count = step1.get("guest_count", 1)

    total = calculate_quote(menu_ids, rental_ids, guest_count)
    return render(request, "bookings/summary.html", {"total": total})


#Generate Involce
from payments.utils import create_invoice

def confirm_booking(request, booking_id):
    booking = Booking.objects.get(id=booking_id)

    # example amount
    amount = booking.total_price

    # create invoice
    invoice = create_invoice(booking, amount)

    return redirect("invoice_detail", invoice_id=invoice.id)


@login_required
def approve_menu(request, booking_id):
    if request.method == "POST":
        booking = get_object_or_404(
            Booking,
            id=booking_id,
            event__customer=request.user
        )
        booking.menu_approved = True
        booking.save()

    return redirect("booking_detail", booking_id=booking_id)



# bookings/views.py
from django.shortcuts import render, get_object_or_404
from .models import Booking

def booking_detail(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    timeline = booking.timeline.all()  # fetch timeline events
    return render(request, "bookings/booking_detail.html", {"booking": booking, "timeline": timeline})


# bookings/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Booking, ChatMessage
from django.contrib.auth.decorators import login_required

@login_required
def chat_view(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    if request.method == "POST":
        message = request.POST.get("message")
        if message:
            ChatMessage.objects.create(booking=booking, sender=request.user, message=message)
        return redirect('chat', booking_id=booking.id)

    messages = booking.messages.all()
    return render(request, "bookings/chat.html", {"booking": booking, "messages": messages})


# bookings/views.py
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from .models import Booking

@login_required
def download_timeline(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    timeline = booking.timeline.all()

    # Render HTML template to string
    html = render_to_string('bookings/timeline_pdf.html', {
        'booking': booking,
        'timeline': timeline
    })

    # Create PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="timeline_{booking.id}.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('We had some errors generating the PDF <pre>' + html + '</pre>')
    return response
