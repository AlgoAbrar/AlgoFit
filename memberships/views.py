from rest_framework import viewsets, permissions
from .models import MembershipPlan, Subscription
from .serializers import MembershipPlanSerializer, SubscriptionSerializer
from datetime import timedelta, date


class IsAdminOrStaff(permissions.BasePermission):
    """Custom permission for admin or staff only"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['admin', 'staff']


class MembershipPlanViewSet(viewsets.ModelViewSet):
    """
    retrieve:
    Get a specific membership plan.

    list:
    List all membership plans.

    create:
    Create a new membership plan (admin/staff only).

    update:
    Update a membership plan (admin/staff only).

    partial_update:
    Partially update a membership plan (admin/staff only).

    destroy:
    Delete a membership plan (admin/staff only).
    """ 
    queryset = MembershipPlan.objects.all()
    serializer_class = MembershipPlanSerializer
    permission_classes = [IsAdminOrStaff]


class SubscriptionViewSet(viewsets.ModelViewSet):
    """
    retrieve:
    Get a specific subscription.

    list:
    List all subscriptions for authenticated user.

    create:
    Subscribe to a membership plan.

    update:
    Update subscription details (not usually needed).

    destroy:
    Cancel a subscription.
    """
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        plan = serializer.validated_data['plan']
        end_date = date.today() + timedelta(days=plan.duration_days)
        serializer.save(user=self.request.user, end_date=end_date)
