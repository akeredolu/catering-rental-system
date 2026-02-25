from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import InventoryLog, MaintenanceRecord

@admin.register(InventoryLog)
class InventoryLogAdmin(admin.ModelAdmin):
    list_display = ('rental_item', 'quantity_available', 'date')
    list_filter = ('date',)


@admin.register(MaintenanceRecord)
class MaintenanceAdmin(admin.ModelAdmin):
    list_display = ('rental_item', 'resolved', 'reported_at')
    list_filter = ('resolved',)