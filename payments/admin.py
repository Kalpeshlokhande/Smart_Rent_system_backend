from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('booking', 'amount', 'status', 'date')
    list_filter = ('status', 'date')
    search_fields = ('booking__tenant__username', 'booking__property__title')