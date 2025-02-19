from django.shortcuts import render,get_object_or_404,redirect
from django.views import View
from django.contrib import messages
from django.core.exceptions import ValidationError
from .models import Pericia, PericiaTreinada, Classe, Ataque, Atributo, AtributoFicha, Origem, Raca, Habilidade, Ficha, Usuario, NivelClasseFicha
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json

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
    
class CriarFichaView(View):
    def get(self, request, *args, **kwargs):
        context = {
            "racas": Raca.objects.all(),
            "origens": Origem.objects.all(),
            "classes": Classe.objects.all(),
            "atributos": Atributo.objects.all(),
            "pericias": Pericia.objects.all(),
            "divindades": Ficha.DIVINDADES,
        }
        return render(request, "editar/criar_ficha.html", context)

    def post(self, request, *args, **kwargs):
        nome = request.POST.get("nome")
        nivel = request.POST.get("nivel", 1)
        divindade = request.POST.get("divindade")
        raca = Raca.objects.get(id=request.POST.get("raca"))
        origem = Origem.objects.get(id=request.POST.get("origem"))
        classe = Classe.objects.get(id=request.POST.get("classe"))
        
        #Criar a ficha no banco de dados
        ficha = Ficha.objects.create(
            nome=nome,
            nivel=nivel,
            divindade=divindade,
        )
        
        #Definir relações ManyToMany
        ficha.racas.set([raca])
        ficha.origens.set([origem])
        ficha.classes.set([classe])

        #Associar atributos à ficha
        for atributo in Atributo.objects.all():
            valor = request.POST.get(f"atributo_{atributo.id}", 1)
            AtributoFicha.objects.create(ficha=ficha, atributo=atributo, valor=int(valor))

        #Associar perícias treinadas à ficha
        pericias_treinadas_ids = request.POST.getlist("pericias")
        for pericia_id in pericias_treinadas_ids:
            pericia = Pericia.objects.get(id=pericia_id)
            PericiaTreinada.objects.create(ficha=ficha, pericia=pericia)

        #Adicionar automaticamente o ataque "Ataque desarmado"
        pericia_luta = Pericia.objects.get(nome='lut')
        ataque_desarmado, _ = Ataque.objects.get_or_create(nome="Ataque desarmado", defaults={"dano": "1d4","pericia": pericia_luta,"tipo_dano": "imp"})
        ficha.ataques.set([ataque_desarmado])
        
        #Associar habilidades de nível 1 da classe à ficha
        habilidades_classe = Habilidade.objects.filter(classe_pers=classe, origem='cl', nivel_habilidade=1)
        for habilidade in habilidades_classe:
            ficha.habilidades.add(habilidade)
        
        #Associar habilidades de origem à ficha
        habilidades_origem = Habilidade.objects.filter(origem_pers=origem, origem='or')
        for habilidade in habilidades_origem:
            ficha.habilidades.add(habilidade)
            
        #Associar habilidades de raça à ficha
        habilidades_raca = Habilidade.objects.filter(raca_pers=raca, origem='rc')
        for habilidade in habilidades_raca:
            ficha.habilidades.add(habilidade)
        
        #Associar todas as perícias à ficha
        for pericia in Pericia.objects.all():
            PericiaTreinada.objects.create(ficha=ficha, pericia=pericia, treinado=False)
        
        messages.success(request, "Ficha criada com sucesso!")
        return redirect("personagens")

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

class AddHabilidadeView(View):
    def get(self, request, ficha_id, *args, **kwargs):
        ficha = get_object_or_404(Ficha, pk=ficha_id) # Usar 'ficha_id' aqui
        query = request.GET.get('q', '')  # Obtém o termo de pesquisa
        habilidades = Habilidade.objects.all()
        
        if query:
            habilidades = habilidades.filter(nome__icontains=query)
        
        context = {'ficha': ficha, 'habilidades': habilidades, 'query': query}
        return render(request, 'editar/add_habilidade.html', context)

    def post(self, request, ficha_id, *args, **kwargs):
        ficha = get_object_or_404(Ficha, pk=ficha_id)
        habilidade_id = request.POST.get('habilidade_id')  #ID da habilidade a ser conectada

        if habilidade_id:
            habilidade = get_object_or_404(Habilidade, pk=habilidade_id)
            ficha.habilidades.add(habilidade)  #Adiciona a habilidade à ficha

        return redirect('add_habilidade', ficha_id=ficha.id) 
    
class RemoveHabilidadeView(View):
    def post(self, request, ficha_id, *args, **kwargs):
        ficha = get_object_or_404(Ficha, pk=ficha_id)
        habilidade_id = request.POST.get("habilidade_id")  # ID da habilidade a ser removida

        if habilidade_id:
            habilidade = get_object_or_404(Habilidade, pk=habilidade_id)
            ficha.habilidades.remove(habilidade)  # Remove a habilidade da ficha
            messages.success(request, f"Habilidade '{habilidade.nome}' removida com sucesso!")

        return redirect("ficha_habilidades", ficha_id=ficha.id)

class EscolherSubirNivelView(View):
    def get(self, request, ficha_id):
        ficha = get_object_or_404(Ficha, id=ficha_id)
        classes = Classe.objects.all()  # Lista de classes disponíveis
        return render(request, 'editar/escolher_subir_nivel.html', {'ficha': ficha, 'classes': classes})

class SubirNivelClasseAtualView(View):
    def post(self, request, ficha_id):
        ficha = get_object_or_404(Ficha, id=ficha_id)
        
        # Aumenta o nível do personagem
        ficha.nivel += 1
        ficha.save()
        
        # Aumenta o nível da classe atual (se houver)
        nivel_classe = NivelClasseFicha.objects.filter(ficha=ficha).first()
        if nivel_classe:
            nivel_classe.nivel += 1
            nivel_classe.save()
        
        messages.success(request, "Nível da classe atual aumentado com sucesso!")
        return redirect('ficha_combate', ficha_id=ficha.id)

class AdicionarNovaClasseView(View):
    def post(self, request, ficha_id):
        ficha = get_object_or_404(Ficha, id=ficha_id)
        
        classe_id = request.POST.get('classe_id')
        nivel = int(request.POST.get('nivel', 1))
        
        classe = get_object_or_404(Classe, id=classe_id)
        
        # Adiciona a nova classe à ficha
        NivelClasseFicha.objects.create(
            ficha=ficha,
            classe=classe,
            nivel=nivel
        )
        
        # Aumenta o nível do personagem
        ficha.nivel += 1
        ficha.save()
        
        messages.success(request, f"Nova classe {classe.nome} adicionada com sucesso!")
        return redirect('ficha_combate', ficha_id=ficha.id)

class SubirNivelClasseView(View):
    def post(self, request, ficha_id, classe_id):
        ficha = get_object_or_404(Ficha, id=ficha_id)
        nivel_classe = get_object_or_404(NivelClasseFicha, ficha=ficha, classe_id=classe_id)

        # Aumenta o nível da classe
        nivel_classe.nivel += 1
        nivel_classe.save()

        # Aumenta o nível do personagem
        ficha.nivel += 1
        ficha.save()

        messages.success(request, f"Nível da classe {nivel_classe.classe.nome} aumentado para {nivel_classe.nivel}!")
        return redirect('escolher_subir_nivel', ficha_id=ficha.id)

class DeletarClasseView(View):
    def post(self, request, ficha_id, classe_id):
        ficha = get_object_or_404(Ficha, id=ficha_id)
        nivel_classe = get_object_or_404(NivelClasseFicha, ficha=ficha, classe_id=classe_id)

        # Remove a classe e diminui o nível do personagem
        nivel_classe.delete()
        ficha.nivel -= nivel_classe.nivel
        ficha.save()

        messages.success(request, f"Classe {nivel_classe.classe.nome} removida! Níveis perdidos: {nivel_classe.nivel}.")
        return redirect('escolher_subir_nivel', ficha_id=ficha.id)

@method_decorator(csrf_exempt, name='dispatch')
class AtualizarOutrosView(View):
    def post(self, request, ficha_id, *args, **kwargs):
        ficha = get_object_or_404(Ficha, id=ficha_id)
        data = json.loads(request.body)

        # Atualiza apenas o campo enviado
        if 'ca' in data:
            ficha.ca = int(data['ca'])
        if 'cd' in data:
            ficha.cd = int(data['cd'])
        if 'deslocamento' in data:
            ficha.deslocamento = data['deslocamento']
        if 'tamanho' in data:
            ficha.tamanho = data['tamanho']

        ficha.save()

        return JsonResponse({"status": "success"})

class IndexView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'index.html')