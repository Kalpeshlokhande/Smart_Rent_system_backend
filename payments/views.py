from rest_framework import generics, status
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Payment
from .serializers import PaymentSerializer, PaymentUpdateSerializer


class PaymentListCreateView(generics.ListCreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'tenant':
            return Payment.objects.filter(booking__tenant=self.request.user)
        elif self.request.user.role == 'owner':
            return Payment.objects.filter(booking__property__owner=self.request.user)
        return Payment.objects.none()


class PaymentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'tenant':
            return Payment.objects.filter(booking__tenant=self.request.user)
        elif self.request.user.role == 'owner':
            return Payment.objects.filter(booking__property__owner=self.request.user)
        return Payment.objects.none()

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return PaymentUpdateSerializer
        return PaymentSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_payment(request):
    if request.user.role != 'tenant':
        return Response({'error': 'Only tenants can create payments'}, 
                       status=status.HTTP_403_FORBIDDEN)
    
    serializer = PaymentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)