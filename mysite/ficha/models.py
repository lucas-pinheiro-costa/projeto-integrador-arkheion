from django.db import models

# Create your models here.

class Pericia(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Perícia")
    bonus = models.IntegerField(default=0, verbose_name="Bônus")
    atributo = models.ForeignKey('Atributo', on_delete=models.SET_NULL, null=True, blank=True) #fazer responsivo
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
    pericias = models.ManyToManyField(Pericia, on_delete=models.SET_NULL, null=True, blank=True) #uma classe possui muitas pericias, uma pericia está em muitas classes.
    #habilidades = models.ManyToManyField("Habilidade", on_delete=models.SET_NULL, null=True, blank=True) 

class Origem(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    bonus_pericia = models.IntegerField(default=0, verbose_name="Bonus de Perícias")

class Raca(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    bonus_pericia = models.IntegerField(default=0, verbose_name="Bonus de Perícias") 

class Habilidade(models.Model):
    ORIGEM = {
        'rc': 'Raça',
        'or': 'Origem',
        'cl': 'Classe',
        'ou': 'Outro',
    }
    nome = models.CharField(max_length = 200)   
    descricao = models.TextField("Descrição do Ataque")
    origem = models.CharField(max_length = 2, choices=ORIGEM)
    ativo = models.BooleanField(default=False)
    raca_pers = models.ForeignKey(Raca, on_delete=models.CASCADE, null=True, blank=True)
    origem_pers = models.ForeignKey(Origem, on_delete=models.CASCADE, null=True, blank=True)
    classe_pers = models.ForeignKey(Classe, on_delete=models.CASCADE, null=True, blank=True)


class Ficha(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    nivel = models.IntegerField(default=0, verbose_name="Nível")
    divindade = models.CharField(max_length = 200, verbose_name="divindade")
    cd = models.CharField(max_length = 200, verbose_name="Classe de Dificuldade de Magias")
    ca = models.CharField(max_length = 200, verbose_name="Classe de Armadura")
    vida_atual = models.IntegerField(default=0, verbose_name="Vida Atual")
    vida_max = models.IntegerField(default=0, verbose_name="Vida Máxima")
    mana_atual =  models.IntegerField(default=0, verbose_name="Mana Atual")
    mana_max =  models.IntegerField(default=0, verbose_name="Mana Máxima")
    exp = models.IntegerField(default=0, verbose_name="Experiência")
    atributos = models.ManyToManyField(Atributo, on_delete=models.SET_NULL, null=True, blank=True) #uma ficha possui muitos atributos, um atributo está em diversas fichas.
    habilidades = models.ManyToManyField(Habilidade, on_delete=models.SET_NULL, null=True, blank=True) #uma ficha possui muitas habilidades, uma habilidade está em diversas fichas.
    racas = models.ForeignKey(Raca, on_delete=models.SET_NULL, null=True, blank=True) #uma ficha possui uma raça, uma raça está em diversas fichas.
    origens = models.ForeignKey(Origem, on_delete=models.SET_NULL, null=True, blank=True) #uma ficha possui uma origem, uma origem está em diversas fichas.
    classes = models.ManyToManyField(Classe, on_delete=models.SET_NULL, null=True, blank=True) #uma ficha possui muitas classes, uma classe está em diversas fichas.
    ataques = models.ManyToManyField(Ataque, on_delete=models.SET_NULL, null=True, blank=True) #uma ficha possui muitos ataques, um ataque está em diversas fichas.
    pericias = models.ManyToManyField(Pericia, on_delete=models.SET_NULL, null=True, blank=True) #uma ficha possui muitas pericias, uma pericia está em diversas fichas.

class Usuario(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    email = models.EmailField(verbose_name="Email")
    senha = models.CharField(max_length = 200, verbose_name="Senha")

