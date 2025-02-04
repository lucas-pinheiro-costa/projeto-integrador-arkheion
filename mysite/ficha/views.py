from django.shortcuts import render,get_object_or_404,redirect
from django.views import View
from django.contrib import messages
from django.core.exceptions import ValidationError
from .models import Pericia, PericiaTreinada, Classe, Ataque, Atributo, AtributoFicha, Origem, Raca, Habilidade, Ficha, Usuario

# Create your views here.

class PersonagensView(View):
    def get(self, request, *args, **kwargs):
        return render(request,template_name='personagens.html')
    

class IndexView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'index.html')
    
