from rest_framework import routers
from django.urls import path, include
from .views import PaymentViewSet

router = routers.DefaultRouter()
router.register('payments', PaymentViewSet, basename='payment')

urlpatterns = [
    path('', include(router.urls)),
]
