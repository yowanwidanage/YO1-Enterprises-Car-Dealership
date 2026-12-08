
from django.contrib import admin
from .models import Car, CarImage, Enquiry, TestDrive


# Additional car images inside the Car administration page
class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 3


# Custom action: Mark selected cars as sold
@admin.action(description='Mark selected cars as SOLD')
def mark_cars_as_sold(modeladmin, request, queryset):
    queryset.update(is_sold=True)


# Custom action: Mark selected cars as available
@admin.action(description='Mark selected cars as AVAILABLE')
def mark_cars_as_available(modeladmin, request, queryset):
    queryset.update(is_sold=False)


# Car Management
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):

    list_display = (
        'make',
        'model',
        'category',
        'year',
        'price',
        'is_sold',
        'date_added',
    )

    list_filter = (
        'make',
        'category',
        'year',
        'is_sold',
    )

    search_fields = (
        'make',
        'model',
        'description',
    )

    list_editable = (
        'is_sold',
    )

    ordering = (
        '-date_added',
    )

    inlines = [
        CarImageInline,
    ]

    actions = [
        mark_cars_as_sold,
        mark_cars_as_available,
    ]

    list_per_page = 20


# Customer Enquiry Management
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'subject',
        'date_sent',
    )

    search_fields = (
        'name',
        'email',
        'subject',
    )

    ordering = (
        '-date_sent',
    )

    list_per_page = 20


# Test Drive Booking Management
@admin.register(TestDrive)
class TestDriveAdmin(admin.ModelAdmin):

    list_display = (
        'customer_name',
        'car',
        'booking_date',
        'phone',
        'email',
    )

    list_filter = (
        'booking_date',
        'car',
    )

    search_fields = (
        'customer_name',
        'email',
        'phone',
        'car__make',
        'car__model',
    )

    ordering = (
        'booking_date',
    )

    list_per_page = 20
