from rest_framework import generics, status
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import MaintenanceRequest
from .serializers import MaintenanceRequestSerializer, MaintenanceRequestUpdateSerializer


class MaintenanceRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = MaintenanceRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'tenant':
            return MaintenanceRequest.objects.filter(tenant=self.request.user)
        elif self.request.user.role == 'owner':
            return MaintenanceRequest.objects.filter(property__owner=self.request.user)
        return MaintenanceRequest.objects.none()


class MaintenanceRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MaintenanceRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'tenant':
            return MaintenanceRequest.objects.filter(tenant=self.request.user)
        elif self.request.user.role == 'owner':
            return MaintenanceRequest.objects.filter(property__owner=self.request.user)
        return MaintenanceRequest.objects.none()

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return MaintenanceRequestUpdateSerializer
        return MaintenanceRequestSerializer


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_maintenance_status(request, maintenance_id):
    try:
        maintenance = MaintenanceRequest.objects.get(id=maintenance_id, property__owner=request.user)
    except MaintenanceRequest.DoesNotExist:
        return Response({'error': 'Maintenance request not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.user.role != 'owner':
        return Response({'error': 'Only owners can update maintenance status'}, 
                       status=status.HTTP_403_FORBIDDEN)

    serializer = MaintenanceRequestUpdateSerializer(maintenance, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)