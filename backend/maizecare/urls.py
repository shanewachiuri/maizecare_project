# Phase One: Project Level URLs

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core_api.urls')),
    path('api/auth/', include('djoser.urls')), # Basic User Auth
    path('api/auth/', include('djoser.urls.authtoken')), # Token Auth (for frontend)
    # MFA/TotP implementation will be added here in a subsequent step
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)