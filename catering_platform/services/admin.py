from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import MenuCategory, MenuItem, RentalCategory, RentalItem
from django.utils.html import format_html

@admin.register(MenuCategory)
class MenuCategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price_per_person', 'is_available', 'preview')
    list_filter = ('category', 'is_available')
    search_fields = ('name',)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" />', obj.image.url)
        return ""
    preview.short_description = "Image"


@admin.register(RentalCategory)
class RentalCategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(RentalItem)
class RentalItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'quantity_total', 'price', 'preview')
    list_filter = ('category',)
    search_fields = ('name',)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" />', obj.image.url)
        return ""