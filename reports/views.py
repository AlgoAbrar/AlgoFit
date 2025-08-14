from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from memberships.models import MembershipPlan, Subscription
from classes.models import Attendance, FitnessClass
from feedback.models import Feedback
from django.db.models import Count, Avg

class IsAdmin(permissions.BasePermission):
    """Only admin users can access"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'


class ReportsView(APIView):
    """
    Admin Reports & Analytics

    get_membership_report:
    Returns total subscriptions per membership plan.

    get_attendance_report:
    Returns attendance counts per class.

    get_feedback_report:
    Returns average rating per fitness class.
    """
    permission_classes = [IsAdmin]

    def get(self, request, report_type):
        if report_type == 'membership':
            data = Subscription.objects.values('plan__name').annotate(total_subscriptions=Count('id'))
            return Response(data)

        elif report_type == 'attendance':
            data = Attendance.objects.values('fitness_class__name').annotate(total_attendance=Count('id'))
            return Response(data)

        elif report_type == 'feedback':
            data = Feedback.objects.values('fitness_class__name').annotate(avg_rating=Avg('rating'))
            return Response(data)

        else:
            return Response({'error': 'Invalid report type. Choose membership, attendance, or feedback.'}, status=400)
