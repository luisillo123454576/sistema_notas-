from django.contrib import admin
from .models import Usuario, profesor, estudiante, curso, matricula

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('username', 'rol', 'email')
    list_filter = ('rol',)
    search_fields = ('username', 'email')

@admin.register(profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo')

@admin.register(estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo')

@admin.register(curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')

@admin.register(matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'curso', 'fecha')
