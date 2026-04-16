# Plataforma de Gestión de Tareas y Proyectos en Django

Este proyecto es una aplicación web desarrollada en Django que permite a los usuarios registrarse, autenticarse y gestionar sus propios proyectos y tareas de manera eficiente y segura. 

## Características principales (Funcionalidades)

* **Autenticación Segura:** Sistema de registro, inicio y cierre de sesión de usuarios utilizando `django.contrib.auth`.
* **Privacidad de Datos:** Cada usuario solo tiene acceso a sus propios proyectos y tareas gracias a la implementación de `LoginRequiredMixin` y filtros de QuerySet.
* **CRUD Completo:** Creación, lectura, actualización y eliminación de Proyectos y Tareas.
* **Interfaz Dinámica:** Navegación fluida y diseño responsivo utilizando plantillas de Django, herencia (`base.html`) y Bootstrap 5.
* **Seguridad:** Formularios protegidos contra ataques CSRF (`{% csrf_token %}`).
* **Panel Administrativo:** Sitio de administración de Django personalizado con filtros y barras de búsqueda.

## Imagen de prueba del funcionamiento

![alt text](image-2.png)

![alt text](image.png)

![alt text](image-1.png)


## Test 

![alt text](image-3.png)

## Estructura del Proyecto

El proyecto sigue la arquitectura MVT (Model-View-Template) de Django:

```text
web_app/                     # Carpeta raíz del proyecto
│
├── web_app/                 # Configuración principal (settings.py, urls.py base)
│
├── app_modulo/              # Aplicación principal
│   ├── models.py            # Modelos de base de datos (Proyecto, Tarea)
│   ├── views.py             # Lógica del negocio (Vistas Basadas en Clases)
│   ├── urls.py              # Rutas específicas de la aplicación
│   ├── admin.py             # Configuración del panel de administración
│   ├── tests.py             # Pruebas unitarias de modelos y vistas
│   │
│   └── templates/           # Plantillas HTML
│       ├── base.html        # Plantilla padre (Herencia)
│       ├── home.html        # Dashboard de proyectos
│       ├── registration/    # Plantillas de autenticación (login, registro)
│       └── ...              # Formularios y vistas de detalle
│
├── manage.py                # Script de gestión de Django
└── README.md                # Documentación del proyecto
```



##  Instrucciones de Instalación y Ejecución

Sigue estos pasos para levantar el proyecto en tu entorno local:

### 1. Clonar o descargar el proyecto

Abre tu terminal y ejecuta los siguientes comandos para descargar el código y entrar a la carpeta del proyecto:

```bash
git clone https://github.com/CristianRiquelmeF/app-Gestor-de-Tareas.git
cd app-Gestor-de-Tareas
```

Asegúrate de estar en el directorio raíz donde se encuentra el archivo `manage.py`.

### 2. Crear y activar un entorno virtual
Se recomienda utilizar un entorno virtual para instalar las dependencias:

* **Windows:**

  ```bash
  python -m venv entorno
  .\entorno\Scripts\activate
  ```

### 3. Instalar Django
```bash
   pip install django
```
### 4. Aplicar Migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```
### 5. Crear un Superusuario
```bash
python manage.py createsuperuser
```
### 6. Ejecutar el Servidor
```bash
python manage.py runserver
```

Finalmente, abre tu navegador y visita http://127.0.0.1:8000/ para utilizar la aplicación.



---
*Desarrollado como proyecto de portafolio para demostrar competencias avanzadas django y creación de aplicaciones web*