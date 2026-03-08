#Definición de las vistas (para manejar los datos del modelo)
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView
from django.views import View
from .models import Proyecto, Tarea
from .forms import ProyectoForm, TareaForm, RegistroForm


#Vista básica, usando mixin para seguridad, del dashboard (lista proyectos usando dashboard.html)
class DashboardView(LoginRequiredMixin, View):
    def get(self, request):
        proyectos = Proyecto.objects.filter(usuario=request.user)
        
        #Este for es para contar las tareas por proyecto y mostrarlas en el dashboard.
        for proyecto in proyectos:
            proyecto.cuenta_tareas = Tarea.objects.filter(proyecto=proyecto).count()
        
        return render(request, 'gestor/dashboard.html', {'proyectos': proyectos})

#Función que crea un proyecto. Revisa si el cliente está logueado y si el formulario fue enviado.
# Si el formulario no fue enviado, muestra el formulario para llenarlo. Si el formulario fue enviado y si los datos son correctos los guarda guardando los datos con .save() y finalmente redirige al dashboard.
def crear_proyecto(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            proyecto = form.save(commit=False)
            proyecto.usuario = request.user
            proyecto.save()
            return redirect('gestor:dashboard')
    else:
        form = ProyectoForm()
    return render(request, 'gestor/proyecto_form.html', {'form': form})

#Función que actualiza/edita un proyecto. Revisa si el cliente está logueado y si el formulario fue enviado.
# Si el formulario no fue enviado, muestra el formulario con los datos para editar.
# Se usa la funcion get_object_or_404 para enviar a 404 en el caso que no exista el proyecto, esto maneja si es que alguien pone una url incorrecta.
# Si el formulario fue enviado y si los datos son correctos los guarda con .save() y finalmente redirige al dashboard.
def editar_proyecto(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    proyecto = get_object_or_404(Proyecto, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            form.save()
            return redirect('gestor:dashboard')
    else:
        form = ProyectoForm(instance=proyecto)
    return render(request, 'gestor/proyecto_form.html', {'form': form})

#Función que borra un proyecto. Revisa si el cliente está logueado y si el formulario fue enviado.
# Si el formulario no fue enviado, muestra el formulario con los datos para confirmar si se quiere eliminar.
# Se usa la funcion get_object_or_404 para enviar a 404 en el caso que no exista el proyecto, esto maneja si es que alguien pone una url incorrecta.
# Si el formulario fue enviado con confirmar la eliminación usa .delete() para borrarlo y finalmente redirige al dashboard.
def borrar_proyecto(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    proyecto = get_object_or_404(Proyecto, pk=pk, usuario=request.user)
    if request.method == 'POST':
        proyecto.delete()
        return redirect('gestor:dashboard')
    return render(request, 'gestor/proyecto_form.html', {'proyecto': proyecto, 'borrar':True})  #se incluye el flag "borrar" para indicar que el proyecto va a ser borrado y modificar el formulario de confirmacion


# Similar a crear un proyecto, pero usa una tarea dentro de un proyecto y el modelo de TareaForm. Además. usa un formulario distinto llamado tarea_form.html
def crear_tarea(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    proyecto = get_object_or_404(Proyecto, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.save(commit=False)
            tarea.proyecto = proyecto
            tarea.save()
            return redirect('gestor:dashboard')
    else:
        form = TareaForm()
    return render(request, 'gestor/tarea_form.html', {'form': form, 'proyecto': proyecto})


#Función que muestra (usando render) el proyecto y sus tareas en proyecto_detalle.html
#Revisa si el usuario esta logueado y filtra las tareas por el proyecto entregado en parámetro.
# Se usa la funcion get_object_or_404 para enviar a 404 en el caso que no exista el proyecto, esto maneja si es que alguien pone una url incorrecta.
def proyecto_detalle(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    proyecto = get_object_or_404(Proyecto, pk=pk)
    tareas = Tarea.objects.filter(proyecto=proyecto)
    return render(request, 'gestor/proyecto_detalle.html', {'proyecto': proyecto, 'tareas': tareas})


#Función que actualiza/edita una tarea. Revisa si el cliente está logueado y si el formulario fue enviado.
# Si el formulario no fue enviado, muestra el formulario con los datos para editar.
# Se usa la funcion get_object_or_404 para enviar a 404 en el caso que no exista el proyecto, esto maneja si es que alguien pone una url incorrecta.
# Si el formulario fue enviado y si los datos son correctos los guarda con .save() y finalmente redirige a la pagina con detalle de proyecto.
def editar_tarea(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('gestor:proyecto_detalle', pk=tarea.proyecto.pk)
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'gestor/tarea_form.html', {'form': form, 'tarea': tarea})


#Función específicamente para marcar la tarea como completada. Revisa si el cliente esta logueado.
# Se usa la funcion get_object_or_404 para enviar a 404 en el caso que no exista la tarea, esto maneja si es que alguien pone una url incorrecta.
# Cambia el estado y guarda con .save(). Luego redirige a la pagina de detalle del proyecto.

def estado_tarea(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada #Esta linea marca completada si no está completada o desmarca si ya está completada
    tarea.save()
    return redirect('gestor:proyecto_detalle', pk=tarea.proyecto.pk)

# Funcion para registro de usuarios.
# Revisa si los datos son validos y guarda al usuario. Luego autentifica al usuario automáticamente y redirige al dashboard
def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            user_autenticado = authenticate(username=user.username, password=form.cleaned_data['password'])
            if user_autenticado:
                login(request, user_autenticado)
                return redirect('gestor:dashboard')
    else:
        form = RegistroForm()
    return render(request, 'gestor/registro.html', {'form': form})