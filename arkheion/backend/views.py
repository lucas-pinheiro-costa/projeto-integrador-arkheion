from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

from .models import (
    Ficha
    # Mesa
)
from .serializers import (
    UserSerializer, FichaSerializer
    # MesaSerializer
)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # permission_classes = [permissions.IsAuthenticated]


class FichaViewSet(viewsets.ModelViewSet):
    queryset = Ficha.objects.all()
    serializer_class = FichaSerializer
    # permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(dono=self.request.user)

    @action(detail=True, methods=['post'])
    def update_resources(self, request, pk=None):
        ficha = self.get_object()
        data = request.data
        ficha.vida_atual = data.get('vida_atual', ficha.vida_atual)
        ficha.mana_atual = data.get('mana_atual', ficha.mana_atual)
        ficha.save()
        return Response(self.get_serializer(ficha).data)

    @action(detail=True, methods=['post'])
    def update_stats(self, request, pk=None):
        ficha = self.get_object()
        for field in ('ca', 'cd', 'deslocamento', 'tamanho'):
            if field in request.data:
                setattr(ficha, field, request.data[field])
        ficha.save()
        return Response(self.get_serializer(ficha).data)


'''class MesaViewSet(viewsets.ModelViewSet):
    queryset = Mesa.objects.all()
    serializer_class = MesaSerializer
    # permission_classes = [permissions.IsAuthenticated]'''
