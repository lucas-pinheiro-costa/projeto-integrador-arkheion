"""
Testes unitários para models relacionados a Monstro
"""
from django.test import TestCase
from django.contrib.auth.models import User
from backend.models import (
    Monstro, AtributoMonstro, Atributo, MonstroPericia, Pericia
)


class MonstroModelTest(TestCase):
    """Testes para o model Monstro"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.monstro = Monstro.objects.create(
            dono=self.user,
            nome='Goblin',
            nivel=1,
            nd=1,
            cd='12',
            ca='14',
            vida=10,
            mana=0,
            deslocamento='9 metros',
            tamanho='Pequeno'
        )
    
    def test_criacao_monstro(self):
        """Testa criação de monstro"""
        self.assertEqual(self.monstro.nome, 'Goblin')
        self.assertEqual(self.monstro.nivel, 1)
        self.assertEqual(self.monstro.nd, 1)
        self.assertEqual(self.monstro.tamanho, 'Pequeno')
    
    def test_str_monstro(self):
        """Testa o método __str__"""
        self.assertEqual(str(self.monstro), 'Goblin')
    
    def test_defaults_monstro(self):
        """Testa valores padrão"""
        monstro_novo = Monstro.objects.create(
            nome='Novo Monstro',
            dono=self.user
        )
        self.assertEqual(monstro_novo.nivel, 0)
        self.assertEqual(monstro_novo.nd, 0)
        self.assertEqual(monstro_novo.cd, '10')
        self.assertEqual(monstro_novo.ca, '10')
        self.assertEqual(monstro_novo.deslocamento, '9 metros/ 6 quadrados')
        self.assertEqual(monstro_novo.tamanho, 'Médio')
    
    def test_monstro_com_mana(self):
        """Testa criação de monstro com mana"""
        monstro_magico = Monstro.objects.create(
            nome='Demônio',
            dono=self.user,
            nivel=5,
            nd=5,
            vida=50,
            mana=30
        )
        self.assertEqual(monstro_magico.mana, 30)
    
    def test_monstro_grande(self):
        """Testa criação de monstro grande"""
        dragao = Monstro.objects.create(
            nome='Dragão',
            dono=self.user,
            nivel=15,
            nd=15,
            vida=200,
            tamanho='Enorme'
        )
        self.assertEqual(dragao.tamanho, 'Enorme')


class AtributoMonstroModelTest(TestCase):
    """Testes para o model AtributoMonstro"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='test', password='pass')
        self.monstro = Monstro.objects.create(nome='Teste', dono=self.user)
        self.atributo = Atributo.objects.create(nome='for', ordem=1)
        self.atributo_monstro = AtributoMonstro.objects.create(
            monstro=self.monstro,
            atributo=self.atributo,
            valor=4
        )
    
    def test_criacao_atributo_monstro(self):
        """Testa criação de atributo no monstro"""
        self.assertEqual(self.atributo_monstro.valor, 4)
        self.assertEqual(self.atributo_monstro.monstro, self.monstro)
    
    def test_str_atributo_monstro(self):
        """Testa o método __str__"""
        self.assertEqual(str(self.atributo_monstro), 'for')
    
    def test_multiplos_atributos(self):
        """Testa criação de múltiplos atributos para um monstro"""
        atributos = ['des', 'con', 'int', 'sab', 'car']
        valores = [3, 2, -1, 0, -2]
        
        for i, (nome_atrib, valor) in enumerate(zip(atributos, valores), start=2):
            atrib = Atributo.objects.create(nome=nome_atrib, ordem=i)
            AtributoMonstro.objects.create(
                monstro=self.monstro,
                atributo=atrib,
                valor=valor
            )
        
        self.assertEqual(self.monstro.atributomonstro_set.count(), 6)
    
    def test_atributo_negativo(self):
        """Testa atributo com valor negativo"""
        atrib_int = Atributo.objects.create(nome='int', ordem=4)
        atrib_monstro = AtributoMonstro.objects.create(
            monstro=self.monstro,
            atributo=atrib_int,
            valor=-2
        )
        self.assertEqual(atrib_monstro.valor, -2)


class MonstroPericiaModelTest(TestCase):
    """Testes para o model MonstroPericia"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='test', password='pass')
        self.monstro = Monstro.objects.create(
            nome='Goblin Guerreiro',
            nivel=2,
            dono=self.user
        )
        self.pericia = Pericia.objects.create(nome='fur', requer_treino=False)
        self.atributo = Atributo.objects.create(nome='des', ordem=2)
        self.atributo_monstro = AtributoMonstro.objects.create(
            monstro=self.monstro,
            atributo=self.atributo,
            valor=3
        )
        
        self.monstro_pericia = MonstroPericia.objects.create(
            monstro=self.monstro,
            pericia=self.pericia
        )
        self.monstro_pericia.atributo_chave.add(self.atributo_monstro)
    
    def test_criacao_monstro_pericia(self):
        """Testa criação de perícia para monstro"""
        self.assertEqual(self.monstro_pericia.monstro, self.monstro)
        self.assertEqual(self.monstro_pericia.pericia, self.pericia)
    
    def test_str_monstro_pericia(self):
        """Testa o método __str__"""
        self.assertEqual(str(self.monstro_pericia), 'fur')
    
    def test_multiplas_pericias(self):
        """Testa criação de múltiplas perícias para monstro"""
        pericia2 = Pericia.objects.create(nome='per', requer_treino=False)
        MonstroPericia.objects.create(
            monstro=self.monstro,
            pericia=pericia2
        )
        
        self.assertEqual(self.monstro.monstropericia_set.count(), 2)
    
    def test_atributo_chave_many_to_many(self):
        """Testa relacionamento ManyToMany com atributo chave"""
        atributos_chave = self.monstro_pericia.atributo_chave.all()
        self.assertEqual(atributos_chave.count(), 1)
        self.assertIn(self.atributo_monstro, atributos_chave)
