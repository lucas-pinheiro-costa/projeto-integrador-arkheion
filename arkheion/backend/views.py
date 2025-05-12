from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

from .models import (
    Ficha, Pericia, PericiaTreinada, Classe, Ataque,
    Atributo, AtributoFicha, Origem, Raca, Habilidade,
    NivelClasseFicha
)
from .serializers import (
    UserSerializer, FichaSerializer, PericiaSerializer, PericiaTreinadaSerializer,
    ClasseSerializer, AtaqueSerializer, AtributoSerializer, AtributoFichaSerializer,
    OrigemSerializer, RacaSerializer, HabilidadeSerializer, NivelClasseFichaSerializer
)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class FichaViewSet(viewsets.ModelViewSet):
    queryset = Ficha.objects.all()
    serializer_class = FichaSerializer
    permission_classes = [permissions.IsAuthenticated]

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


class PericiaViewSet(viewsets.ModelViewSet):
    queryset = Pericia.objects.all()
    serializer_class = PericiaSerializer
    permission_classes = [permissions.IsAuthenticated]


class PericiaTreinadaViewSet(viewsets.ModelViewSet):
    queryset = PericiaTreinada.objects.all()
    serializer_class = PericiaTreinadaSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def update_bonus(self, request, pk=None):
        pericia = self.get_object()
        pericia.bonus_adicional = request.data.get('bonus', pericia.bonus_adicional)
        pericia.save()
        return Response(self.get_serializer(pericia).data)

    @action(detail=True, methods=['post'])
    def toggle_trained(self, request, pk=None):
        pericia = self.get_object()
        pericia.treinado = request.data.get('treinado', pericia.treinado)
        pericia.save()
        return Response(self.get_serializer(pericia).data)


class ClasseViewSet(viewsets.ModelViewSet):
    queryset = Classe.objects.all()
    serializer_class = ClasseSerializer
    permission_classes = [permissions.IsAuthenticated]


class AtaqueViewSet(viewsets.ModelViewSet):
    queryset = Ataque.objects.all()
    serializer_class = AtaqueSerializer
    permission_classes = [permissions.IsAuthenticated]


class AtributoViewSet(viewsets.ModelViewSet):
    queryset = Atributo.objects.all()
    serializer_class = AtributoSerializer
    permission_classes = [permissions.IsAuthenticated]


class AtributoFichaViewSet(viewsets.ModelViewSet):
    queryset = AtributoFicha.objects.all()
    serializer_class = AtributoFichaSerializer
    permission_classes = [permissions.IsAuthenticated]


class OrigemViewSet(viewsets.ModelViewSet):
    queryset = Origem.objects.all()
    serializer_class = OrigemSerializer
    permission_classes = [permissions.IsAuthenticated]


class RacaViewSet(viewsets.ModelViewSet):
    queryset = Raca.objects.all()
    serializer_class = RacaSerializer
    permission_classes = [permissions.IsAuthenticated]


class HabilidadeViewSet(viewsets.ModelViewSet):
    queryset = Habilidade.objects.all()
    serializer_class = HabilidadeSerializer
    permission_classes = [permissions.IsAuthenticated]


class NivelClasseFichaViewSet(viewsets.ModelViewSet):
    queryset = NivelClasseFicha.objects.all()
    serializer_class = NivelClasseFichaSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def level_up(self, request, pk=None):
        nivel = self.get_object()
        nivel.nivel += 1
        nivel.save()
        ficha = nivel.ficha
        ficha.nivel += 1
        ficha.save()
        return Response(self.get_serializer(nivel).data)
