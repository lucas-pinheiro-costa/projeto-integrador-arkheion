from django.db import models

# Create your models here.

class Pericia(models.Model):
    PERICIA = [
    ('acr', 'Acrobacia'),    # Destreza
    ('ade', 'Adestramento'), # Carisma
    ('atl', 'Atletismo'),    # Força
    ('atu', 'Atuação'),      # Carisma
    ('cav', 'Cavalgar'),     # Destreza
    ('con', 'Conhecimento'), # Inteligência
    ('cur', 'Cura'),         # Sabedoria
    ('dip', 'Diplomacia'),   # Carisma
    ('eng', 'Enganação'),    # Carisma
    ('for', 'Fortitude'),    # Constituição
    ('fur', 'Furtividade'),  # Destreza
    ('gue', 'Guerra'),       # Inteligência
    ('ini', 'Iniciativa'),   # Destreza
    ('int', 'Intimidação'),  # Carisma
    ('inu', 'Intuição'),     # Sabedoria
    ('inv', 'Investigação'), # Inteligência
    ('jog', 'Jogatina'),     # Carisma
    ('lad', 'Ladinagem'),    # Destreza
    ('lut', 'Luta'),         # Força
    ('mis', 'Misticismo'),   # Inteligência
    ('nob', 'Nobreza'),      # Inteligência
    ('ofi', 'Ofício'),       # Inteligência
    ('per', 'Percepção'),    # Sabedoria
    ('pil', 'Pilotagem'),    # Destreza
    ('pon', 'Pontaria'),     # Destreza
    ('ref', 'Reflexos'),     # Destreza
    ('rel', 'Religião'),     # Sabedoria
    ('sob', 'Sobrevivência'),# Sabedoria
    ('von', 'Vontade')       # Sabedoria
    ]
    nome = models.CharField(max_length = 3, choices=PERICIA, verbose_name="Perícia") #fazer responsivo

    def __str__(self):
        return self.nome 

class Atributo(models.Model):
    ATRIBUTO = [
    ('for', 'Força'),
    ('des', 'Destreza'),
    ('con', 'Constituição'),
    ('int', 'Inteligência'),
    ('sab', 'Sabedoria'),
    ('car', 'Carisma')
    ]
    nome = models.CharField(max_length = 3, choices=ATRIBUTO, verbose_name="Atributo")                 
    ordem = models.IntegerField(default=1)

    def __str__(self):
        return self.nome 

class PericiaTreinada(models.Model):
    ficha = models.ForeignKey("Ficha", on_delete=models.SET_NULL, null=True,blank=True)
    pericia = models.ForeignKey("Pericia", on_delete=models.SET_NULL, null=True,blank=True)
    atributo_chave = models.ManyToManyField('AtributoFicha', verbose_name="Atributo Chave", related_name="atributoChave") #uma pericia possui muitos atributos, um atributo está em diversas pericias.
    treinado = models.BooleanField(default=False, verbose_name="Treinado")
    valor = 0
    bonus_treino = 0

    def __str__(self):
        return self.pericia.nome

    def verificarTreino(self):
        if self.treinado:
            if self.ficha.nivel >= 0 and self.ficha.nivel <= 5:
                bonus_treino = 2
            if self.ficha.nivel >= 6 and self.ficha.nivel <= 14:
                bonus_treino = 4
            if self.ficha.nivel >= 15:
                bonus_treino = 6

        return bonus_treino
    
    def calcularValor(self):
        if not self.ficha:
            return 0

        self.bonus_treino = self.verificarTreino()

        # Soma os valores de todos os atributos-chave relacionados
        total_atributo = sum(atributo.valor for atributo in self.atributo_chave.all())

        return (self.ficha.nivel // 2) + total_atributo + self.bonus_treino
    
    def adicionarBonus(self, args):
        return self.calcularValor() + args
    
    def save(self, *args, **kwargs):
        self.bonus_treino = self.verificarTreino()
        self.valor = self.calcularValor()
        super().save(*args, **kwargs)
    
class AtributoFicha(models.Model):      
    atributo = models.ForeignKey("Atributo", on_delete=models.SET_NULL, null=True,blank=True)
    ficha = models.ForeignKey("Ficha", on_delete=models.SET_NULL, null=True,blank=True)
    valor = models.CharField(max_length = 200, verbose_name="Valor")         

    def __str__(self):
        return self.atributo.nome 

class Ataque (models.Model):
    TIPO_DO_DANO = [
        ('imp', 'Impacto'),
        ('per', 'Perfuração'),
        ('cor', 'Corte'),
        ('men', 'Mental'),
        ('acd', 'Ácido'),
        ('ele', 'Eletricidade'),
        ('esc', 'Essência'),
        ('fog', 'Fogo'),
        ('fri', 'Frio'),
        ('luz', 'Luz'),
        ('tre', 'Trevas'),
        ('ven', 'Veneno')
    ]
    nome = models.CharField(max_length = 200, verbose_name="Nome do Ataque")
    descricao = models.TextField(verbose_name="Descrição do Ataque")
    dano = models.CharField(max_length = 200, verbose_name="Dano")
    tipo_dano = models.CharField(max_length = 3, choices=TIPO_DO_DANO, verbose_name="Tipo de Dano")
    pericia = models.ForeignKey('Pericia', on_delete=models.SET_NULL, null=True, blank=True)
    resistencia = models.CharField(max_length = 200, verbose_name="Resistencia",default="---")

    def __str__(self):
        return self.nome 

class Classe(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    descricao = models.TextField("Descrição de Classe", null=True,blank=True)
    proficiencia = models.TextField (verbose_name="Proficiências")
    vida_base = models.IntegerField(default=0, verbose_name="Vida base")
    vida_por_nivel = models.IntegerField(default=0, verbose_name="Vida por nivel")
    mana_base =  models.IntegerField(default=0, verbose_name="Mana base")
    mana_por_nivel = models.IntegerField(default=0, verbose_name="Mana por nivel")
    pericias_treinadas = models.TextField(verbose_name="Perícias Treinadas",null=True,blank=True)
    pericias_para_escolher = models.TextField(verbose_name="Perícias para escolher",null=True,blank=True)
    habilidades_por_nivel = models.ManyToManyField("Habilidade", through="NivelHabilidadeClasse", related_name="habilidadesPorNivel")

    def __str__(self):
        return self.nome
    
class NivelHabilidadeClasse(models.Model):
    nivel_da_habilidade = models.IntegerField(default=1, verbose_name="Nível")
    classe = models.ForeignKey("Classe", on_delete=models.CASCADE, null=True, blank=True)
    habilidades = models.ForeignKey("Habilidade", on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.habilidades.nome
    
class NivelClasseFicha(models.Model):      
    classe = models.ForeignKey("Classe", on_delete=models.SET_NULL, null=True,blank=True)
    ficha = models.ForeignKey("Ficha", on_delete=models.CASCADE, null=True,blank=True)
    nivel = models.IntegerField(default=1, verbose_name="Nivel")         

    def __str__(self):
        return self.ficha.nome 

class Origem(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    descricao = models.TextField("Descrição de Origem", null=True,blank=True)
    poderes_concedidos_origem = models.CharField(max_length = 200, verbose_name="Poderes Concedidos", null=True, blank=True)
    def __str__(self):
        return self.nome

class Raca(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    descricao = models.TextField("Descrição de Raça", null=True, blank=True)
    poderes_concedidos_raca = models.CharField(max_length = 200, verbose_name="Poderes Concedidos", null=True, blank=True)
    def __str__(self):
        return self.nome


class Habilidade(models.Model):
    ORIGEM = {
        'rc': 'Raça',
        'or': 'Origem',
        'cl': 'Classe',
        'ge': 'Geral',
        'de': 'Destino',
        'to': 'Tormenta',
        'ou': 'Outro',
    }
    nome = models.CharField(max_length = 200)   
    descricao = models.TextField("Descrição do Habilidade")
    origem = models.CharField(max_length = 2, choices=ORIGEM)
    ativo = models.BooleanField(default=False)
    raca_pers = models.ForeignKey(Raca, on_delete=models.CASCADE, null=True, blank=True)
    origem_pers = models.ForeignKey(Origem, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nome 


class Ficha(models.Model):
    dono = models.ForeignKey("Usuario", on_delete=models.CASCADE,null=True,blank=True)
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

    #relacionamentos
    atributos = models.ManyToManyField(Atributo, through="AtributoFicha") #uma ficha possui muitos atributos, um atributo está em diversas fichas.
    habilidades = models.ManyToManyField(Habilidade) #uma ficha possui muitas habilidades, uma habilidade está em diversas fichas.
    racas = models.ManyToManyField(Raca) #uma ficha possui uma raça, uma raça está em diversas fichas.
    origens = models.ManyToManyField(Origem) #uma ficha possui uma origem, uma origem está em diversas fichas.
    classes = models.ManyToManyField(Classe, through="NivelClasseFicha", related_name="classeFicha") #uma ficha possui muitas classes, uma classe está em diversas fichas.
    ataques = models.ManyToManyField(Ataque) #uma ficha possui muitos ataques, um ataque está em diversas fichas.
    pericias = models.ManyToManyField(Pericia, through="PericiaTreinada",related_name="periciaTreinada") #uma ficha possui muitas pericias, uma pericia está em diversas fichas.

    def __str__(self):
        return self.nome
    
    def calcularVida(self):
        const = 0
        for atributo in self.atributos.all():
            if atributo.nome == 'con':
                const = atributo.valor
        vida_total = self.classes.vida_base + const + ((self.classes.vida_por_nivel + const) * self.nivel)
        return vida_total
    
    def calcularMana(self):
        mana_total = self.classes.mana_base + (self.classes.mana_por_nivel) * self.nivel
        return mana_total
    
    def setarNivel(self, args):
        self.nivel = args
        self.calcular_todas_pericias()

    def subirUmNivel(self):
        self.nivel = self.nivel+1
        self.calcular_todas_pericias()
    
    def calcular_todas_pericias(self):
        pericias_valores = {}
        for pericia_treinada in self.periciatreinada_set.all():
            pericias_valores[pericia_treinada.pericia.nome] = pericia_treinada.calcularValor()
        return pericias_valores

class Usuario(models.Model):
    nome = models.CharField(max_length = 200, verbose_name="Nome")
    email = models.EmailField(verbose_name="Email")
    senha = models.CharField(max_length = 200, verbose_name="Senha")

    def __str__(self):
        return self.nome 
