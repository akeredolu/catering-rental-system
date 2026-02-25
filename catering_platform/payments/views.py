from django.shortcuts import render

# Create your views here.
import uuid
from django.shortcuts import redirect, get_object_or_404
from .paystack import initialize_payment
from bookings.models import Booking

def pay_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    reference = str(uuid.uuid4())

    payment = initialize_payment(
        request.user.email,
        booking.quote.total_amount,
        reference
    )

    return redirect(payment['data']['authorization_url'])


from django.http import HttpResponse
from .verify import verify_payment
from .models import Payment
from bookings.models import Booking

def payment_callback(request):
    reference = request.GET.get('reference')
    data = verify_payment(reference)

    if data['data']['status'] == 'success':
        booking = Booking.objects.get(id=data['data']['metadata']['booking_id'])

        Payment.objects.create(
            booking=booking,
            amount=data['data']['amount'] / 100,
            method="card",
            transaction_ref=reference
        )

        booking.status = "confirmed"
        booking.deposit_paid = True
        booking.save()



def bank_transfer(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    if request.method == "POST":
        form = BankTransferForm(request.POST, request.FILES)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.booking = booking
            payment.method = "bank"
            payment.save()
            return redirect("success")

    else:
        form = BankTransferForm()

    return render(request, "payments/bank_transfer.html", {"form": form})

# payments/views.py

from django.http import FileResponse
from .utils import generate_invoice_pdf

def download_invoice(request, invoice_id):
    invoice = Invoice.objects.get(id=invoice_id)
    file_path = generate_invoice_pdf(invoice)
    return FileResponse(open(file_path, "rb"), as_attachment=True)


# payments/views.py

def finance_dashboard(request):
    data = financial_summary()
    return render(request, "payments/dashboard.html", data)


# payments/views.py

from django.http import HttpResponse
from .utils import generate_invoice_pdf


def download_invoice(request, invoice_id):
    invoice = Invoice.objects.get(id=invoice_id)
    pdf = generate_invoice_pdf(invoice)

    response = HttpResponse(pdf.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="invoice_{invoice.id}.pdf"'
    return response