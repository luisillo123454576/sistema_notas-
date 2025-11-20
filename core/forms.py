from django import forms
from .models import profesor, estudiante, curso, matricula
from .models import Calificacion

class ProfesorForm(forms.ModelForm):
    class Meta:
        model = profesor
        fields = ['cedula', 'nombre', 'apellido', 'correo']
        widgets = {
            'cedula': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Cédula'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del profesor'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
        }

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = estudiante
        fields = ['cedula', 'codigo', 'nombre', 'apellido', 'correo', 'estado']
        widgets = {
            'cedula': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Cédula'}),
            'codigo': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Código'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del estudiante'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
            'estado': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Estado (activo/inactivo)'}),
        }

class CursoForm(forms.ModelForm):
    class Meta:
        model = curso
        fields = ['codigo', 'nombre', 'creditos', 'profesor', 'descripcion']
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Código del curso'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del curso'}),
            'creditos': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Créditos'}),
            'profesor': forms.Select(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Descripción del curso'}),
        }

class MatriculaForm(forms.ModelForm):
    class Meta:
        model = matricula
        fields = ['estudiante', 'curso']
        widgets = {
            'estudiante': forms.Select(attrs={'class': 'form-control'}),
            'curso': forms.Select(attrs={'class': 'form-control'}),
        }
###  Formulario para la clase Calificacion
class CalificacionForm(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ['nota_corte1', 'nota_corte2', 'nota_corte3', 'observaciones']
        widgets = {
            'nota_corte1': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0', 'max': '5'}),
            'nota_corte2': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0', 'max': '5'}),
            'nota_corte3': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0', 'max': '5'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
