from django.urls import path
from .import views

app_name = 'gestor'
urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('registro/', views.registro_view, name='registro'),
    path('proyecto/new/', views.crear_proyecto, name='crear_proyecto'),
    path('proyecto/<int:pk>/edit/', views.editar_proyecto, name='editar_proyecto'), #se usa el id del proyecto en la url para cuando se edita
    path('proyecto/<int:pk>/delete/', views.borrar_proyecto, name='borrar_proyecto'), #se usa el id del proyecto en la url para cuando se edita
    path('proyecto/<int:pk>/tarea/new/', views.crear_tarea, name='crear_tarea'), #se usa el id del proyecto en la url para cuando se crea una tarea dentro del proyecto
    path('proyecto/<int:pk>/', views.proyecto_detalle, name='proyecto_detalle'),  # Vista del proyecto con las tareas que tiene
    path('tarea/<int:pk>/edit/', views.editar_tarea, name='editar_tarea'),
    path('tarea/<int:pk>/toggle/', views.estado_tarea, name='estado_tarea'),
]