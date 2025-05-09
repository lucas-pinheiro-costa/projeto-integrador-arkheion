from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from backend.views import (
    PericiaViewSet, AtributoViewSet, PericiaTreinadaViewSet, AtributoFichaViewSet,
    AtaqueViewSet, ClasseViewSet, NivelClasseFichaViewSet, OrigemViewSet,
    RacaViewSet, HabilidadeViewSet, FichaViewSet
)

router = DefaultRouter()
router.register(r'pericias', PericiaViewSet)
router.register(r'atributos', AtributoViewSet)
router.register(r'pericias-treinadas', PericiaTreinadaViewSet)
router.register(r'atributos-ficha', AtributoFichaViewSet)
router.register(r'ataques', AtaqueViewSet)
router.register(r'classes', ClasseViewSet)
router.register(r'niveis-classe-ficha', NivelClasseFichaViewSet)
router.register(r'origens', OrigemViewSet)
router.register(r'racas', RacaViewSet)
router.register(r'habilidades', HabilidadeViewSet)
router.register(r'fichas', FichaViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('arkheion_api/', include(router.urls)),
]
