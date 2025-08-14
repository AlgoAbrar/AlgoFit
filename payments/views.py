from rest_framework import viewsets, permissions
from .models import Payment
from .serializers import PaymentSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils.crypto import get_random_string

class IsAdminOrStaff(permissions.BasePermission):
    """Admin or Staff only"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['admin', 'staff']

class PaymentViewSet(viewsets.ModelViewSet):
    """
    list:
    List payments (members see own, staff/admin see all relevant).

    retrieve:
    Get a specific payment.

    create:
    Make a payment for a subscription (members only).
    """
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

    def get_permissions(self):
        if self.action == 'create':
            permission_classes = [permissions.IsAuthenticated]  # members
        else:
            permission_classes = [IsAdminOrStaff]
        return [p() for p in permission_classes]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'member':
            return Payment.objects.filter(member=user)
        elif user.role == 'staff':
            # trainers see payments of their class members
            return Payment.objects.all()
        return Payment.objects.all()  # admin

    def perform_create(self, serializer):
        """Simulate payment transaction"""
        transaction_id = get_random_string(12)
        serializer.save(member=self.request.user, status='completed', transaction_id=transaction_id)
