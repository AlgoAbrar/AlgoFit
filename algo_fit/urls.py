from django.contrib import admin
from django.urls import path, include
from debug_toolbar.toolbar import debug_toolbar_urls
from .views import api_root_view
from django.conf.urls.static import static
from django.conf import settings
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="AlgoFit- Algorithm of Fitness",
        default_version='v1',
        description="API Documentation for AlgoFit Project",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="saiyedulabrar.dev@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('users.urls')),
    path('api/membership/', include('memberships.urls')),
    path('api/fitness/', include('classes.urls')),
    path('api/feedback/', include('feedback.urls')),
    path('api/attendance/', include('attendance.urls')),
    path('api/payment/', include('payments.urls')),
    path('api/reports/', include('reports.urls')),

    # Swagger URLs
    path('', api_root_view),
    path('swagger/', schema_view.with_ui('swagger',cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc',cache_timeout=0), name='schema-redoc'),
] + debug_toolbar_urls()

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)