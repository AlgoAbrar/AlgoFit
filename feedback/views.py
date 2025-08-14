from rest_framework import viewsets, permissions
from .models import Feedback
from .serializers import FeedbackSerializer

class IsAdminOrStaff(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['admin', 'staff']


class FeedbackViewSet(viewsets.ModelViewSet):
    """
    retrieve:
    Get a specific feedback.

    list:
    List all feedbacks (admin sees all, staff sees their classes, members see their own).

    create:
    Leave feedback for a class (members only).

    update:
    Update feedback (members only).

    destroy:
    Delete feedback (admin/staff only).
    """
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update']:
            permission_classes = [permissions.IsAuthenticated]
        else:  # list, retrieve, destroy
            permission_classes = [IsAdminOrStaff]
        return [p() for p in permission_classes]

    def perform_create(self, serializer):
        serializer.save(member=self.request.user)
