from django.contrib.auth.models import User
from rest_framework import serializers
from .models import (
    Ficha, Pericia, Atributo, PericiaTreinada, AtributoFicha,
    Ataque, Classe, NivelClasseFicha, Origem, Raca, Habilidade, Divindade,
    Monstro, MonstroPericia, Mesa, MesaParticipante, MesaCombate
)

# --- Serializers para modelos base/relacionados ---

class AtributoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Atributo
        fields = ['id', 'nome', 'ordem']

class PericiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pericia
        fields = ['id', 'nome', 'requer_treino']

class RacaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Raca
        fields = ['id', 'nome', 'descricao', 'poderes_concedidos_raca', 'homebrew']

class OrigemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Origem
        fields = ['id', 'nome', 'descricao', 'poderes_concedidos_origem', 'homebrew']

class ClasseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classe
        fields = [
            'id', 'nome', 'descricao', 'proficiencia', 'vida_base', 'vida_por_nivel',
            'mana_base', 'mana_por_nivel', 'pericias_treinadas', 'pericias_para_escolher',
            'homebrew'
        ]

class AtaqueSerializer(serializers.ModelSerializer):
    tipo_dano_display = serializers.CharField(source='get_tipo_dano_display', read_only=True) # Exibir nome completo do tipo de dano
    pericia = PericiaSerializer(read_only=True) # Aninhar a perícia para ver detalhes

    class Meta:
        model = Ataque
        fields = [
            'id', 'nome', 'descricao', 'dano', 'tipo_dano', 'tipo_dano_display',
            'pericia', 'resistencia', 'homebrew'
        ]

class HabilidadeSerializer(serializers.ModelSerializer):
    origem_display = serializers.CharField(source='get_origem_display', read_only=True) # Exibir nome completo da origem
    '''
    raca_pers = RacaSerializer(read_only=True) # Aninhar raça de origem, se houver
    origem_pers = OrigemSerializer(read_only=True) # Aninhar origem de origem, se houver
    classe_pers = ClasseSerializer(read_only=True) # Aninhar classe de origem, se houver
    '''
    
    class Meta:
        model = Habilidade
        fields = [
            'id', 'nome', 'descricao', 'origem', 'origem_display', 'ativo',
            'nivel_habilidade', 'raca_pers', 'origem_pers', 'classe_pers',
            'homebrew'
        ]

class DivindadeSerializer(serializers.ModelSerializer):
    #poderes_concedidos_divindade = HabilidadeSerializer(many=True, read_only=True) # Se quiser aninhar as habilidades da divindade

    class Meta:
        model = Divindade
        fields = [
            'id', 'nome', 'descricao', 'obrigacoes', 'restrições', 'simbolo',
            'homebrew'
            # 'poderes_concedidos_divindade' # Descomentar se quiser aninhar as habilidades
        ]

# --- Serializers para os modelos "through" (intermediários) ---

class AtributoFichaSerializer(serializers.ModelSerializer):
    atributo = AtributoSerializer(read_only=True)
    
    class Meta:
        model = AtributoFicha
        fields = ['id', 'atributo', 'valor']

class PericiaTreinadaSerializer(serializers.ModelSerializer):
    pericia = PericiaSerializer(read_only=True)
    atributo_chave = AtributoFichaSerializer(many=True, read_only=True)
    
    valor_calculado = serializers.SerializerMethodField() # Campo calculado

    class Meta:
        model = PericiaTreinada
        fields = ['id', 'pericia', 'treinado', 'bonus_adicional', 'atributo_chave', 'valor_calculado']

    def get_valor_calculado(self, obj):
        return obj.calcularValor()

class NivelClasseFichaSerializer(serializers.ModelSerializer):
    classe = ClasseSerializer(read_only=True)

    class Meta:
        model = NivelClasseFicha
        fields = ['id', 'classe', 'nivel']


# --- Serializer principal da Ficha ---

class FichaSerializer(serializers.ModelSerializer):
    # Relacionamentos Many-to-Many via 'through'
    atributos_ficha = AtributoFichaSerializer(source='atributoficha_set', many=True, read_only=True)
    pericias_treinadas = PericiaTreinadaSerializer(source='periciatreinada_set', many=True, read_only=True)
    niveis_classes = NivelClasseFichaSerializer(source='nivelclasseficha_set', many=True, read_only=True)
    
    # Relacionamentos Many-to-Many diretos
    racas = RacaSerializer(many=True, read_only=True)
    origens = OrigemSerializer(many=True, read_only=True)
    habilidades = HabilidadeSerializer(many=True, read_only=True)
    ataques = AtaqueSerializer(many=True, read_only=True)
    
    # ForeignKey (Divindade)
    divindade = DivindadeSerializer(read_only=True)
    divindade_display = serializers.CharField(source='get_divindade_display', read_only=True) # Manter para compatibilidade/legibilidade

    # Campos calculados (chamando métodos do modelo Ficha)
    vida_maxima_calculada = serializers.SerializerMethodField()
    mana_maxima_calculada = serializers.SerializerMethodField()

    class Meta:
        model = Ficha
        fields = [
            'id', 'dono', 'nome', 'imagem', 'nivel', 'cd', 'ca',
            'vida_atual', 'mana_atual', 'exp', 'deslocamento', 'tamanho',
            'divindade', 'divindade_display',
            'vida_maxima_calculada', 'mana_maxima_calculada',
            'atributos_ficha', 'pericias_treinadas', 'niveis_classes',
            'racas', 'origens', 'habilidades', 'ataques',
        ]
        read_only_fields = ['dono', 'nivel', 'divindade', 'divindade_display',
                            'vida_maxima_calculada', 'mana_maxima_calculada', 'exp']

    def get_vida_maxima_calculada(self, obj):
        # Garante que o método calcularVida lida com o caso de ficha sem classes/atributos para evitar erros
        return obj.calcularVida()

    def get_mana_maxima_calculada(self, obj):
        # Garante que o método calcularMana lida com o caso de ficha sem classes para evitar erros
        return obj.calcularMana()

# --- Serializer para o modelo User ---

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']




# --- Serializers para Monstros (se precisar de uma API para eles) ---

class MonstroPericiaSerializer(serializers.ModelSerializer):
    pericia = PericiaSerializer(read_only=True)
    atributo_chave = AtributoFichaSerializer(many=True, read_only=True) # Assumindo que AtributoFicha é aplicável a monstros

    class Meta:
        model = MonstroPericia
        fields = ['id', 'pericia', 'atributo_chave']

class MonstroSerializer(serializers.ModelSerializer):
    atributos_monstro = AtributoFichaSerializer(source='atributoficha_set', many=True, read_only=True) # Reutilizando AtributoFichaSerializer
    habilidades = HabilidadeSerializer(many=True, read_only=True)
    ataques = AtaqueSerializer(many=True, read_only=True)
    pericias_monstro = MonstroPericiaSerializer(source='monstropericia_set', many=True, read_only=True) # Usando MonstroPericiaSerializer

    class Meta:
        model = Monstro
        fields = [
            'id', 'dono', 'nome', 'nivel', 'nd', 'cd', 'ca',
            'vida', 'mana', 'deslocamento', 'tamanho',
            'atributos_monstro', 'habilidades', 'ataques', 'pericias_monstro'
        ]
        read_only_fields = ['dono', 'nivel', 'nd']




# --- Serializers para Mesa (se precisar de uma API para elas) ---

class MesaParticipanteSerializer(serializers.ModelSerializer):
    jogador = UserSerializer(read_only=True) # Aninha o usuário
    ficha = FichaSerializer(read_only=True) # Aninha a ficha do participante (pode ser um resumo se for muito grande)
    tipo_display = serializers.CharField(source='get_tipo_display', read_only=True)

    class Meta:
        model = MesaParticipante
        fields = ['id', 'mesa', 'jogador', 'tipo', 'tipo_display', 'data_entrada', 'data_saida', 'iniciativa', 'ficha']
        read_only_fields = ['data_entrada', 'data_saida']

class MesaSerializer(serializers.ModelSerializer):
    participantes_mesa = MesaParticipanteSerializer(source='mesa_jogador', many=True, read_only=True) # Usando related_name 'mesa_jogador'
    # monstros = MonstroSerializer(many=True, read_only=True) # Se quiser aninhar monstros no serializer de mesa

    class Meta:
        model = Mesa
        fields = [
            'id', 'dono', 'nome', 'descricao', 'data_criacao',
            'participantes_mesa', # 'monstros' # Descomentar se quiser aninhar monstros na mesa
        ]
        read_only_fields = ['dono', 'data_criacao']

class MesaCombateSerializer(serializers.ModelSerializer):
    mesa = MesaSerializer(read_only=True) # Aninha a mesa
    monstros = MonstroSerializer(many=True, read_only=True) # Aninha os monstros do combate

    class Meta:
        model = MesaCombate
        fields = ['id', 'mesa', 'turno_atual', 'monstros']