from django.db import models

# Create your models here.

class Pericia(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Perícia")
    bonus = models.IntegerField(default=0, verbose_name="Bônus")
    treinado = models.BooleanField(default=False, verbose_name="Treinado")

class Ataque (models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome do Ataque")
    descricao = models.TextField(verbose_name="Descrição do Ataque")
    categoria = models.CharField(max_length = 200, verbose_name="Tipo")
    dano = models.CharField(max_length = 200, verbose_name="Dano")
    tipo_dano = models.CharField(max_length = 200, verbose_name="Tipo de Dano")
    pericia = models.CharField(max_length = 200, verbose_name="Pericia Usada")
    resistencia = models.CharField(max_length = 200, verbose_name="Resistencia")

class Atributo(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Atributo")                   
    valor = models.IntegerField (default = 0, verbose_name="Valor")
    bonus = models.IntegerField (default = 0, verbose_name="Bonus")

class Classe(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    nivel = models.IntegerField(default=0, verbose_name="Nível")
    bonus_pericia = models.IntegerField(default=0, verbose_name="Bonus de Perícias")
    proficiencia = models.TextField (verbose_name="Proficiências")
    vida = models.IntegerField(default=0, verbose_name="Vida")
    mana =  models.IntegerField(default=0, verbose_name="Mana")

class Habilidade(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")   
    descricao = models.TextField(verbose_name="Descrição do Ataque")
    categoria = models.CharField(max_length = 200, verbose_name="Tipo")
    origem = models.CharField(max_length = 200, verbose_name="Origem")
    ativo = models.BooleanField(default=False, verbose_name="Ativo")

class Origem(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    bonus_pericia = models.IntegerField(default=0, verbose_name="Bonus de Perícias")

class Raça(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    bonus_pericia = models.IntegerField(default=0, verbose_name="Bonus de Perícias") 

class Item(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    descricao = models.TextField(verbose_name="Descrição do Ataque")
    categoria = models.CharField(max_length = 200, verbose_name="Tipo")
    bonus = models.IntegerField(default=0, verbose_name="Bonus")
    equipavel = models.BooleanField(default=False, verbose_name="Equipavel")
    ativo = models.BooleanField(default=False, verbose_name="Ativo")
    peso = models.IntegerField(default=0, verbose_name="Peso")

class Divindade(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    deveres_restricoes = models.TextField(verbose_name="Obrigações e Restrições")
    arma = models.CharField(max_length = 200, verbose_name="Arma preferida")
    simbolo = models.CharField(max_length = 200, verbose_name="Símbolo Sagrado")
    bonus = models.IntegerField(default=0, verbose_name="Bonus")

class Descrição(models.Model):
    aparencia = models.TextField(verbose_name="Aparência")
    personalidade = models.TextField(verbose_name="Personalidade")
    historico = models.TextField(verbose_name="Histórico")
    objetivos = models.TextField(verbose_name="Objetivos")
    anotacoes = models.TextField(verbose_name="Anotações")  

class Magia(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")  
    descricao = models.TextField(verbose_name="Descrição do Ataque")
    origem = models.CharField(max_length = 200, verbose_name="Origem")
    alcance = models.CharField(max_length = 200, verbose_name="Alcance")
    resistencia = models.CharField(max_length = 200, verbose_name="Resistência")
    divina = models.BooleanField (default=False, verbose_name="Divina")
    arcana = models.BooleanField(default=False, verbose_name="Arcana")
    alvo = models.CharField(max_length = 200, verbose_name="Alvo")
    escola = models.CharField(max_length = 200, verbose_name="Escola")
    circulo = models.CharField(max_length = 200, verbose_name="Círculo")

class Ficha(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    nivel = models.IntegerField(default=0, verbose_name="Nível")
    divindade = models.CharField(max_length = 200, verbose_name="divindade")
    cd = models.CharField(max_length = 200, verbose_name="CD de Magias")
    ca = models.CharField(max_length = 200, verbose_name="Classe de Armadura")
    vida_atual = models.IntegerField(default=0, verbose_name="Vida Atual")
    vida_max = models.IntegerField(default=0, verbose_name="Vida Máxima")
    mana_atual =  models.IntegerField(default=0, verbose_name="Mana Atual")
    mana_max =  models.IntegerField(default=0, verbose_name="Mana Máxima")
    exp = models.IntegerField(default=0, verbose_name="Experiência")
    

class Usuario(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    email = models.EmailField(verbose_name="Email")
    senha = models.CharField(max_length = 200, verbose_name="Senha")