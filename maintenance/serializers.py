from rest_framework import serializers
from .models import MaintenanceRequest


class MaintenanceRequestSerializer(serializers.ModelSerializer):
    tenant_name = serializers.CharField(source='tenant.username', read_only=True)
    property_title = serializers.CharField(source='property.title', read_only=True)

    class Meta:
        model = MaintenanceRequest
        fields = ('id', 'tenant', 'property', 'title', 'description', 'status', 
                 'tenant_name', 'property_title')
        read_only_fields = ('id', 'tenant')

    def create(self, validated_data):
        validated_data['tenant'] = self.context['request'].user
        return super().create(validated_data)


class MaintenanceRequestUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = MaintenanceRequest
        fields = ('status',)

        
