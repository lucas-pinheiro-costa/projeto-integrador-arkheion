from django.contrib.auth.models import User
from rest_framework import serializers
from .models import (
    Ficha, Pericia, Atributo, PericiaTreinada, AtributoFicha,
    Ataque, Classe, NivelClasseFicha, Origem, Raca, Habilidade
)

class AtributoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Atributo
        fields = ['nome']

class PericiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pericia
        fields = ['nome', 'requer_treino']

class RacaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Raca
        fields = ['nome', 'descricao']

class OrigemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Origem
        fields = ['nome', 'descricao']

class ClasseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classe
        fields = ['nome', 'descricao', 'proficiencia']

class AtaqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ataque
        fields = '__all__'

class HabilidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habilidade
        fields = '__all__'


# Serializers para os modelos "through" (intermediários)

class AtributoFichaSerializer(serializers.ModelSerializer):
    atributo = AtributoSerializer(read_only=True)
    class Meta:
        model = AtributoFicha
        fields = ['atributo', 'valor']

class PericiaTreinadaSerializer(serializers.ModelSerializer):
    pericia = PericiaSerializer(read_only=True)
    # atributo_chave pode ser um ManyToManyField, então precisa de um list de serializers ou um StringRelatedField
    atributo_chave = AtributoSerializer(many=True, read_only=True)
    valor_calculado = serializers.SerializerMethodField()

    class Meta:
        model = PericiaTreinada
        fields = ['pericia', 'treinado', 'bonus_adicional', 'atributo_chave', 'valor_calculado']

    def get_valor_calculado(self, obj):
        # Chama o método calcularValor do modelo PericiaTreinada
        return obj.calcularValor()

class NivelClasseFichaSerializer(serializers.ModelSerializer):
    classe = ClasseSerializer(read_only=True)
    class Meta:
        model = NivelClasseFicha
        fields = ['classe', 'nivel']


# Serializer principal da Ficha

class FichaSerializer(serializers.ModelSerializer):
    atributos_ficha = AtributoFichaSerializer(source='atributoficha_set', many=True, read_only=True)
    pericias_treinadas = PericiaTreinadaSerializer(source='periciatreinada_set', many=True, read_only=True)
    niveis_classes = NivelClasseFichaSerializer(source='nivelclasseficha_set', many=True, read_only=True)
    racas = RacaSerializer(many=True, read_only=True)
    origens = OrigemSerializer(many=True, read_only=True)
    habilidades = HabilidadeSerializer(many=True, read_only=True)
    ataques = AtaqueSerializer(many=True, read_only=True)
    # Campo para o nome da divindade, usando get_FOO_display() do modelo
    divindade_display = serializers.CharField(source='get_divindade_display', read_only=True)

    class Meta:
        model = Ficha
        fields = [
            'id', 'dono', 'nome', 'nivel', 'divindade', 'divindade_display',
            'cd', 'ca', 'vida_atual', 'mana_atual', 'exp',
            'deslocamento', 'tamanho',
            'atributos_ficha', 'pericias_treinadas', 'niveis_classes', # Relacionamentos Many-to-Many via 'through'
            'racas', 'origens', 'habilidades', 'ataques' # Relacionamentos Many-to-Many diretos
        ]
        read_only_fields = ['dono', 'nivel', 'divindade_display']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']