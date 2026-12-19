
from django.db.models import Q
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Cliente, Proyecto, Entregable, Comentario
from .serializers import (
    ClienteSerializer,
    ProyectoSerializer,
    EntregableSerializer,
    ComentarioSerializer
)


# ViewSet Cliente
class ClienteViewSet(viewsets.ModelViewSet):

    queryset = Cliente.objects.all().order_by('nombre')
    serializer_class = ClienteSerializer


# ViewSet Proyecto
class ProyectoViewSet(viewsets.ModelViewSet):

    queryset = Proyecto.objects.all().order_by('id')
    serializer_class = ProyectoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        cliente = self.request.query_params.get('cliente')
        estado = self.request.query_params.get('estado')
        prioridad = self.request.query_params.get('prioridad')
        busqueda = self.request.query_params.get('buscar')

        # Filtro por cliente
        if cliente:
            queryset = queryset.filter(
                cliente__nombre__icontains=cliente
            )

        # Filtro por estado actual
        hoy = timezone.localdate()

        condicion_atrasado = (
            Q(estado='ATRASADO') |
            (
                ~Q(estado='FINALIZADO') &
                Q(fecha_entrega__lt=hoy)
            )
        )

        if estado:
            if estado == 'ATRASADO':
                queryset = queryset.filter(condicion_atrasado)
            else:
                queryset = queryset.filter(
                    estado=estado
                ).exclude(condicion_atrasado)

        # Filtro por prioridad
        if prioridad:
            queryset = queryset.filter(prioridad=prioridad)

        # Busqueda por proyecto o entregable
        if busqueda:
            queryset = queryset.filter(
                Q(nombre__icontains=busqueda) |
                Q(entregables__nombre__icontains=busqueda)
            ).distinct()

        return queryset

    # Resumen estadistico del tablero
    @action(detail=False, methods=['get'])
    def resumen(self, request):

        proyectos = list(Proyecto.objects.all())

        total = len(proyectos)

        en_progreso = sum(
            1 for p in proyectos
            if p.estado_actual == 'EN_PROGRESO'
        )

        finalizados = sum(
            1 for p in proyectos
            if p.estado_actual == 'FINALIZADO'
        )

        pendientes = sum(
            1 for p in proyectos
            if p.estado_actual == 'PENDIENTE'
        )

        atrasados = sum(
            1 for p in proyectos
            if p.estado_actual == 'ATRASADO'
        )

        total_entregables = Entregable.objects.count()

        entregables_completados = Entregable.objects.filter(
            entregado=True
        ).count()

        entregables_atrasados = Entregable.objects.filter(
            entregado=False,
            fecha_entrega__lt=timezone.localdate()
        ).count()

        progreso_general = (
            round(
                entregables_completados / total_entregables * 100,
                2
            )
            if total_entregables > 0 else 0
        )

        return Response({
            'total_proyectos': total,
            'en_progreso': en_progreso,
            'finalizados': finalizados,
            'pendientes': pendientes,
            'atrasados': atrasados,
            'total_entregables': total_entregables,
            'entregables_completados': entregables_completados,
            'entregables_atrasados': entregables_atrasados,
            'progreso_general': progreso_general
        })


# ViewSet Entregable
class EntregableViewSet(viewsets.ModelViewSet):

    queryset = Entregable.objects.all().order_by('fecha_entrega')
    serializer_class = EntregableSerializer

    # Notificaciones de entregables atrasados
    @action(detail=False, methods=['get'])
    def notificaciones(self, request):

        entregables = Entregable.objects.filter(
            entregado=False,
            fecha_entrega__lt=timezone.localdate()
        ).select_related(
            'proyecto__cliente'
        ).order_by('fecha_entrega')

        notificaciones = []

        for entregable in entregables:

            dias_atraso = (
                timezone.localdate() -
                entregable.fecha_entrega
            ).days

            notificaciones.append({
                'id': entregable.id,
                'proyecto_id': entregable.proyecto_id,
                'proyecto': entregable.proyecto.nombre,
                'cliente': entregable.proyecto.cliente.nombre,
                'entregable': entregable.nombre,
                'fecha_entrega': entregable.fecha_entrega,
                'dias_atraso': dias_atraso,
                'mensaje': (
                    f'El entregable {entregable.nombre} '
                    f'tiene {dias_atraso} dias de atraso.'
                )
            })

        return Response({
            'total': len(notificaciones),
            'notificaciones': notificaciones
        })


# ViewSet Comentario
class ComentarioViewSet(viewsets.ModelViewSet):

    queryset = Comentario.objects.all().order_by('-fecha_creacion')
    serializer_class = ComentarioSerializer
