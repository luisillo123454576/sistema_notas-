from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import ProfesorForm, EstudianteForm, CursoForm, MatriculaForm
from .models import profesor, curso, estudiante, Calificacion
from .forms import CalificacionForm

# Página de login
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)

            # Redirigir según el tipo de usuario
            if user.is_superuser or user.rol == 'matriculador':
                return redirect('matriculador_home')
            elif user.rol == 'profesor':
                return redirect('profesor_home')
            else:
                return redirect('estudiante_home')
        else:
            return render(request, 'core/login.html', {'error': 'Usuario o contraseña incorrectos'})
    return render(request, 'core/login.html')

# Cerrar sesión
def logout_view(request):
    logout(request)
    return redirect('login')

# Interfaz de estudiante
@login_required
def estudiante_home(request):
    return render(request, 'core/estudiante_home.html')

# Interfaz de profesor
@login_required
def profesor_home(request):
    return render(request, 'core/profesor_home.html')

# Interfaz de matriculador (admin)
@login_required
def matriculador_home(request):
    return render(request, 'core/matriculador_home.html')


# ---------- Formularios del matriculador ----------

@login_required
def registrar_profesor(request):
    if request.method == 'POST':
        form = ProfesorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('matriculador_home')
    else:
        form = ProfesorForm()
    return render(request, 'core/registrar_profesor.html', {'form': form})


@login_required
def registrar_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('matriculador_home')
    else:
        form = EstudianteForm()
    return render(request, 'core/registrar_estudiante.html', {'form': form})


@login_required
def registrar_curso(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('matriculador_home')
    else:
        form = CursoForm()
    return render(request, 'core/registrar_curso.html', {'form': form})


@login_required
def registrar_matricula(request):
    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('matriculador_home')
    else:
        form = MatriculaForm()
    return render(request, 'core/registrar_matricula.html', {'form': form})
##### ---------- Formulario de calificaciones del profesor ----------
@login_required
def ver_cursos_profesor(request):
    try:
        profe = profesor.objects.get(correo=request.user.email)
        cursos = curso.objects.filter(profesor=profe)
    except profesor.DoesNotExist:
        cursos = []
        profe = None

    return render(request, 'core/ver_cursos_profesor.html', {'cursos': cursos, 'profesor': profe})


# 🧑‍🏫 Ver estudiantes de un curso específico
@login_required
def ver_estudiantes_curso(request, curso_id):
    curso_obj = get_object_or_404(curso, id=curso_id)
    estudiantes = estudiante.objects.filter(matricula__curso=curso_obj)
    return render(request, 'core/ver_estudiantes_curso.html', {
        'curso': curso_obj,
        'estudiantes': estudiantes
    })


# 🧾 Calificar estudiante (ya tenías esta vista)
@login_required
def calificar_estudiante(request, profesor_id, curso_id, estudiante_id):
    profesor_obj = get_object_or_404(profesor, id=profesor_id)
    curso_obj = get_object_or_404(curso, id=curso_id)
    estudiante_obj = get_object_or_404(estudiante, id=estudiante_id)
    
    calificacion, created = Calificacion.objects.get_or_create(
        profesor=profesor_obj,
        estudiante=estudiante_obj,
        curso=curso_obj
    )

    if request.method == 'POST':
        form = CalificacionForm(request.POST, instance=calificacion)
        if form.is_valid():
            form.save()
            return redirect('ver_estudiantes_curso', curso_id=curso_obj.id)
    else:
        form = CalificacionForm(instance=calificacion)

    return render(request, 'core/calificar_estudiante.html', {
        'form': form,
        'profesor': profesor_obj,
        'curso': curso_obj,
        'estudiante': estudiante_obj
    })
