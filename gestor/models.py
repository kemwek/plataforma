from django.db import models
from django.contrib.auth.models import User


#La estructura se define como: Una persona (usuario) tiene proyectos y a su vez ese proyecto tiene tareas
#Aquí se define la clase Proyecto, que tiene una llave principal que es el usuario (que se hereda de la clase User, para usar el gestor de usuarios de Python)

class Proyecto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True) #auto_now_add registra la fecha de creación de la instancia (solo se actualiza en la creación)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE) #un proyecto tiene un usuario asociado

    def __str__(self):
        return self.nombre
    


#Aquí se define la clase Tarea, que tiene una llave principal que es el el proyecto al que pertenece 
class Tarea(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    completada = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True) #auto_now_add registra la fecha de creación de la instancia (solo se actualiza en la creación)
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE) #una tarea tiene un proyecto asociado

    def __str__(self):
        return f"{self.nombre} ({self.proyecto.nombre})"  #muestra nombre de la tarea y del proyecto
    
