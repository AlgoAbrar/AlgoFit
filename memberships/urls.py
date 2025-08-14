from rest_framework import routers
from django.urls import path, include
from .views import MembershipPlanViewSet, SubscriptionViewSet

router = routers.DefaultRouter()
router.register('plans', MembershipPlanViewSet, basename='plan')
router.register('subscriptions', SubscriptionViewSet, basename='subscription')

urlpatterns = [
    path('', include(router.urls)),
]
