from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'property', 'start_date', 'end_date', 'status')
    list_filter = ('status', 'start_date')
    search_fields = ('tenant__username', 'property__title')