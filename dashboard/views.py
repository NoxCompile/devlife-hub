from django.shortcuts import render
from django.db.models import Sum
from .models import ComandoCheatSheet, SesionEstudio

def home_view(request):
    """
    Obtiene métricas y registros dinámicos para el panel principal.
    """
    comandos = ComandoCheatSheet.objects.all().order_by('-fecha_creacion')
    sesiones = SesionEstudio.objects.all().order_by('-fecha')
    
    # Agregación: Calcula la suma total de 'duracion_horas'
    total_horas_dict = sesiones.aggregate(total=Sum('duracion_horas'))
    total_horas = total_horas_dict['total'] or 0.0

    contexto = {
        'comandos': comandos,
        'total_comandos': comandos.count(),
        'sesiones': sesiones[:5],  # Últimas 5 sesiones
        'total_horas': round(total_horas, 2),
    }

    return render(request, 'dashboard/index.html', contexto)