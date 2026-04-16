

# urls.py (Proyecto principal)
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Conectamos las urls de login y logout por defecto de Django
    path('accounts/', include('django.contrib.auth.urls')), 
    # Conectamos las urls de tu aplicación
    path('', include('app_modulo.urls')), 
]