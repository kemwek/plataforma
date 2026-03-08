#Se crea el archivo forms para manejar los formularios del sistema
#En general se agrega la clase form-control usando widgets para usar estilos de bootstrap
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import Proyecto, Tarea

#Formulario para logearse (se usa principalmente para agregar widgets/clases y mejorar el aspecto), extiende la clase base de Django AuthenticationForm
class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'})) 
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))


#Formulario para ingresar un proyecto
class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}), 
        }


#Formulario para ingresar una tarea
class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['nombre', 'descripcion', 'completada']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),  
        }

#Formulario de registro
#Formulario pide: Usuario, email y password (repetir) que es lo que pide el administrador de Django
class RegistroForm(forms.Form):
    username = forms.CharField(label='Usuario', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='Email',widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    password_confirm = forms.CharField(label='Confirmar', widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    #Función especial que limpia la data, usa funciones clean() y revisa que los password son iguales
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError('Contraseñas no coinciden')
        return cleaned_data

    #Función especial para guardar al usuario usando create_user
    def save(self):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )
        return user