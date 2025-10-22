from rest_framework import generics, status
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Booking
from .serializers import BookingSerializer, BookingUpdateSerializer


class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'tenant':
            return Booking.objects.filter(tenant=self.request.user)
        elif self.request.user.role == 'owner':
            return Booking.objects.filter(property__owner=self.request.user)
        return Booking.objects.none()


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'tenant':
            return Booking.objects.filter(tenant=self.request.user)
        elif self.request.user.role == 'owner':
            return Booking.objects.filter(property__owner=self.request.user)
        return Booking.objects.none()

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BookingUpdateSerializer
        return BookingSerializer


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def approve_booking(request, booking_id):
    try:
        booking = Booking.objects.get(id=booking_id, property__owner=request.user)
    except Booking.DoesNotExist:
        return Response({'error': 'Booking not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.user.role != 'owner':
        return Response({'error': 'Only owners can approve bookings'}, 
                       status=status.HTTP_403_FORBIDDEN)

    serializer = BookingUpdateSerializer(booking, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)