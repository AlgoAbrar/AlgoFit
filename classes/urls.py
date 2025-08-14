from rest_framework import routers
from django.urls import path, include
from .views import FitnessClassViewSet, ClassBookingViewSet, AttendanceViewSet

router = routers.DefaultRouter()
router.register('classes', FitnessClassViewSet, basename='fitnessclass')
router.register('bookings', ClassBookingViewSet, basename='classbooking')
router.register('attendance', AttendanceViewSet, basename='attendance')

urlpatterns = [
    path('', include(router.urls)),
]
