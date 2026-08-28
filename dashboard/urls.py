from django.urls import path
from . import views

# Espacio de nombres (namespace) de la aplicación para evitar colisiones de rutas
app_name = 'dashboard'

urlpatterns = [
    path('', views.home_view, name='home'),
]