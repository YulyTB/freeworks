
from django.db import models


# Modelo Cliente
class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    correo = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre


# Modelo Proyecto
class Proyecto(models.Model):

    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('EN_PROGRESO', 'En progreso'),
        ('FINALIZADO', 'Finalizado'),
        ('ATRASADO', 'Atrasado'),
    ]

    PRIORIDADES = [
        ('BAJA', 'Baja'),
        ('MEDIA', 'Media'),
        ('ALTA', 'Alta'),
    ]

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='proyectos'
    )

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_entrega = models.DateField()

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='PENDIENTE'
    )

    prioridad = models.CharField(
        max_length=10,
        choices=PRIORIDADES,
        default='MEDIA'
    )

    def __str__(self):
        return self.nombre


# Modelo Entregable
class Entregable(models.Model):

    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.CASCADE,
        related_name='entregables'
    )

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_entrega = models.DateField()
    archivo_simulado = models.CharField(
        max_length=255,
        blank=True
    )
    entregado = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre


# Modelo Comentario
class Comentario(models.Model):

    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.CASCADE,
        related_name='comentarios'
    )

    mensaje = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.proyecto.cliente.nombre}"
