from django.utils import timezone
from django.contrib.auth.models import AbstractUser 
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


# ===============================
#  MODELOS PRINCIPALES
# ===============================

class Usuario(AbstractUser):
    Roles = (
        ('matriculador', 'Matriculador'),
        ('profesor', 'Profesor'),
        ('estudiante', 'Estudiante'),
    )
    rol = models.CharField(max_length=20, choices=Roles, default='estudiante')

    def __str__(self):
        return f"{self.username} - {self.rol}"


class profesor(models.Model):
    user = models.OneToOneField(Usuario, on_delete=models.CASCADE, null=True, blank=True)
    cedula = models.IntegerField(unique=True)
    nombre = models.CharField(max_length=128)
    apellido = models.CharField(max_length=128)
    correo = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class estudiante(models.Model):
    user = models.OneToOneField(Usuario, on_delete=models.CASCADE, null=True, blank=True)
    cedula = models.IntegerField(unique=True)
    codigo = models.IntegerField(unique=True)
    nombre = models.CharField(max_length=128)
    apellido = models.CharField(max_length=128)
    correo = models.EmailField(unique=True)
    estado = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class curso(models.Model):
    codigo = models.CharField(max_length=5, unique=True)
    nombre = models.CharField(max_length=128)
    creditos = models.IntegerField(default=0)
    profesor = models.ForeignKey(profesor, on_delete=models.CASCADE, null=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre}"


class matricula(models.Model):
    estudiante = models.ForeignKey(estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(curso, on_delete=models.CASCADE)
    fecha = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('estudiante', 'curso')

    def __str__(self):
        return f"{self.estudiante} - {self.curso}"


class Calificacion(models.Model):
    profesor = models.ForeignKey(profesor, on_delete=models.CASCADE)
    estudiante = models.ForeignKey(estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(curso, on_delete=models.CASCADE)

    nota_corte1 = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    nota_corte2 = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    nota_corte3 = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    promedio_final = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    observaciones = models.TextField(blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('profesor', 'estudiante', 'curso')

    def calcular_promedio(self):
        notas = [self.nota_corte1, self.nota_corte2, self.nota_corte3]
        notas_validas = [n for n in notas if n is not None]
        if notas_validas:
            self.promedio_final = sum(notas_validas) / len(notas_validas)
        else:
            self.promedio_final = None

    def save(self, *args, **kwargs):
        self.calcular_promedio()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.estudiante} - {self.curso} ({self.promedio_final or 'Sin notas'})"


# ===============================
#  SEÑALES: CREAR USUARIO AUTOMÁTICAMENTE
# ===============================

@receiver(post_save, sender=profesor)
def crear_usuario_profesor(sender, instance, created, **kwargs):
    if created and not instance.user:
        user = Usuario.objects.create_user(
            username=instance.correo,
            password="123456",
            first_name=instance.nombre,
            last_name=instance.apellido,
            email=instance.correo,
            rol='profesor'
        )
        instance.user = user
        instance.save()
        print(f"✅ Usuario creado para Profesor: {user.username}")


@receiver(post_save, sender=estudiante)
def crear_usuario_estudiante(sender, instance, created, **kwargs):
    if created and not instance.user:
        user = Usuario.objects.create_user(
            username=instance.correo,
            password="123456",
            first_name=instance.nombre,
            last_name=instance.apellido,
            email=instance.correo,
            rol='estudiante'
        )
        instance.user = user
        instance.save()
        print(f"✅ Usuario creado para Estudiante: {user.username}")
