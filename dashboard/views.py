from django.shortcuts import render
from .models import ComandoCheatSheet

def home_view(request):
    """
    Obtiene los comandos guardados desde la base de datos
    y los inyecta en el contexto de la plantilla.
    """
    # Consulta al ORM: SELECT * FROM dashboard_comandocheatsheet ORDER BY fecha_creacion DESC
    comandos = ComandoCheatSheet.objects.all().order_by('-fecha_creacion')
    total_comandos = comandos.count()

    contexto = {
        'comandos': comandos,
        'total_comandos': total_comandos,
    }

    return render(request, 'dashboard/index.html', contexto)