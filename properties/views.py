from rest_framework import generics, filters, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Property
from .serializers import PropertySerializer, PropertyListSerializer


class PropertyListCreateView(generics.ListCreateAPIView):
    queryset = Property.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_available']
    search_fields = ['title', 'location']
    ordering_fields = ['rent']
    ordering = ['-id']

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PropertyListSerializer
        return PropertySerializer

    def get_queryset(self):
        # Owners can see all properties, tenants can only see available ones
        if self.request.user.role == 'owner':
            return Property.objects.all()
        return Property.objects.filter(is_available=True)


class PropertyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Owners can see all properties, tenants can only see available ones
        if self.request.user.role == 'owner':
            return Property.objects.all()
        return Property.objects.filter(is_available=True)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_properties(request):
    if request.user.role != 'owner':
        return Response({'error': 'Only owners can view their properties'}, 
                       status=status.HTTP_403_FORBIDDEN)
    
    properties = Property.objects.filter(owner=request.user)
    serializer = PropertySerializer(properties, many=True)
    return Response(serializer.data)

