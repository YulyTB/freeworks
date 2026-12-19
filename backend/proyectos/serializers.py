

from rest_framework import serializers
from .models import Cliente, Proyecto, Entregable, Comentario


# Serializador Cliente
class ClienteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Cliente
        fields = '__all__'


# Serializador Entregable
class EntregableSerializer(serializers.ModelSerializer):

    atrasado = serializers.BooleanField(read_only=True)

    class Meta:
        model = Entregable
        fields = '__all__'

    def validate(self, data):
        proyecto = data.get(
            'proyecto',
            getattr(self.instance, 'proyecto', None)
        )

        fecha_entrega = data.get(
            'fecha_entrega',
            getattr(self.instance, 'fecha_entrega', None)
        )

        if proyecto and fecha_entrega:

            if fecha_entrega < proyecto.fecha_inicio:
                raise serializers.ValidationError({
                    'fecha_entrega':
                    'El entregable no puede tener una fecha anterior al inicio del proyecto.'
                })

            if fecha_entrega > proyecto.fecha_entrega:
                raise serializers.ValidationError({
                    'fecha_entrega':
                    'El entregable no puede superar la fecha de entrega del proyecto.'
                })

        return data


# Serializador Comentario
class ComentarioSerializer(serializers.ModelSerializer):

    class Meta:
        model = Comentario
        fields = '__all__'


# Serializador Proyecto
class ProyectoSerializer(serializers.ModelSerializer):

    cliente_nombre = serializers.CharField(
        source='cliente.nombre',
        read_only=True
    )

    progreso = serializers.FloatField(read_only=True)
    atrasado = serializers.BooleanField(read_only=True)
    estado_actual = serializers.CharField(read_only=True)

    entregables = EntregableSerializer(
        many=True,
        read_only=True
    )

    comentarios = ComentarioSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Proyecto
        fields = '__all__'

    def validate(self, data):
        fecha_inicio = data.get(
            'fecha_inicio',
            getattr(self.instance, 'fecha_inicio', None)
        )

        fecha_entrega = data.get(
            'fecha_entrega',
            getattr(self.instance, 'fecha_entrega', None)
        )

        if fecha_inicio and fecha_entrega:

            if fecha_entrega < fecha_inicio:
                raise serializers.ValidationError({
                    'fecha_entrega':
                    'La fecha de entrega no puede ser anterior a la fecha de inicio.'
                })

            if self.instance:
                if self.instance.entregables.filter(
                    fecha_entrega__lt=fecha_inicio
                ).exists():
                    raise serializers.ValidationError({
                        'fecha_inicio':
                        'Existen entregables anteriores a la nueva fecha de inicio.'
                    })

                if self.instance.entregables.filter(
                    fecha_entrega__gt=fecha_entrega
                ).exists():
                    raise serializers.ValidationError({
                        'fecha_entrega':
                        'Existen entregables posteriores a la nueva fecha de entrega.'
                    })

        return data
