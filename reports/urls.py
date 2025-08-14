from django.urls import path
from .views import ReportsView

urlpatterns = [
    path('<str:report_type>/', ReportsView.as_view(), name='reports'),
]
