from django.shortcuts import render
from rest_framework import viewsets
from .models import (
    Pericia, Atributo, PericiaTreinada, AtributoFicha, Ataque, Classe,
    NivelClasseFicha, Origem, Raca, Habilidade, Ficha
)
from .serializers import (
    PericiaSerializer, AtributoSerializer, PericiaTreinadaSerializer, AtributoFichaSerializer,
    AtaqueSerializer, ClasseSerializer, NivelClasseFichaSerializer, OrigemSerializer,
    RacaSerializer, HabilidadeSerializer, FichaSerializer
)

class PericiaViewSet(viewsets.ModelViewSet):
    queryset = Pericia.objects.all()
    serializer_class = PericiaSerializer

class AtributoViewSet(viewsets.ModelViewSet):
    queryset = Atributo.objects.all()
    serializer_class = AtributoSerializer

class PericiaTreinadaViewSet(viewsets.ModelViewSet):
    queryset = PericiaTreinada.objects.all()
    serializer_class = PericiaTreinadaSerializer

class AtributoFichaViewSet(viewsets.ModelViewSet):
    queryset = AtributoFicha.objects.all()
    serializer_class = AtributoFichaSerializer

class AtaqueViewSet(viewsets.ModelViewSet):
    queryset = Ataque.objects.all()
    serializer_class = AtaqueSerializer

class ClasseViewSet(viewsets.ModelViewSet):
    queryset = Classe.objects.all()
    serializer_class = ClasseSerializer

class NivelClasseFichaViewSet(viewsets.ModelViewSet):
    queryset = NivelClasseFicha.objects.all()
    serializer_class = NivelClasseFichaSerializer

class OrigemViewSet(viewsets.ModelViewSet):
    queryset = Origem.objects.all()
    serializer_class = OrigemSerializer

class RacaViewSet(viewsets.ModelViewSet):
    queryset = Raca.objects.all()
    serializer_class = RacaSerializer

class HabilidadeViewSet(viewsets.ModelViewSet):
    queryset = Habilidade.objects.all()
    serializer_class = HabilidadeSerializer

class FichaViewSet(viewsets.ModelViewSet):
    queryset = Ficha.objects.all()
    serializer_class = FichaSerializer
