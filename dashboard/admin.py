from django.contrib import admin
from .models import ComandoCheatSheet

@admin.register(ComandoCheatSheet)
class ComandoCheatSheetAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'fecha_creacion')
    list_filter = ('categoria',)
    search_fields = ('titulo', 'comando', 'explicacion')