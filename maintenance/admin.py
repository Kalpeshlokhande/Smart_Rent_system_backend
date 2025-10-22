from django.contrib import admin
from .models import MaintenanceRequest

@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(admin.ModelAdmin):
    list_display = ('title', 'tenant', 'property', 'status')
    list_filter = ('status',)
    search_fields = ('title', 'tenant__username', 'property__title')