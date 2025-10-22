from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    tenant_name = serializers.CharField(source='booking.tenant.username', read_only=True)
    property_title = serializers.CharField(source='booking.property.title', read_only=True)

    class Meta:
        model = Payment
        fields = ('id', 'booking', 'amount', 'date', 'status', 'tenant_name', 'property_title')
        read_only_fields = ('id', 'date')

    def create(self, validated_data):
        return super().create(validated_data)


class PaymentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ('status',)
