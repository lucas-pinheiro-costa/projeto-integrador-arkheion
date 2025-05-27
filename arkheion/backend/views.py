
# Considerar a remoção de alguns métodos que haviam no serializers.py! Conferir com os demais arquivos!

from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

from .models import (
    Ficha, Pericia, Atributo, PericiaTreinada, AtributoFicha,
    Ataque, Classe, NivelClasseFicha, Origem, Raca, Habilidade
)
from .serializers import (
    UserSerializer, FichaSerializer,
    PericiaTreinadaSerializer, AtributoFichaSerializer # Importar os serializers necessários para as ações
)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # permission_classes = [permissions.IsAuthenticated]


class FichaViewSet(viewsets.ModelViewSet):
    # Otimizando a queryset para carregar todos os dados relacionados de uma vez
    queryset = Ficha.objects.all().select_related('dono').prefetch_related( #
        'racas', 'origens', 'habilidades', 'ataques', # ManyToMany diretos
        'atributoficha_set__atributo', # ManyToMany via 'through' para Atributos
        'periciatreinada_set__pericia', # ManyToMany via 'through' para Pericias
        'periciatreinada_set__atributo_chave__atributo', # Atributo da PericiaTreinada
        'nivelclasseficha_set__classe' # ManyToMany via 'through' para Classes
    )
    serializer_class = FichaSerializer
    # permission_classes = [permissions.IsAuthenticated] # Lembre-se de descomentar em produção

    def get_queryset(self):
        # Filtra as fichas pelo usuário logado
        # Se você estiver usando autenticação, self.request.user estará disponível
        if self.request.user.is_authenticated:
            return self.queryset.filter(dono=self.request.user)
        return Ficha.objects.none() # Retorna queryset vazia se não autenticado

    @action(detail=True, methods=['post'], url_path='update-resources')
    def update_resources(self, request, pk=None):
        ficha = self.get_object()
        data = request.data
        # Validar dados antes de atualizar é uma boa prática
        vida_atual = data.get('vida_atual')
        mana_atual = data.get('mana_atual')

        if vida_atual is not None:
            ficha.vida_atual = vida_atual
        if mana_atual is not None:
            ficha.mana_atual = mana_atual
        
        ficha.save()
        return Response(self.get_serializer(ficha).data)

    @action(detail=True, methods=['post'], url_path='update-stats')
    def update_stats(self, request, pk=None):
        ficha = self.get_object()
        # Campos que podem ser atualizados em 'update_stats'
        fields_to_update = ['ca', 'cd', 'deslocamento', 'tamanho']
        updated = False
        for field in fields_to_update:
            if field in request.data:
                setattr(ficha, field, request.data[field])
                updated = True
        
        if updated:
            ficha.save()
            return Response(self.get_serializer(ficha).data)
        return Response({"detail": "Nenhum campo válido para atualização fornecido."}, status=status.HTTP_400_BAD_REQUEST)

    # Novo endpoint para atualizar o bônus adicional de uma perícia
    @action(detail=True, methods=['post'], url_path='update-pericia-bonus')
    def update_pericia_bonus(self, request, pk=None):
        ficha = self.get_object()
        pericia_id = request.data.get('pericia_id')
        bonus_adicional = request.data.get('bonus_adicional')

        if not pericia_id or bonus_adicional is None:
            return Response({"detail": "pericia_id e bonus_adicional são obrigatórios."}, status=status.HTTP_400_BAD_REQUEST)

        pericia_treinada = get_object_or_404(PericiaTreinada, ficha=ficha, pericia__id=pericia_id)
        pericia_treinada.bonus_adicional = bonus_adicional
        pericia_treinada.save()

        # Recalcula e retorna o valor da perícia
        serializer = PericiaTreinadaSerializer(pericia_treinada)
        return Response({"status": "success", "valor": pericia_treinada.calcularValor(), "data": serializer.data})

    # Novo endpoint para atualizar o atributo chave de uma perícia
    @action(detail=True, methods=['post'], url_path='update-pericia-atributo')
    def update_pericia_atributo(self, request, pk=None):
        ficha = self.get_object()
        pericia_id = request.data.get('pericia_id')
        atributo_id = request.data.get('atributo_id') # Esperamos o ID do atributo

        if not pericia_id or not atributo_id:
            return Response({"detail": "pericia_id e atributo_id são obrigatórios."}, status=status.HTTP_400_BAD_REQUEST)

        pericia_treinada = get_object_or_404(PericiaTreinada, ficha=ficha, pericia__id=pericia_id)
        atributo_ficha = get_object_or_404(AtributoFicha, ficha=ficha, atributo__id=atributo_id)
        
        pericia_treinada.atributo_chave.set([atributo_ficha]) # Define o novo atributo chave
        pericia_treinada.save()

        serializer = PericiaTreinadaSerializer(pericia_treinada)
        return Response({"status": "success", "valor": pericia_treinada.calcularValor(), "data": serializer.data})

    # Novo endpoint para atualizar o status de treinamento de uma perícia
    @action(detail=True, methods=['post'], url_path='update-pericia-treino')
    def update_pericia_treino(self, request, pk=None):
        ficha = self.get_object()
        pericia_id = request.data.get('pericia_id')
        treinado = request.data.get('treinado')

        if not pericia_id or treinado is None:
            return Response({"detail": "pericia_id e treinado são obrigatórios."}, status=status.HTTP_400_BAD_REQUEST)

        pericia_treinada = get_object_or_404(PericiaTreinada, ficha=ficha, pericia__id=pericia_id)
        pericia_treinada.treinado = treinado
        pericia_treinada.save()

        serializer = PericiaTreinadaSerializer(pericia_treinada)
        return Response({"status": "success", "valor": pericia_treinada.calcularValor(), "data": serializer.data})