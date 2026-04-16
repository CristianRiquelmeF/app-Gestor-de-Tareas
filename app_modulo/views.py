from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Proyecto, Tarea 




# 1. Vista de la página principal (Lista de Proyectos)
class HomeView(LoginRequiredMixin, ListView):
    model = Proyecto
    template_name = 'home.html'
    context_object_name = 'proyectos'

    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user).order_by('-fecha_creacion')

# 2. Vista para crear un Proyecto
class ProyectoCreateView(LoginRequiredMixin, CreateView):
    model = Proyecto
    template_name = 'proyecto_form.html'
    fields = ['nombre', 'descripcion'] # Solo pedimos estos campos al usuario
    success_url = reverse_lazy('home') # Si se crea bien, lo enviamos al inicio

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)
    
    # 3. Vista para ver el detalle de un proyecto y sus tareas
class ProyectoDetailView(LoginRequiredMixin, DetailView):
    model = Proyecto
    template_name = 'proyecto_detail.html'
    context_object_name = 'proyecto'

    # Seguridad: Asegurarnos de que el usuario solo pueda ver SUS propios proyectos
    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)

    # Pasamos las tareas relacionadas a este proyecto al HTML
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # 'tareas' es el related_name que pusimos en el modelo
        context['tareas'] = self.object.tareas.all() 
        return context
    
    
    # 4. Vista para crear una Tarea dentro de un proyecto
class TareaCreateView(LoginRequiredMixin, CreateView):
    model = Tarea
    template_name = 'tarea_form.html'
    # No incluimos 'proyecto' aquí porque lo asignaremos automáticamente por detrás
    fields = ['titulo', 'descripcion', 'estado', 'fecha_limite'] 

    def form_valid(self, form):
        # Obtenemos el ID del proyecto desde la URL
        proyecto_id = self.kwargs['proyecto_id']
        # Buscamos el proyecto (y por seguridad, verificamos que sea del usuario actual)
        proyecto = get_object_or_404(Proyecto, id=proyecto_id, usuario=self.request.user)
        # Le asignamos ese proyecto a la nueva tarea
        form.instance.proyecto = proyecto
        return super().form_valid(form)

    def get_success_url(self):
        # Si se guarda bien, lo devolvemos a la pantalla de detalles de ese proyecto
        return reverse_lazy('proyecto_detalle', kwargs={'pk': self.kwargs['proyecto_id']})
    
    # 5. Vista para Editar un Proyecto
class ProyectoUpdateView(LoginRequiredMixin, UpdateView):
    model = Proyecto
    template_name = 'proyecto_form.html' # ¡Reciclamos el html que ya existe!
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('home')

    # Seguridad: Evita que alguien edite un proyecto que no es suyo
    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)

# 6.  Vista para Eliminar un Proyecto
class ProyectoDeleteView(LoginRequiredMixin, DeleteView):
    model = Proyecto
    template_name = 'proyecto_confirm_delete.html' # Pantalla de confirmación
    success_url = reverse_lazy('home')

    # Seguridad: Evita que alguien elimine un proyecto que no es suyo
    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)
    
    # 7. Vista para el Registro de Usuarios Nuevos
class RegistroUsuarioView(CreateView):
    template_name = 'registration/registro.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('home')

    # Esta función hace que, al registrarse correctamente, el usuario inicie sesión de inmediato
    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object) # Inicia sesión automáticamente
        return response
    
    # 8. Vista para Editar una Tarea
class TareaUpdateView(LoginRequiredMixin, UpdateView):
    model = Tarea
    template_name = 'tarea_form.html' # Reciclamos el formulario de tarea
    fields = ['titulo', 'descripcion', 'estado', 'fecha_limite']

    # Al guardar, devolvemos al usuario a la vista de detalles del proyecto al que pertenece la tarea
    def get_success_url(self):
        return reverse_lazy('proyecto_detalle', kwargs={'pk': self.object.proyecto.id})

# 9. Vista para Eliminar una Tarea
class TareaDeleteView(LoginRequiredMixin, DeleteView):
    model = Tarea
    template_name = 'tarea_confirm_delete.html'

    # Al eliminar, devolvemos al usuario al proyecto
    def get_success_url(self):
        return reverse_lazy('proyecto_detalle', kwargs={'pk': self.object.proyecto.id})