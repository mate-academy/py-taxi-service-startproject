from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Manufacturer, Driver, Car

@admin.register(Driver)
class DriverAdmin(UserAdmin):
    model = Driver
    list_display = ("username", "first_name", "last_name", "email", "license_number")
    fieldsets = UserAdmin.fieldsets + (
        (None, {"fields": ("license_number",)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
        (
            "Additional info",
            {
                "fields": ("first_name", "last_name", "license_number"),
            },
        ),
        )
    )


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    search_fields = ("model",)
    list_filter = ("manufacturer",)


admin.site.register(Manufacturer)