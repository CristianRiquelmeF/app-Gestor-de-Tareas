from django.contrib import admin
from .models import Proyecto, Tarea

# Personalizamos cómo se ve 'Proyecto' en el panel de administración
@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'usuario', 'fecha_creacion') # Columnas a mostrar
    search_fields = ('nombre', 'usuario__username')        # Barra de búsqueda
    list_filter = ('fecha_creacion',)                      # Filtro lateral

# Personalizamos cómo se ve 'Tarea' en el panel de administración
@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'proyecto', 'estado', 'fecha_limite') 
    search_fields = ('titulo', 'proyecto__nombre')
    list_filter = ('estado', 'fecha_creacion')