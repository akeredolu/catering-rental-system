from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("username", "email", "role_display", "is_staff", "is_superuser")
    list_filter = ("is_customer", "is_staff_member", "is_manager", "is_staff", "is_superuser")
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("username",)

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Personal Info", {"fields": ("first_name", "last_name", "email")}),
        ("Roles & Permissions", {"fields": ("is_customer", "is_staff_member", "is_manager", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important Dates", {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "email", "password1", "password2", "is_customer", "is_staff_member", "is_manager"),
        }),
    )

    filter_horizontal = ("groups", "user_permissions")

    # Display roles neatly in list view
    def role_display(self, obj):
        roles = []
        if obj.is_customer:
            roles.append("Customer")
        if obj.is_staff_member:
            roles.append("Staff")
        if obj.is_manager:
            roles.append("Manager")
        return ", ".join(roles) if roles else "None"
    role_display.short_description = "Roles"

    # Only managers can delete users
    def has_delete_permission(self, request, obj=None):
        return getattr(request.user, "is_manager", False)

    # Optional: Only managers can change roles
    def get_readonly_fields(self, request, obj=None):
        if not getattr(request.user, "is_manager", False):
            return ("is_customer", "is_staff_member", "is_manager", "is_superuser", "is_staff", "groups", "user_permissions")
        return ()