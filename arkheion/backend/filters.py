from django_filters import rest_framework as filters
from .models import Ficha, Classe, Raca, Origem, Divindade, Monstro


class FichaFilter(filters.FilterSet):
    """
    Filtro para o modelo Ficha.
    """
    nome = filters.CharFilter(lookup_expr='icontains')
    nivel_min = filters.NumberFilter(field_name='nivel', lookup_expr='gte')
    nivel_max = filters.NumberFilter(field_name='nivel', lookup_expr='lte')
    
    # Filtros por relacionamentos
    classe = filters.ModelMultipleChoiceFilter(
        field_name='classes',
        queryset=Classe.objects.all(),
    )
    
    raca = filters.ModelMultipleChoiceFilter(
        field_name='racas',
        queryset=Raca.objects.all(),
    )
    
    origem = filters.ModelMultipleChoiceFilter(
        field_name='origens',
        queryset=Origem.objects.all(),
    )
    
    divindade = filters.ModelChoiceFilter(
        queryset=Divindade.objects.all(),
    )
    
    class Meta:
        model = Ficha
        fields = ['nome', 'nivel', 'classe', 'raca', 'origem', 'divindade']


class MonstroFilter(filters.FilterSet):
    """
    Filtro para o modelo Monstro.
    """
    nome = filters.CharFilter(lookup_expr='icontains')
    nivel_min = filters.NumberFilter(field_name='nivel', lookup_expr='gte')
    nivel_max = filters.NumberFilter(field_name='nivel', lookup_expr='lte')
    nd_min = filters.NumberFilter(field_name='nd', lookup_expr='gte')
    nd_max = filters.NumberFilter(field_name='nd', lookup_expr='lte')
    tamanho = filters.CharFilter(lookup_expr='iexact')
    
    class Meta:
        model = Monstro
        fields = ['nome', 'nivel', 'nd', 'tamanho']
