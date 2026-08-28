from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Delegamos la raíz directamente a las URLs de la app dashboard
    path('', include('dashboard.urls')),
]