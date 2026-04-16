from django.urls import path
from .views import (HomeView, ProyectoCreateView, ProyectoDetailView, 
                    TareaCreateView, ProyectoUpdateView, ProyectoDeleteView,
                    RegistroUsuarioView, TareaUpdateView, TareaDeleteView) # <--- Importa las nuevas

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('proyecto/nuevo/', ProyectoCreateView.as_view(), name='proyecto_crear'),
    path('proyecto/<int:pk>/', ProyectoDetailView.as_view(), name='proyecto_detalle'),
    path('proyecto/<int:proyecto_id>/tarea/nueva/', TareaCreateView.as_view(), name='tarea_crear'),
    path('proyecto/<int:pk>/editar/', ProyectoUpdateView.as_view(), name='proyecto_editar'),
    path('proyecto/<int:pk>/eliminar/', ProyectoDeleteView.as_view(), name='proyecto_eliminar'),
    path('registro/', RegistroUsuarioView.as_view(), name='registro'),
    
    # NUEVAS RUTAS para Editar y Eliminar Tareas
    path('tarea/<int:pk>/editar/', TareaUpdateView.as_view(), name='tarea_editar'),
    path('tarea/<int:pk>/eliminar/', TareaDeleteView.as_view(), name='tarea_eliminar'),
]