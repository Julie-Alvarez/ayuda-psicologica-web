from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('usuarios.urls')),
    path('api/citas/', include('citas.urls')),
    path('api/psicologos/', include('psicologos.urls')),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]