from django.urls import path
from . import views

urlpatterns = [
    # 🔐 Login y logout
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # 🏠 Paneles principales
    path('estudiante/', views.estudiante_home, name='estudiante_home'),
    path('profesor/', views.profesor_home, name='profesor_home'),
    path('matriculador/', views.matriculador_home, name='matriculador_home'),

    # 🧾 Registro de datos
    path('registrar_profesor/', views.registrar_profesor, name='registrar_profesor'),
    path('registrar_estudiante/', views.registrar_estudiante, name='registrar_estudiante'),
    path('registrar_curso/', views.registrar_curso, name='registrar_curso'),
    path('registrar_matricula/', views.registrar_matricula, name='registrar_matricula'),

    # 🧑‍🏫 Calificaciones y cursos del profesor
    path('profesor/cursos/', views.ver_cursos_profesor, name='ver_cursos_profesor'),
    path('profesor/curso/<int:curso_id>/estudiantes/', views.ver_estudiantes_curso, name='ver_estudiantes_curso'),
    path('profesor/<int:profesor_id>/curso/<int:curso_id>/estudiante/<int:estudiante_id>/calificar/', views.calificar_estudiante, name='calificar_estudiante'),

    # (opcional si piensas usarlas más adelante)
   ## path('profesor/calificar/', views.seleccionar_curso_para_calificar, name='seleccionar_curso_para_calificar'),
   ## path('profesor/calificaciones/', views.ver_calificaciones_profesor, name='ver_calificaciones_profesor'),
]
