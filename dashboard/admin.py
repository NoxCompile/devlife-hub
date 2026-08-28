from django.contrib import admin
from .models import ComandoCheatSheet, SesionEstudio

@admin.register(ComandoCheatSheet)
class ComandoCheatSheetAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'fecha_creacion')
    list_filter = ('categoria',)
    search_fields = ('titulo', 'comando', 'explicacion')

@admin.register(SesionEstudio)
class SesionEstudioAdmin(admin.ModelAdmin):
    list_display = ('ramo', 'fecha', 'duracion_horas', 'tema_tratado')
    list_filter = ('ramo', 'fecha')
    search_fields = ('tema_tratado', 'notas')