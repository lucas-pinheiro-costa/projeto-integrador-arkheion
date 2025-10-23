"""
Testes unitários para models relacionados a Mesa
"""
from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from backend.models import (
    Mesa, MesaParticipante, MesaCombate, Ficha, Monstro
)


class MesaModelTest(TestCase):
    """Testes para o model Mesa"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user_mestre = User.objects.create_user(
            username='mestre',
            password='pass123'
        )
        self.mesa = Mesa.objects.create(
            dono=self.user_mestre,
            nome='Campanha dos Heróis',
            descricao='Uma aventura épica'
        )
    
    def test_criacao_mesa(self):
        """Testa criação de mesa"""
        self.assertEqual(self.mesa.nome, 'Campanha dos Heróis')
        self.assertEqual(self.mesa.dono, self.user_mestre)
        self.assertIsNotNone(self.mesa.data_criacao)
    
    def test_str_mesa(self):
        """Testa o método __str__"""
        self.assertEqual(str(self.mesa), 'Campanha dos Heróis')
    
    def test_data_criacao_auto(self):
        """Testa que data de criação é preenchida automaticamente"""
        self.assertIsNotNone(self.mesa.data_criacao)
        self.assertLessEqual(self.mesa.data_criacao, timezone.now())
    
    def test_mesa_sem_descricao(self):
        """Testa criação de mesa sem descrição"""
        mesa_simples = Mesa.objects.create(
            dono=self.user_mestre,
            nome='Mesa Simples'
        )
        self.assertIsNone(mesa_simples.descricao)


class MesaParticipanteModelTest(TestCase):
    """Testes para o model MesaParticipante"""
    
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
    
    def test_criacao_participante(self):
        """Testa criação de participante"""
        self.assertEqual(self.participante.mesa, self.mesa)
        self.assertEqual(self.participante.jogador, self.user_jogador)
        self.assertEqual(self.participante.tipo, 'J')
    
    def test_str_participante(self):
        """Testa o método __str__"""
        esperado = f"{self.user_jogador.username} na mesa {self.mesa.nome}"
        self.assertEqual(str(self.participante), esperado)
    
    def test_tipo_mestre(self):
        """Testa criação de participante tipo Mestre"""
        mestre = MesaParticipante.objects.create(
            mesa=self.mesa,
            jogador=self.user_mestre,
            tipo='M'
        )
        self.assertEqual(mestre.tipo, 'M')
    
    def test_tipo_observador(self):
        """Testa criação de participante tipo Observador"""
        user_obs = User.objects.create_user(username='observador', password='pass')
        observador = MesaParticipante.objects.create(
            mesa=self.mesa,
            jogador=user_obs,
            tipo='O'
        )
        self.assertEqual(observador.tipo, 'O')
    
    def test_default_iniciativa(self):
        """Testa valor padrão de iniciativa"""
        participante = MesaParticipante.objects.create(
            mesa=self.mesa,
            jogador=self.user_mestre,
            tipo='M'
        )
        self.assertEqual(participante.iniciativa, 0)
    
    def test_data_entrada_auto(self):
        """Testa que data de entrada é preenchida automaticamente"""
        self.assertIsNotNone(self.participante.data_entrada)
    
    def test_data_saida_opcional(self):
        """Testa que data de saída é opcional"""
        self.assertIsNone(self.participante.data_saida)
    
    def test_participante_com_ficha(self):
        """Testa participante com ficha associada"""
        self.assertEqual(self.participante.ficha, self.ficha)
    
    def test_participante_sem_ficha(self):
        """Testa participante sem ficha (mestre/observador)"""
        mestre = MesaParticipante.objects.create(
            mesa=self.mesa,
            jogador=self.user_mestre,
            tipo='M'
        )
        self.assertIsNone(mestre.ficha)
    
    def test_multiplos_participantes(self):
        """Testa mesa com múltiplos participantes"""
        user2 = User.objects.create_user(username='jogador2', password='pass')
        user3 = User.objects.create_user(username='jogador3', password='pass')
        
        MesaParticipante.objects.create(mesa=self.mesa, jogador=user2, tipo='J')
        MesaParticipante.objects.create(mesa=self.mesa, jogador=user3, tipo='J')
        
        self.assertEqual(self.mesa.mesa_jogador.count(), 3)


class MesaCombateModelTest(TestCase):
    """Testes para o model MesaCombate"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='mestre', password='pass')
        self.mesa = Mesa.objects.create(
            dono=self.user,
            nome='Mesa de Combate'
        )
        self.monstro1 = Monstro.objects.create(
            nome='Goblin',
            dono=self.user,
            nivel=1
        )
        self.monstro2 = Monstro.objects.create(
            nome='Orc',
            dono=self.user,
            nivel=2
        )
        
        self.combate = MesaCombate.objects.create(
            mesa=self.mesa,
            turno_atual=1
        )
        self.combate.monstros.add(self.monstro1, self.monstro2)
    
    def test_criacao_combate(self):
        """Testa criação de combate"""
        self.assertEqual(self.combate.mesa, self.mesa)
        self.assertEqual(self.combate.turno_atual, 1)
    
    def test_str_combate(self):
        """Testa o método __str__"""
        esperado = f"Combate na mesa {self.mesa.nome} - Turno {self.combate.turno_atual}"
        self.assertEqual(str(self.combate), esperado)
    
    def test_default_turno(self):
        """Testa valor padrão do turno"""
        combate_novo = MesaCombate.objects.create(mesa=self.mesa)
        self.assertEqual(combate_novo.turno_atual, 0)
    
    def test_adicionar_monstros(self):
        """Testa adição de monstros ao combate"""
        self.assertEqual(self.combate.monstros.count(), 2)
        self.assertIn(self.monstro1, self.combate.monstros.all())
        self.assertIn(self.monstro2, self.combate.monstros.all())
    
    def test_combate_sem_monstros(self):
        """Testa combate sem monstros"""
        combate_vazio = MesaCombate.objects.create(mesa=self.mesa)
        self.assertEqual(combate_vazio.monstros.count(), 0)
    
    def test_avancar_turno(self):
        """Testa avanço de turno"""
        self.combate.turno_atual = 1
        self.combate.save()
        self.combate.turno_atual += 1
        self.combate.save()
        self.assertEqual(self.combate.turno_atual, 2)
    
    def test_remover_monstro(self):
        """Testa remoção de monstro do combate"""
        self.combate.monstros.remove(self.monstro1)
        self.assertEqual(self.combate.monstros.count(), 1)
        self.assertNotIn(self.monstro1, self.combate.monstros.all())
