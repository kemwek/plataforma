# Se registran los proyectos y tareas del modelo en admin para poder administrarlos con el administrador de Django
from django.contrib import admin
from .models import Proyecto, Tarea

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'usuario', 'fecha_creacion']
    list_filter = ['usuario']

admin.site.register(Tarea)