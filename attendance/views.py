from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from classes.models import Attendance, FitnessClass
from classes.serializers import AttendanceSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class IsAdmin(permissions.BasePermission):
    """Only admin users can access"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'


class AttendanceViewSet(viewsets.ReadOnlyModelViewSet):
    """
    list:
    List attendance records for the authenticated user (member) or all records (admin).

    retrieve:
    Retrieve a specific attendance record.

    member_attendance:
    Get attendance history for a specific member (admin only).
    """
    serializer_class = AttendanceSerializer
    queryset = Attendance.objects.all()

    def get_permissions(self):
        if self.action in ['member_attendance', 'list']:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [IsAdmin]
        return [p() for p in permission_classes]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'member':
            return Attendance.objects.filter(member=user)
        elif user.role == 'staff':
            # trainers see attendance of their classes
            return Attendance.objects.filter(fitness_class__instructor=user)
        return Attendance.objects.all()  # admin sees all

    @action(detail=True, methods=['get'], url_path='member-history')
    def member_attendance(self, request, pk=None):
        """Admin: Get attendance history for a specific member"""
        try:
            member = User.objects.get(pk=pk, role='member')
        except User.DoesNotExist:
            return Response({"error": "Member not found"}, status=404)
        records = Attendance.objects.filter(member=member)
        serializer = self.get_serializer(records, many=True)
        return Response(serializer.data)
