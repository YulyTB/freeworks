
from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError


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

    # Validacion de fechas del proyecto
    def clean(self):
        super().clean()

        if self.fecha_inicio and self.fecha_entrega:
            if self.fecha_entrega < self.fecha_inicio:
                raise ValidationError({
                    'fecha_entrega':
                    'La fecha de entrega no puede ser anterior a la fecha de inicio.'
                })


    # Calculo automatico del progreso
    @property
    def progreso(self):
        total = self.entregables.count()

        if total == 0:
            return 0

        completados = self.entregables.filter(
            entregado=True
        ).count()

        return round((completados / total) * 100, 2)

    # Deteccion automatica de proyectos atrasados
    @property
    def atrasado(self):
        return (
            self.estado != 'FINALIZADO'
            and self.fecha_entrega < timezone.localdate()
        )

    # Estado que se mostrara en el tablero
    @property
    def estado_actual(self):
        if self.atrasado:
            return 'ATRASADO'

        return self.estado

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

# Validacion de fechas del entregable
    def clean(self):
        super().clean()

        if self.proyecto_id and self.fecha_entrega:
            if self.fecha_entrega < self.proyecto.fecha_inicio:
                raise ValidationError({
                    'fecha_entrega':
                    'El entregable no puede tener una fecha anterior al inicio del proyecto.'
                })

            if self.fecha_entrega > self.proyecto.fecha_entrega:
                raise ValidationError({
                    'fecha_entrega':
                    'El entregable no puede superar la fecha de entrega del proyecto.'
                })
    

    
    # Deteccion automatica de atrasos
    @property
    def atrasado(self):
        return (
            not self.entregado
            and self.fecha_entrega < timezone.localdate()
        )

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
