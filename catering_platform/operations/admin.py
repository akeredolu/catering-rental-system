from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Staff, StaffAssignment

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'phone')
    search_fields = ('name', 'role')


@admin.register(StaffAssignment)
class StaffAssignmentAdmin(admin.ModelAdmin):
    list_display = ('event', 'staff')
    list_filter = ('staff',)