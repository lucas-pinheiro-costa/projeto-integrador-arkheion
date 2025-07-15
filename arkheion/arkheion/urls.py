from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from rest_framework.routers import DefaultRouter
from backend.views import (
    FichaViewSet, UserViewSet,
    # MesaViewSet
)
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="Documentação da API Arkheion",
      default_version='v1',
      description="Documentação interativa da API Arkheion",
      terms_of_service="https://swagger.io/terms/",
      contact=openapi.Contact(email="contato@seusite.com"),
      license=openapi.License(name="Licença BSD"),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

router = DefaultRouter()
router.register(r'personagem', FichaViewSet, basename='personagem')
router.register(r'usuario', UserViewSet, basename='usuario')
# router.register(r'mesa', MesaViewSet, basename='mesa')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('arkheion_api/', include(router.urls)),
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    # path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
