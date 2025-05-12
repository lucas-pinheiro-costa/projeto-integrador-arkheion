from django.contrib.auth.models import User
from rest_framework import serializers
from .models import (
    Pericia, Atributo, PericiaTreinada, AtributoFicha, Ataque, Classe,
    NivelClasseFicha, Origem, Raca, Habilidade, Ficha
)

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'is_active', 'date_joined']

class PericiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pericia
        fields = '__all__'

class AtributoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Atributo
        fields = '__all__'

class PericiaTreinadaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PericiaTreinada
        fields = '__all__'

class AtributoFichaSerializer(serializers.ModelSerializer):
    class Meta:
        model = AtributoFicha
        fields = '__all__'

class AtaqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ataque
        fields = '__all__'

class ClasseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classe
        fields = '__all__'

class NivelClasseFichaSerializer(serializers.ModelSerializer):
    class Meta:
        model = NivelClasseFicha
        fields = '__all__'

class OrigemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Origem
        fields = '__all__'

class RacaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Raca
        fields = '__all__'

class HabilidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habilidade
        fields = '__all__'

class FichaSerializer(serializers.ModelSerializer):
    atributos = AtributoFichaSerializer(many=True, read_only=True)
    habilidades = HabilidadeSerializer(many=True, read_only=True)
    racas = RacaSerializer(many=True, read_only=True)
    origens = OrigemSerializer(many=True, read_only=True)
    classes = NivelClasseFichaSerializer(many=True, read_only=True)
    ataques = AtaqueSerializer(many=True, read_only=True)
    pericias = PericiaTreinadaSerializer(many=True, read_only=True)

    class Meta:
        model = Ficha
        fields = '__all__'