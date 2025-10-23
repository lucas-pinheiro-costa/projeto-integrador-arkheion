"""
Testes unitários para serializers relacionados a Monstro
"""
from django.test import TestCase
from django.contrib.auth.models import User
from backend.models import (
    Monstro, MonstroPericia, Pericia, Atributo, AtributoMonstro
)
from backend.serializers import (
    MonstroSerializer, MonstroPericiaSerializer
)


class MonstroPericiaSerializerTest(TestCase):
    """Testes para MonstroPericiaSerializer"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='test', password='pass')
        self.monstro = Monstro.objects.create(
            nome='Goblin',
            nivel=1,
            dono=self.user
        )
        self.pericia = Pericia.objects.create(nome='fur')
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
    
    def test_serializer_com_instancia(self):
        """Testa serialização de perícia de monstro"""
        serializer = MonstroPericiaSerializer(instance=self.monstro_pericia)
        data = serializer.data
        
        self.assertIn('pericia', data)
        self.assertIn('atributo_chave', data)
    
    def test_serializer_pericia_aninhada(self):
        """Testa que perícia está aninhada"""
        serializer = MonstroPericiaSerializer(instance=self.monstro_pericia)
        data = serializer.data
        
        self.assertIsNotNone(data['pericia'])
        self.assertEqual(data['pericia']['nome'], 'fur')


class MonstroSerializerTest(TestCase):
    """Testes para MonstroSerializer"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='test', password='pass')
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
    
    def test_serializer_com_instancia(self):
        """Testa serialização de monstro"""
        serializer = MonstroSerializer(instance=self.monstro)
        data = serializer.data
        
        self.assertEqual(data['nome'], 'Goblin')
        self.assertEqual(data['nivel'], 1)
        self.assertEqual(data['nd'], 1)
        self.assertEqual(data['tamanho'], 'Pequeno')
    
    def test_serializer_campos_read_only(self):
        """Testa campos read_only"""
        serializer = MonstroSerializer(instance=self.monstro)
        
        self.assertIn('dono', MonstroSerializer.Meta.read_only_fields)
        self.assertIn('nivel', MonstroSerializer.Meta.read_only_fields)
        self.assertIn('nd', MonstroSerializer.Meta.read_only_fields)
    
    def test_serializer_relacionamentos_aninhados(self):
        """Testa relacionamentos aninhados"""
        # Adicionar atributo
        atributo = Atributo.objects.create(nome='for', ordem=1)
        AtributoMonstro.objects.create(monstro=self.monstro, atributo=atributo, valor=2)
        
        serializer = MonstroSerializer(instance=self.monstro)
        data = serializer.data
        
        # O serializer usa atributoficha_set reutilizando o serializer
        self.assertIn('habilidades', data)
        self.assertIn('ataques', data)
        self.assertIn('pericias_monstro', data)
    
    def test_serializer_campos_presentes(self):
        """Testa que todos os campos esperados estão presentes"""
        serializer = MonstroSerializer(instance=self.monstro)
        expected_fields = [
            'id', 'dono', 'nome', 'nivel', 'nd', 'cd', 'ca',
            'vida', 'mana', 'deslocamento', 'tamanho'
        ]
        
        for field in expected_fields:
            self.assertIn(field, serializer.data)
