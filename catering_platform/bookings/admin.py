from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Event, Quote, Booking, BookingMenuItem, BookingRentalItem

class BookingMenuInline(admin.TabularInline):
    model = BookingMenuItem
    extra = 0

class BookingRentalInline(admin.TabularInline):
    model = BookingRentalItem
    extra = 0


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'event_date', 'guest_count', 'location')
    list_filter = ('event_type', 'event_date')
    search_fields = ('location',)


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'event', 'approved', 'valid_until')
    list_filter = ('approved',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'event', 'status', 'deposit_paid')
    list_filter = ('status',)
    inlines = [BookingMenuInline, BookingRentalInline]