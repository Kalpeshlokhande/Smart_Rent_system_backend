from rest_framework import serializers
from .models import Property


class PropertySerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Property
        fields = ('id', 'title', 'description', 'rent', 'location', 'image', 
                 'is_available', 'owner', 'owner_name')
        read_only_fields = ('id', 'owner')

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)


class PropertyListSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Property
        fields = ('id', 'title', 'rent', 'location', 'image', 'is_available', 'owner_name')
