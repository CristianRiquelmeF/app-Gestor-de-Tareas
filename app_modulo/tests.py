from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Proyecto, Tarea

class ProyectoTests(TestCase):
    
    # La función setUp prepara los datos antes de cada prueba
    def setUp(self):
        # 1. Creamos un usuario de prueba
        self.user = User.objects.create_user(username='tester', password='password123')
        
        # 2. Creamos un proyecto de prueba asociado a ese usuario
        self.proyecto = Proyecto.objects.create(
            usuario=self.user,
            nombre='Proyecto Automático',
            descripcion='Este es un test'
        )

    # Prueba 1: Verificar el Modelo
    def test_proyecto_creacion(self):
        """Comprueba que el modelo Proyecto guarda bien los datos"""
        self.assertEqual(self.proyecto.nombre, 'Proyecto Automático')
        self.assertEqual(self.proyecto.usuario.username, 'tester')
        # Verifica que el nombre interno del modelo se vea bien
        self.assertEqual(str(self.proyecto), 'Proyecto Automático (Usuario: tester)')

    # Prueba 2: Verificar seguridad de la Vista (Usuario No Logueado)
    def test_home_view_requiere_login(self):
        """Comprueba que un usuario anónimo NO puede ver el inicio y es redirigido"""
        response = self.client.get(reverse('home'))
        # 302 es el código HTTP de "Redirección"
        self.assertEqual(response.status_code, 302) 
        self.assertTrue(response.url.startswith('/accounts/login/'))

    # Prueba 3: Verificar la Vista (Usuario Autenticado)
    def test_home_view_usuario_autenticado(self):
        """Comprueba que un usuario logueado SÍ ve la página inicio y sus proyectos"""
        # Iniciamos sesión con el usuario de prueba
        self.client.login(username='tester', password='password123')
        
        response = self.client.get(reverse('home'))
        # 200 es el código HTTP de "OK / Éxito"
        self.assertEqual(response.status_code, 200)
        # Verificamos que el nombre del proyecto aparezca en el HTML devuelto
        self.assertContains(response, 'Proyecto Automático')