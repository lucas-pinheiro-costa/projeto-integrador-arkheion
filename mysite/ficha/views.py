from django.shortcuts import render,get_object_or_404,redirect
from django.views import View
from django.contrib import messages
from django.core.exceptions import ValidationError
from .models import Pericia, PericiaTreinada, Classe, Ataque, Atributo, AtributoFicha, Origem, Raca, Habilidade, Ficha, Usuario, NivelClasseFicha
from django.contrib.auth.models import User
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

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

class IndexView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'index.html')



class EditarUsuarioView(LoginRequiredMixin, View):
    template_name = "editar_usuario.html"

    def get(self, request):
        return render(request, self.template_name, {"user": request.user})

    def post(self, request):
        user = request.user
        username = request.POST.get("username")
        email = request.POST.get("email")
        senha_atual = request.POST.get("senha_atual")
        nova_senha = request.POST.get("nova_senha")

        # Atualiza nome de usuário e email
        if username:
            user.username = username
        if email:
            user.email = email

        # Atualiza senha se o usuário informou a senha correta
        if senha_atual and nova_senha:
            if user.check_password(senha_atual):
                user.set_password(nova_senha)
                update_session_auth_hash(request, user)  # Mantém o usuário logado após a troca de senha
                messages.success(request, "Senha alterada com sucesso!")
            else:
                messages.error(request, "Senha atual incorreta.")
                return render(request, self.template_name, {"user": user})

        user.save()
        messages.success(request, "Perfil atualizado com sucesso!")
        return redirect("editar_usuario")