"""
Testes unitários para serializers relacionados a Mesa
"""
from django.test import TestCase
from django.contrib.auth.models import User
from backend.models import Mesa, MesaParticipante, MesaCombate, Ficha, Monstro
from backend.serializers import (
    MesaSerializer, MesaParticipanteSerializer, MesaCombateSerializer
)


class MesaParticipanteSerializerTest(TestCase):
    """Testes para MesaParticipanteSerializer"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user_mestre = User.objects.create_user(username='mestre', password='pass')
        self.user_jogador = User.objects.create_user(username='jogador', password='pass')
        self.mesa = Mesa.objects.create(
            dono=self.user_mestre,
            nome='Mesa Teste'
        )
        self.ficha = Ficha.objects.create(
            nome='Herói',
            dono=self.user_jogador
        )
        
        self.participante = MesaParticipante.objects.create(
            mesa=self.mesa,
            jogador=self.user_jogador,
            tipo='J',
            iniciativa=15,
            ficha=self.ficha
        )
    
    def test_serializer_com_instancia(self):
        """Testa serialização de participante"""
        serializer = MesaParticipanteSerializer(instance=self.participante)
        data = serializer.data
        
        self.assertEqual(data['tipo'], 'J')
        self.assertEqual(data['iniciativa'], 15)
    
    def test_serializer_tipo_display(self):
        """Testa campo tipo_display"""
        serializer = MesaParticipanteSerializer(instance=self.participante)
        data = serializer.data
        
        self.assertIn('tipo_display', data)
        self.assertEqual(data['tipo_display'], 'Jogador')
    
    def test_serializer_jogador_aninhado(self):
        """Testa que jogador (User) está aninhado"""
        serializer = MesaParticipanteSerializer(instance=self.participante)
        data = serializer.data
        
        self.assertIn('jogador', data)
        self.assertIsNotNone(data['jogador'])
        self.assertEqual(data['jogador']['username'], 'jogador')
    
    def test_serializer_ficha_aninhada(self):
        """Testa que ficha está aninhada"""
        serializer = MesaParticipanteSerializer(instance=self.participante)
        data = serializer.data
        
        self.assertIn('ficha', data)
        self.assertIsNotNone(data['ficha'])
        self.assertEqual(data['ficha']['nome'], 'Herói')
    
    def test_serializer_campos_read_only(self):
        """Testa campos read_only"""
        self.assertIn('data_entrada', MesaParticipanteSerializer.Meta.read_only_fields)
        self.assertIn('data_saida', MesaParticipanteSerializer.Meta.read_only_fields)


class MesaSerializerTest(TestCase):
    """Testes para MesaSerializer"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='mestre', password='pass')
        self.mesa = Mesa.objects.create(
            dono=self.user,
            nome='Campanha dos Heróis',
            descricao='Uma aventura épica'
        )
    
    def test_serializer_com_instancia(self):
        """Testa serialização de mesa"""
        serializer = MesaSerializer(instance=self.mesa)
        data = serializer.data
        
        self.assertEqual(data['nome'], 'Campanha dos Heróis')
        self.assertEqual(data['descricao'], 'Uma aventura épica')
    
    def test_serializer_campos_read_only(self):
        """Testa campos read_only"""
        self.assertIn('dono', MesaSerializer.Meta.read_only_fields)
        self.assertIn('data_criacao', MesaSerializer.Meta.read_only_fields)
    
    def test_serializer_participantes_aninhados(self):
        """Testa que participantes estão aninhados"""
        # Adicionar participante
        user_jogador = User.objects.create_user(username='jogador', password='pass')
        MesaParticipante.objects.create(
            mesa=self.mesa,
            jogador=user_jogador,
            tipo='J'
        )
        
        serializer = MesaSerializer(instance=self.mesa)
        data = serializer.data
        
        self.assertIn('participantes_mesa', data)
        self.assertIsInstance(data['participantes_mesa'], list)
        self.assertEqual(len(data['participantes_mesa']), 1)
    
    def test_serializer_criar_mesa(self):
        """Testa criação via serializer"""
        data = {
            'nome': 'Nova Mesa',
            'descricao': 'Descrição da nova mesa'
        }
        serializer = MesaSerializer(data=data)
        
        self.assertTrue(serializer.is_valid(), serializer.errors)
        mesa = serializer.save(dono=self.user)
        
        self.assertEqual(mesa.nome, 'Nova Mesa')
        self.assertEqual(mesa.dono, self.user)


class MesaCombateSerializerTest(TestCase):
    """Testes para MesaCombateSerializer"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='mestre', password='pass')
        self.mesa = Mesa.objects.create(
            dono=self.user,
            nome='Mesa de Combate'
        )
        self.monstro = Monstro.objects.create(
            nome='Goblin',
            dono=self.user,
            nivel=1
        )
        
        self.combate = MesaCombate.objects.create(
            mesa=self.mesa,
            turno_atual=1
        )
        self.combate.monstros.add(self.monstro)
    
    def test_serializer_com_instancia(self):
        """Testa serialização de combate"""
        serializer = MesaCombateSerializer(instance=self.combate)
        data = serializer.data
        
        self.assertEqual(data['turno_atual'], 1)
    
    def test_serializer_mesa_aninhada(self):
        """Testa que mesa está aninhada"""
        serializer = MesaCombateSerializer(instance=self.combate)
        data = serializer.data
        
        self.assertIn('mesa', data)
        self.assertIsNotNone(data['mesa'])
        self.assertEqual(data['mesa']['nome'], 'Mesa de Combate')
    
    def test_serializer_monstros_aninhados(self):
        """Testa que monstros estão aninhados"""
        serializer = MesaCombateSerializer(instance=self.combate)
        data = serializer.data
        
        self.assertIn('monstros', data)
        self.assertIsInstance(data['monstros'], list)
        self.assertEqual(len(data['monstros']), 1)
        self.assertEqual(data['monstros'][0]['nome'], 'Goblin')
    
    def test_serializer_campos_presentes(self):
        """Testa presença de campos esperados"""
        serializer = MesaCombateSerializer(instance=self.combate)
        expected_fields = ['id', 'mesa', 'monstros']
        
        for field in expected_fields:
            self.assertIn(field, serializer.data)
