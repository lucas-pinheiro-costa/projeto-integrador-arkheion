from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

from .models import (
    Ficha, Pericia, Atributo, PericiaTreinada, AtributoFicha,
    Ataque, Classe, NivelClasseFicha, Origem, Raca, Habilidade, Divindade,
    Monstro, MonstroPericia, Mesa, MesaParticipante, MesaCombate # Novos modelos que podem ser usados aqui no futuro
)
from .serializers import (
    UserSerializer, FichaSerializer,
    PericiaTreinadaSerializer, AtributoFichaSerializer,
    # Aqui importaria outros serializers se criar ViewSets para eles no futuro
    # MonstroSerializer, MesaSerializer, MesaCombateSerializer
)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # permission_classes = [permissions.IsAuthenticated] # Lembre-se de descomentar em produção para proteção da API de usuários


class FichaViewSet(viewsets.ModelViewSet):
    # Otimizando a queryset para carregar todos os dados relacionados de uma vez
    # Usamos select_related para ForeignKeys e prefetch_related para ManyToMany e ForeignKeys reversas
    queryset = Ficha.objects.all().select_related(
        'dono', # Usuário dono da ficha
        'divindade' # A divindade associada à ficha
    ).prefetch_related(
        'racas', # Relação ManyToMany com Raca
        'origens', # Relação ManyToMany com Origem
        'habilidades', # Relação ManyToMany com Habilidade
        'ataques', # Relação ManyToMany com Ataque
        
        # Para os modelos 'through' (intermediários), precisamos ir um nível mais fundo
        # 'atributoficha_set' é o related_name padrão para a ForeignKey de Ficha em AtributoFicha
        'atributoficha_set__atributo', # Carrega AtributoFicha e o Atributo relacionado
        
        # 'periciatreinada_set' é o related_name padrão para a ForeignKey de Ficha em PericiaTreinada
        'periciatreinada_set__pericia', # Carrega PericiaTreinada e a Pericia relacionada
        'periciatreinada_set__atributo_chave__atributo', # Para o ManyToMany 'atributo_chave' dentro de PericiaTreinada, e o Atributo dentro dele
        
        # 'nivelclasseficha_set' é o related_name padrão para a ForeignKey de Ficha em NivelClasseFicha
        'nivelclasseficha_set__classe' # Carrega NivelClasseFicha e a Classe relacionada
    )
    serializer_class = FichaSerializer
    # permission_classes = [permissions.IsAuthenticated] # ESSENCIAL: Lembre-se de descomentar em produção para proteger os dados do usuário!

    def get_queryset(self):
        # Filtra as fichas pelo usuário logado
        # Se estiver usando autenticação (e tiver descomentado permission_classes),
        # self.request.user estará disponível e será o usuário logado.
        if self.request.user.is_authenticated:
            # Retorna a queryset otimizada, filtrada pelo dono
            return self.queryset.filter(dono=self.request.user)
        # Se o usuário não estiver autenticado, retorna uma queryset vazia para segurança
        return Ficha.objects.none()

    @action(detail=True, methods=['post'], url_path='update-resources')
    def update_resources(self, request, pk=None):
        ficha = self.get_object() # Obtém a ficha do usuário autenticado (graças ao get_queryset)
        data = request.data
        
        # Validar dados antes de atualizar é uma boa prática para garantir que os valores são inteiros, etc.
        # Por simplicidade, vamos apenas tentar converter para int e usar o valor atual como fallback
        vida_atual = data.get('vida_atual')
        mana_atual = data.get('mana_atual')

        if vida_atual is not None:
            try:
                ficha.vida_atual = int(vida_atual)
            except (ValueError, TypeError):
                return Response({"detail": "Vida atual deve ser um número inteiro."}, status=status.HTTP_400_BAD_REQUEST)
        
        if mana_atual is not None:
            try:
                ficha.mana_atual = int(mana_atual)
            except (ValueError, TypeError):
                return Response({"detail": "Mana atual deve ser um número inteiro."}, status=status.HTTP_400_BAD_REQUEST)
        
        ficha.save()
        # Retorna a ficha atualizada com o serializer completo
        return Response(self.get_serializer(ficha).data)

    @action(detail=True, methods=['post'], url_path='update-stats')
    def update_stats(self, request, pk=None):
        ficha = self.get_object() # Obtém a ficha do usuário autenticado
        # Lista de campos que esta ação pode atualizar
        fields_to_update = ['ca', 'cd', 'deslocamento', 'tamanho']
        updated = False # Flag para verificar se alguma atualização ocorreu
        
        for field in fields_to_update:
            if field in request.data:
                # Usa setattr para atualizar o campo do objeto Ficha dinamicamente
                setattr(ficha, field, request.data[field])
                updated = True
        
        if updated:
            ficha.save()
            # Retorna a ficha atualizada com o serializer completo
            return Response(self.get_serializer(ficha).data)
        
        # Se nenhum campo válido para atualização foi fornecido, retorna um erro
        return Response({"detail": "Nenhum campo válido para atualização (CA, CD, Deslocamento, Tamanho) fornecido."}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'], url_path='update-pericia-bonus')
    def update_pericia_bonus(self, request, pk=None):
        ficha = self.get_object() # Obtém a ficha do usuário autenticado
        pericia_id = request.data.get('pericia_id')
        bonus_adicional = request.data.get('bonus_adicional')

        if not pericia_id or bonus_adicional is None:
            return Response({"detail": "pericia_id e bonus_adicional são obrigatórios."}, status=status.HTTP_400_BAD_REQUEST)

        # Busca a instância de PericiaTreinada para a ficha e perícia fornecidas
        # Use get_object_or_404 para retornar 404 se não encontrar
        pericia_treinada = get_object_or_404(PericiaTreinada, ficha=ficha, pericia__id=pericia_id)
        
        try:
            # Converte o bônus adicional para inteiro
            pericia_treinada.bonus_adicional = int(bonus_adicional)
        except (ValueError, TypeError):
            return Response({"detail": "Bônus adicional deve ser um número inteiro."}, status=status.HTTP_400_BAD_REQUEST)
        
        pericia_treinada.save()

        # Recalcula e retorna o valor da perícia atualizado
        # Usamos PericiaTreinadaSerializer para serializar apenas a perícia treinada atualizada
        serializer = PericiaTreinadaSerializer(pericia_treinada)
        return Response({
            "status": "success",
            "valor": pericia_treinada.calcularValor(), # Retorna o valor calculado
            "data": serializer.data # Retorna os dados completos da perícia treinada
        }, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], url_path='update-pericia-atributo')
    def update_pericia_atributo(self, request, pk=None):
        ficha = self.get_object() # Obtém a ficha do usuário autenticado
        pericia_id = request.data.get('pericia_id')
        atributo_id = request.data.get('atributo_id') # Esperamos o ID do Atributo (não AtributoFicha)

        if not pericia_id or not atributo_id:
            return Response({"detail": "pericia_id e atributo_id são obrigatórios."}, status=status.HTTP_400_BAD_REQUEST)

        # Busca a instância de PericiaTreinada para a ficha e perícia fornecidas
        pericia_treinada = get_object_or_404(PericiaTreinada, ficha=ficha, pericia__id=pericia_id)
        
        # Encontra a instância de AtributoFicha correspondente ao atributo_id fornecido para esta ficha
        # Isso garante que o atributo chave está relacionado à ficha correta
        atributo_ficha_obj = get_object_or_404(AtributoFicha, ficha=ficha, atributo__id=atributo_id)
        
        # Atualiza o ManyToManyField 'atributo_chave'. Como é um M2M, set() espera uma lista.
        # Definimos que 'atributo_chave' terá apenas o atributo_ficha_obj fornecido.
        pericia_treinada.atributo_chave.set([atributo_ficha_obj])
        pericia_treinada.save()

        serializer = PericiaTreinadaSerializer(pericia_treinada)
        return Response({
            "status": "success",
            "valor": pericia_treinada.calcularValor(),
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], url_path='update-pericia-treino')
    def update_pericia_treino(self, request, pk=None):
        ficha = self.get_object() # Obtém a ficha do usuário autenticado
        pericia_id = request.data.get('pericia_id')
        treinado = request.data.get('treinado')

        if not pericia_id or treinado is None:
            return Response({"detail": "pericia_id e treinado são obrigatórios."}, status=status.HTTP_400_BAD_REQUEST)

        pericia_treinada = get_object_or_404(PericiaTreinada, ficha=ficha, pericia__id=pericia_id)
        
        # O valor 'treinado' pode vir como string ('true', 'false') do JS, então converta para booleano
        if isinstance(treinado, str):
            treinado = treinado.lower() == 'true'
        
        pericia_treinada.treinado = treinado
        pericia_treinada.save()

        serializer = PericiaTreinadaSerializer(pericia_treinada)
        return Response({
            "status": "success",
            "valor": pericia_treinada.calcularValor(),
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    # --- Ações para Subir de Nível ---
    # Esta ação simula a lógica de subir de nível para uma ficha.
    @action(detail=True, methods=['post'], url_path='subir-nivel')
    def subir_nivel(self, request, pk=None):
        ficha = self.get_object()
        
        ficha.subirUmNivel() # Chama o método do modelo para subir de nível
        ficha.save()
        
        # Retorna a ficha atualizada para o frontend
        return Response(self.get_serializer(ficha).data, status=status.HTTP_200_OK)

    # Exemplo de ação para setar nível (se necessário para algum caso de uso)
    @action(detail=True, methods=['post'], url_path='setar-nivel')
    def setar_nivel(self, request, pk=None):
        ficha = self.get_object()
        novo_nivel = request.data.get('nivel')

        if novo_nivel is None:
            return Response({"detail": "O campo 'nivel' é obrigatório."}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            novo_nivel = int(novo_nivel)
            if novo_nivel < 0:
                raise ValueError("Nível não pode ser negativo.")
        except (ValueError, TypeError):
            return Response({"detail": "Nível deve ser um número inteiro positivo."}, status=status.HTTP_400_BAD_REQUEST)
        
        ficha.setarNivel(novo_nivel) # Chama o método do modelo
        ficha.save()
        
        return Response(self.get_serializer(ficha).data, status=status.HTTP_200_OK)


# --- ViewSets para Monstros e Mesas (serão adicionados em arquivos separados no futuro) ---

# class MonstroViewSet(viewsets.ModelViewSet):
#     queryset = Monstro.objects.all().select_related('dono').prefetch_related(
#         'habilidades', 'ataques',
#         'atributoficha_set__atributo',
#         'monstropericia_set__pericia',
#         'monstropericia_set__atributo_chave__atributo',
#     )
#     serializer_class = MonstroSerializer
#     # permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         if self.request.user.is_authenticated:
#             return self.queryset.filter(dono=self.request.user)
#         return Monstro.objects.none()

# class MesaViewSet(viewsets.ModelViewSet):
#     queryset = Mesa.objects.all().select_related('dono').prefetch_related(
#         'participante',
#         'mesa_jogador__jogador', # Detalhes do jogador através do through model MesaParticipante
#         'mesa_jogador__ficha', # Detalhes da ficha através do through model MesaParticipante
#     )
#     serializer_class = MesaSerializer
#     # permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         if self.request.user.is_authenticated:
#             # Retorna mesas onde o usuário é dono ou participante
#             return self.queryset.filter(Q(dono=self.request.user) | Q(participante=self.request.user)).distinct()
#         return Mesa.objects.none()

# class MesaCombateViewSet(viewsets.ModelViewSet):
#     queryset = MesaCombate.objects.all().select_related('mesa').prefetch_related('monstros')
#     serializer_class = MesaCombateSerializer
#     # permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         if self.request.user.is_authenticated:
#             # Permite acesso ao combate se o usuário for dono da mesa ou participante
#             return self.queryset.filter(mesa__dono=self.request.user) # | Q(mesa__participante=self.request.user)
#         return MesaCombate.objects.none()