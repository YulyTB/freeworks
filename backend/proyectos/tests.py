
from datetime import timedelta

from django.utils import timezone
from rest_framework.test import APITestCase
from rest_framework import status

from .models import Cliente, Proyecto, Entregable, Comentario


class FreeWorksTests(APITestCase):

    def setUp(self):
        self.hoy = timezone.localdate()

        self.cliente = Cliente.objects.create(
            nombre="Cliente de prueba",
            correo="cliente@example.com"
        )

        self.proyecto = Proyecto.objects.create(
            cliente=self.cliente,
            nombre="Proyecto de prueba",
            descripcion="Proyecto para pruebas automatizadas",
            fecha_inicio=self.hoy - timedelta(days=10),
            fecha_entrega=self.hoy + timedelta(days=10),
            estado="EN_PROGRESO",
            prioridad="ALTA"
        )

        self.entregable = Entregable.objects.create(
            proyecto=self.proyecto,
            nombre="Diseño inicial",
            descripcion="Diseño de prueba",
            fecha_entrega=self.hoy - timedelta(days=2),
            archivo_simulado="diseno.pdf",
            entregado=False
        )

    def test_listar_proyectos(self):
        respuesta = self.client.get("/api/proyectos/")
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(respuesta.data), 1)

    def test_calcular_progreso(self):
        self.assertEqual(self.proyecto.progreso, 0)

        self.entregable.entregado = True
        self.entregable.save()

        self.assertEqual(self.proyecto.progreso, 100)

    def test_detectar_entregable_atrasado(self):
        self.assertTrue(self.entregable.atrasado)

    def test_detectar_proyecto_atrasado(self):
        self.proyecto.fecha_entrega = self.hoy - timedelta(days=1)
        self.proyecto.save()

        self.assertEqual(self.proyecto.estado_actual, "ATRASADO")

    def test_filtrar_por_cliente(self):
        respuesta = self.client.get(
            "/api/proyectos/",
            {"cliente": "Cliente de prueba"}
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(respuesta.data), 1)

    def test_filtrar_por_prioridad(self):
        respuesta = self.client.get(
            "/api/proyectos/",
            {"prioridad": "ALTA"}
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(respuesta.data), 1)

    def test_buscar_entregable(self):
        respuesta = self.client.get(
            "/api/proyectos/",
            {"buscar": "Diseño inicial"}
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(respuesta.data), 1)

    def test_cambiar_estado_proyecto(self):
        respuesta = self.client.patch(
            f"/api/proyectos/{self.proyecto.id}/",
            {"estado": "FINALIZADO"},
            format="json"
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)

        self.proyecto.refresh_from_db()
        self.assertEqual(self.proyecto.estado, "FINALIZADO")

    def test_registrar_comentario(self):
        respuesta = self.client.post(
            "/api/comentarios/",
            {
                "proyecto": self.proyecto.id,
                "mensaje": "Comentario de prueba"
            },
            format="json"
        )

        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Comentario.objects.count(), 1)

    def test_notificaciones(self):
        respuesta = self.client.get(
            "/api/entregables/notificaciones/"
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.data["total"], 1)

    def test_resumen_dashboard(self):
        respuesta = self.client.get("/api/proyectos/resumen/")

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.data["total_proyectos"], 1)
        self.assertEqual(respuesta.data["entregables_atrasados"], 1)

    def test_validar_fechas_proyecto(self):
        respuesta = self.client.post(
            "/api/proyectos/",
            {
                "cliente": self.cliente.id,
                "nombre": "Proyecto con fechas incorrectas",
                "descripcion": "Prueba de validacion",
                "fecha_inicio": str(self.hoy),
                "fecha_entrega": str(self.hoy - timedelta(days=1)),
                "estado": "PENDIENTE",
                "prioridad": "MEDIA"
            },
            format="json"
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_400_BAD_REQUEST
        )
