from django.db import models
from django.contrib.auth.models import User # Importamos el modelo de Usuario de Django


class Proyecto(models.Model):
    # Relación: Un usuario puede tener muchos proyectos (ForeignKey)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='proyectos')
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} (Usuario: {self.usuario.username})"

class Tarea(models.Model):
    ESTADOS_CHOICES = [
        ('Pendiente', 'Pendiente'),
        ('En Progreso', 'En Progreso'),
        ('Completada', 'Completada'),
    ]

    # Relación: Un proyecto puede tener muchas tareas
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='tareas')
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADOS_CHOICES, default='Pendiente')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_limite = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.titulo} - {self.estado}"