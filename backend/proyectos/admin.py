
from django.contrib import admin
from .models import Cliente, Proyecto, Entregable, Comentario


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo')
    search_fields = ('nombre', 'correo')


@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre', 'cliente', 'estado',
        'prioridad', 'fecha_inicio', 'fecha_entrega'
    )
    list_filter = ('estado', 'prioridad', 'cliente')
    search_fields = ('nombre', 'cliente__nombre')


@admin.register(Entregable)
class EntregableAdmin(admin.ModelAdmin):
    list_display = (
        'nombre', 'proyecto',
        'fecha_entrega', 'entregado'
    )
    list_filter = ('entregado', 'fecha_entrega')
    search_fields = ('nombre', 'proyecto__nombre')


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('proyecto', 'mensaje', 'fecha_creacion')
    search_fields = ('mensaje', 'proyecto__nombre')
