
from rest_framework import viewsets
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


# ViewSet Entregable
class EntregableViewSet(viewsets.ModelViewSet):

    queryset = Entregable.objects.all().order_by('fecha_entrega')
    serializer_class = EntregableSerializer


# ViewSet Comentario
class ComentarioViewSet(viewsets.ModelViewSet):

    queryset = Comentario.objects.all().order_by('-fecha_creacion')
    serializer_class = ComentarioSerializer
