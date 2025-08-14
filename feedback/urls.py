from rest_framework import routers
from django.urls import path, include
from .views import FeedbackViewSet

router = routers.DefaultRouter()
router.register('feedbacks', FeedbackViewSet, basename='feedback')

urlpatterns = [
    path('', include(router.urls)),
]
