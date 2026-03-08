# Plataforma de Gestión de Proyectos y Tareas

Plataforma web desarrollada con **Django 6.0.2**  y **Python 3.13**. 
Permite registrar o loguear usuarios usando el administrador de Django. 
A cada usuario se le pueden agregar 1 o más proyectos, los cuales se pueden editar, agregar tareas y eliminar.
A cada proyecto se le pueden agregar 1 o más tareas, las cuales se pueden editar y cambiar estados.
Usa seguridad avanzada y Django con base en SQLite para realizar operaciones CRUD.


##  **Características Implementadas**

| Requisito | ✅ Implementado |
|-----------|----------------|
| **Gestión usuarios** | Registro/Login/Logout |
| **Modelos Proyecto/Tarea** | Relaciones Usuario→Proyecto→Tarea  |
| **Forms validaciones** | ModelForm + validaciones custom |
| **Templates modulares** | Templates con herencia `base.html` y uso de static  |
| **Admin Django** | `ModelAdmin` con filtros |
| **Seguridad** | `LoginRequiredMixin` + CSRF  |
| **Dashboard dinámico** | Conteo tareas/proyecto por usuario |

##  **Instalación**

```bash
# 1. Descomprimir proyecto
Descomprimir contenido en el directorio del proyecto.
En este caso el proyecto se llama "plataforma"

# 2. Crear Entorno virtual
python -m venv venv
En Windows: venv\Scripts\activate

# 3. Instalar Dependencias (Django)
pip install django==6.0.2

# 4. Migraciones
python manage.py makemigrations gestor
python manage.py migrate

# 5. Crear Superusuario
python manage.py createsuperuser

# 6. Correr Servidor
python manage.py runserver

# 7. Usar plataforma
Por defecto la plataforma se debe acceder desde http://127.0.0.1:8000/

```

## **Estructura (archivos modificados)**

plataforma/
├── manage.py
├── plataforma/
│   ├── settings.py 
│   └── urls.py 
├── gestor/
│   ├── models.py 
│   ├── views.py 
│   ├── forms.py 
│   ├── admin.py
│   ├── urls.py
│   └── templates/gestor/ (7 templates)
├── static/ (2 carpetas con 2 archivos)


##  **Uso**

```bash
# 1. Crear usuario/hacer login
Si ya hay un usuario (o superusuario) se puede loguear
Si no, se puede registrar

# 2. Crear Proyecto
Se puede crear un proyecto usando el boton y el formulario

# 3. Agregar tareas al proyecto
Dentro del proyecto se pueden agregar tareas

# 4. Manejo de proyectos
Los proyectos se pueden editar, eliminar seleccionar para agregar tareas

# 5. Manejo de tareas
Las tareas se pueden editar o marcar como pendiente/completas

```