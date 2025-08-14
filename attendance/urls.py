from rest_framework import routers
from django.urls import path, include
from .views import AttendanceViewSet

router = routers.DefaultRouter()
router.register('attendance', AttendanceViewSet, basename='attendance')

urlpatterns = [
    path('', include(router.urls)),
]
