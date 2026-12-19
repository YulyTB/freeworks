
from rest_framework.routers import DefaultRouter
from .views import (
    ClienteViewSet,
    ProyectoViewSet,
    EntregableViewSet,
    ComentarioViewSet
)

router = DefaultRouter()

router.register(r'clientes', ClienteViewSet)
router.register(r'proyectos', ProyectoViewSet)
router.register(r'entregables', EntregableViewSet)
router.register(r'comentarios', ComentarioViewSet)

urlpatterns = router.urls
