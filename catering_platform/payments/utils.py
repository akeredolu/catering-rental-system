from .models import Invoice

def create_invoice(booking, amount):
    return Invoice.objects.create(
        booking=booking,
        amount=amount
    )

from django.core.mail import send_mail
from .models import Invoice


def create_invoice(booking, amount):
    return Invoice.objects.create(
        booking=booking,
        amount=amount
    )


def send_receipt(email):
    send_mail(
        "Payment Confirmation",
        "Your payment has been received.",
        "noreply@catering.com",
        [email],
    )
    
    
# payments/utils.py

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.platypus import Table

def generate_invoice_pdf(invoice):
    file_path = f"media/invoices/invoice_{invoice.id}.pdf"
    doc = SimpleDocTemplate(file_path)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph(f"Invoice #{invoice.id}", styles["Title"]))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(f"Amount: ₦{invoice.amount}", styles["Normal"]))
    elements.append(Paragraph(f"Amount Paid: ₦{invoice.amount_paid}", styles["Normal"]))

    doc.build(elements)
    return file_path



# payments/utils.py

from django.db.models import Sum

def financial_summary():
    total_revenue = Invoice.objects.filter(is_paid=True).aggregate(
        total=Sum("amount_paid")
    )["total"]

    outstanding = Invoice.objects.filter(is_paid=False).aggregate(
        total=Sum("amount")
    )["total"]

    return {
        "total_revenue": total_revenue or 0,
        "outstanding_balance": outstanding or 0
    }
    
    
# payments/utils.py

from django.template.loader import get_template
from xhtml2pdf import pisa
from io import BytesIO


def generate_invoice_pdf(invoice):
    template = get_template("payments/invoice.html")
    html = template.render({"invoice": invoice})

    result = BytesIO()
    pisa.CreatePDF(html, dest=result)

    return result


from twilio.rest import Client

def send_whatsapp_message(to, body):
    client = Client(account_sid, auth_token)
    client.messages.create(
        body=body,
        from_='whatsapp:+14155238886',
        to=f'whatsapp:{to}'
    )