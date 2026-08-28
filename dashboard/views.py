from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import ComandoCheatSheet, SesionEstudio
from .forms import SesionEstudioForm

def home_view(request):
    comandos = ComandoCheatSheet.objects.all().order_by('-fecha_creacion')
    sesiones = SesionEstudio.objects.all().order_by('-fecha')
    
    total_horas_dict = sesiones.aggregate(total=Sum('duracion_horas'))
    total_horas = total_horas_dict['total'] or 0.0

    contexto = {
        'comandos': comandos,
        'total_comandos': comandos.count(),
        'sesiones': sesiones[:5],
        'total_horas': round(total_horas, 2),
    }
    return render(request, 'dashboard/index.html', contexto)

def crear_sesion_view(request):
    """
    Controla el ciclo GET (mostrar formulario) y POST (procesar y guardar).
    """
    if request.method == 'POST':
        form = SesionEstudioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard:home')
    else:
        form = SesionEstudioForm()

    return render(request, 'dashboard/crear_sesion.html', {'form': form})