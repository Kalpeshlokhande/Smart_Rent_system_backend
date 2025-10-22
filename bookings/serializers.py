from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    tenant_name = serializers.CharField(source='tenant.username', read_only=True)
    property_title = serializers.CharField(source='property.title', read_only=True)

    class Meta:
        model = Booking
        fields = ('id', 'property', 'tenant', 'start_date', 'end_date', 'status', 
                 'tenant_name', 'property_title')
        read_only_fields = ('id', 'tenant')

    def create(self, validated_data):
        validated_data['tenant'] = self.context['request'].user
        return super().create(validated_data)


class BookingUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ('status',)
