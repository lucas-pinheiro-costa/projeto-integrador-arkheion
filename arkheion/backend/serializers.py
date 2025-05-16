from django.contrib.auth.models import User
from rest_framework import serializers
from .models import (
    Ficha
    # Mesa
)

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

class FichaSerializer(serializers.ModelSerializer):
    '''atributos = AtributoFichaSerializer(many=True, read_only=True)
    habilidades = HabilidadeSerializer(many=True, read_only=True)
    racas = RacaSerializer(many=True, read_only=True)
    origens = OrigemSerializer(many=True, read_only=True)
    classes = NivelClasseFichaSerializer(many=True, read_only=True)
    ataques = AtaqueSerializer(many=True, read_only=True)
    pericias = PericiaTreinadaSerializer(many=True, read_only=True)'''

    class Meta:
        model = Ficha
        fields = '__all__'

'''
class MesaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mesa
        fields = '__all__'
'''