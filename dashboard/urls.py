from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('sesiones/nueva/', views.crear_sesion_view, name='crear_sesion'),
]