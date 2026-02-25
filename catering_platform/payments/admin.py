from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Invoice, Payment

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('booking', 'amount', 'paid', 'issued_date')
    list_filter = ('paid',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('booking', 'amount', 'method', 'paid_at')
    list_filter = ('method',)