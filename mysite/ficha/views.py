from django.shortcuts import render,get_object_or_404,redirect
from django.views import View
from django.contrib import messages
from django.core.exceptions import ValidationError
from .models import Pericia, PericiaTreinada, Classe, Ataque, Atributo, AtributoFicha, Origem, Raca, Habilidade, Ficha, Usuario

# Create your views here.

class PersonagensView(View):
    def get(self, request, *args, **kwargs):
        query = request.GET.get('q', '')  # Obtém o valor do campo de busca
        if query:
            fichas = Ficha.objects.filter(nome__icontains=query).order_by('-id')
        else:
            fichas = Ficha.objects.all().order_by('-id')  # Depois alterar para apenas os do usuário logado
        
        context = {'fichas': fichas, 'query': query}
        return render(request, 'personagens.html', context)

class FichaDeleteView(View):
    def post(self, request, pk, *args, **kwargs):
        ficha = get_object_or_404(Ficha, pk=pk)
        ficha.delete()
        messages.success(request, "Ficha excluída com sucesso.")
        return redirect('personagens')  # Redireciona de volta para a lista de fichas
    
class FichaCombateView(View):
    def get(self, request, ficha_id, *args, **kwargs): # Usar 'ficha_id' aqui
        ficha = get_object_or_404(Ficha, pk=ficha_id) # Obter a ficha pelo 'ficha_id'
        
        query = request.GET.get('q', '')  # Captura o parâmetro de busca
        if query:
            # Filtra os ataques pela busca no nome
            ataques = ficha.ataques.filter(nome__icontains=query).order_by('nome')
        else:
            # Se não houver busca, mostra todos os ataques
            ataques = ficha.ataques.all().order_by('nome')
        
        context = {'ficha': ficha, 'ataques': ataques, 'query': query}
        return render(request, 'ficha/ficha_combate.html', context)
    
class FichaHabilidadesView(View):
    def get(self, request, ficha_id, *args, **kwargs): # Usar 'ficha_id' aqui
        ficha = get_object_or_404(Ficha, pk=ficha_id) # Obter a ficha pelo 'ficha_id'
        
        query = request.GET.get('q', '')  # Captura o parâmetro de busca
        if query:
            # Filtra as habilidades pela busca no nome
            habilidades = ficha.habilidades.filter(nome__icontains=query).order_by('nome')
        else:
            # Se não houver busca, mostra todas as habilidades
            habilidades = ficha.habilidades.all().order_by('nome')
        
        context = {'ficha': ficha, 'habilidades': habilidades, 'query': query}
        return render(request, 'ficha/ficha_habilidades.html', context)

class IndexView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'index.html')
    
