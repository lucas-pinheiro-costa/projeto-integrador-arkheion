"""
Testes unitários para models relacionados a Itens (padrão Composite)
"""
from decimal import Decimal
from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from backend.models import Item, ItemKit, InventarioFicha, Ficha


class ItemModelTest(TestCase):
    """Testes para o model Item"""
    
    def setUp(self):
        """Configuração inicial"""
        self.item_simples = Item.objects.create(
            nome='Espada Longa',
            descricao='Uma espada de qualidade',
            peso=Decimal('2.5'),
            valor=Decimal('50.00'),
            categoria='arma',
            eh_kit=False
        )
        
        self.kit = Item.objects.create(
            nome='Kit de Aventureiro',
            descricao='Itens básicos para aventura',
            peso=Decimal('1.0'),
            valor=Decimal('10.00'),
            categoria='kit',
            eh_kit=True
        )
    
    def test_criacao_item_simples(self):
        """Testa criação de item simples"""
        self.assertEqual(self.item_simples.nome, 'Espada Longa')
        self.assertFalse(self.item_simples.eh_kit)
        self.assertEqual(self.item_simples.categoria, 'arma')
    
    def test_criacao_kit(self):
        """Testa criação de kit"""
        self.assertEqual(self.kit.nome, 'Kit de Aventureiro')
        self.assertTrue(self.kit.eh_kit)
        self.assertEqual(self.kit.categoria, 'kit')
    
    def test_str_item_simples(self):
        """Testa o método __str__ para item simples"""
        self.assertEqual(str(self.item_simples), 'Espada Longa')
    
    def test_str_kit(self):
        """Testa o método __str__ para kit"""
        self.assertEqual(str(self.kit), 'Kit: Kit de Aventureiro')
    
    def test_calcular_peso_item_simples(self):
        """Testa cálculo de peso para item simples"""
        peso = self.item_simples.calcular_peso_total()
        self.assertEqual(peso, Decimal('2.5'))
    
    def test_calcular_valor_item_simples(self):
        """Testa cálculo de valor para item simples"""
        valor = self.item_simples.calcular_valor_total()
        self.assertEqual(valor, Decimal('50.00'))
    
    def test_listar_itens_simples(self):
        """Testa listagem de itens simples"""
        itens = self.item_simples.listar_itens()
        self.assertEqual(len(itens), 1)
        self.assertEqual(itens[0], self.item_simples)
    
    def test_default_valores(self):
        """Testa valores padrão"""
        item = Item.objects.create(nome='Item Teste')
        self.assertEqual(item.peso, Decimal('0.0'))
        self.assertEqual(item.valor, Decimal('0.0'))
        self.assertFalse(item.eh_kit)
        self.assertEqual(item.categoria, 'outros')
    
    def test_categorias_validas(self):
        """Testa todas as categorias válidas"""
        categorias = ['arma', 'armadura', 'acessorio', 'pocao', 'material', 'kit', 'outros']
        for cat in categorias:
            item = Item.objects.create(nome=f'Item {cat}', categoria=cat)
            self.assertEqual(item.categoria, cat)


class ItemKitModelTest(TestCase):
    """Testes para o model ItemKit"""
    
    def setUp(self):
        """Configuração inicial"""
        # Criar itens individuais
        self.corda = Item.objects.create(
            nome='Corda',
            peso=Decimal('2.0'),
            valor=Decimal('5.00'),
            categoria='material'
        )
        self.tocha = Item.objects.create(
            nome='Tocha',
            peso=Decimal('0.5'),
            valor=Decimal('0.50'),
            categoria='material'
        )
        
        # Criar kit
        self.kit = Item.objects.create(
            nome='Kit Básico',
            peso=Decimal('1.0'),
            valor=Decimal('2.00'),
            categoria='kit',
            eh_kit=True
        )
        
        # Adicionar itens ao kit
        self.item_kit_corda = ItemKit.objects.create(
            kit=self.kit,
            item=self.corda,
            quantidade=1
        )
        self.item_kit_tocha = ItemKit.objects.create(
            kit=self.kit,
            item=self.tocha,
            quantidade=3
        )
    
    def test_criacao_item_kit(self):
        """Testa criação de ItemKit"""
        self.assertEqual(self.item_kit_corda.kit, self.kit)
        self.assertEqual(self.item_kit_corda.item, self.corda)
        self.assertEqual(self.item_kit_corda.quantidade, 1)
    
    def test_str_item_kit(self):
        """Testa o método __str__"""
        esperado = f"1x Corda em Kit Básico"
        self.assertEqual(str(self.item_kit_corda), esperado)
    
    def test_quantidade_multipla(self):
        """Testa item com quantidade múltipla"""
        self.assertEqual(self.item_kit_tocha.quantidade, 3)
    
    def test_calcular_peso_kit(self):
        """Testa cálculo de peso total do kit"""
        # Peso do kit + (corda * 1) + (tocha * 3)
        # 1.0 + 2.0 + (0.5 * 3) = 1.0 + 2.0 + 1.5 = 4.5
        peso_total = self.kit.calcular_peso_total()
        self.assertEqual(peso_total, Decimal('4.5'))
    
    def test_calcular_valor_kit(self):
        """Testa cálculo de valor total do kit"""
        # Valor do kit + (corda * 1) + (tocha * 3)
        # 2.0 + 5.0 + (0.5 * 3) = 2.0 + 5.0 + 1.5 = 8.5
        valor_total = self.kit.calcular_valor_total()
        self.assertEqual(valor_total, Decimal('8.5'))
    
    def test_listar_itens_kit(self):
        """Testa listagem de itens de um kit"""
        itens = self.kit.listar_itens()
        # Deve retornar 1 corda + 3 tochas = 4 itens
        self.assertEqual(len(itens), 4)
    
    def test_unique_together(self):
        """Testa que não pode ter item duplicado no mesmo kit"""
        with self.assertRaises(Exception):
            ItemKit.objects.create(
                kit=self.kit,
                item=self.corda,
                quantidade=2
            )
    
    def test_kit_vazio(self):
        """Testa kit sem itens"""
        kit_vazio = Item.objects.create(
            nome='Kit Vazio',
            eh_kit=True,
            categoria='kit'
        )
        self.assertEqual(kit_vazio.itemkit_pai.count(), 0)


class ItemKitAninhado(TestCase):
    """Testes para kits aninhados (kits dentro de kits)"""
    
    def setUp(self):
        """Configuração inicial com kits aninhados"""
        # Itens básicos
        self.pederneira = Item.objects.create(
            nome='Pederneira',
            peso=Decimal('0.2'),
            valor=Decimal('1.00'),
            categoria='material'
        )
        self.tocha = Item.objects.create(
            nome='Tocha',
            peso=Decimal('0.5'),
            valor=Decimal('0.50'),
            categoria='material'
        )
        
        # Kit de Fogo
        self.kit_fogo = Item.objects.create(
            nome='Kit de Fogo',
            peso=Decimal('0.3'),
            valor=Decimal('0.50'),
            categoria='kit',
            eh_kit=True
        )
        ItemKit.objects.create(kit=self.kit_fogo, item=self.pederneira, quantidade=1)
        ItemKit.objects.create(kit=self.kit_fogo, item=self.tocha, quantidade=2)
        
        # Kit de Aventureiro (contém Kit de Fogo)
        self.kit_aventureiro = Item.objects.create(
            nome='Kit de Aventureiro',
            peso=Decimal('1.0'),
            valor=Decimal('2.00'),
            categoria='kit',
            eh_kit=True
        )
        ItemKit.objects.create(kit=self.kit_aventureiro, item=self.kit_fogo, quantidade=1)
    
    def test_kit_aninhado_peso(self):
        """Testa cálculo de peso com kits aninhados"""
        # Kit Aventureiro: 1.0 + Kit Fogo
        # Kit Fogo: 0.3 + pederneira (0.2) + tocha*2 (1.0) = 1.5
        # Total: 1.0 + 1.5 = 2.5
        peso = self.kit_aventureiro.calcular_peso_total()
        self.assertEqual(peso, Decimal('2.5'))
    
    def test_kit_aninhado_valor(self):
        """Testa cálculo de valor com kits aninhados"""
        # Kit Aventureiro: 2.0 + Kit Fogo
        # Kit Fogo: 0.5 + pederneira (1.0) + tocha*2 (1.0) = 2.5
        # Total: 2.0 + 2.5 = 4.5
        valor = self.kit_aventureiro.calcular_valor_total()
        self.assertEqual(valor, Decimal('4.5'))
    
    def test_kit_aninhado_listar(self):
        """Testa listagem de itens com kits aninhados"""
        itens = self.kit_aventureiro.listar_itens()
        # 1 pederneira + 2 tochas = 3 itens
        self.assertEqual(len(itens), 3)


class InventarioFichaModelTest(TestCase):
    """Testes para o model InventarioFicha"""
    
    def setUp(self):
        """Configuração inicial"""
        self.user = User.objects.create_user(username='test', password='pass')
        self.ficha = Ficha.objects.create(nome='Herói', dono=self.user)
        
        self.espada = Item.objects.create(
            nome='Espada',
            peso=Decimal('3.0'),
            valor=Decimal('50.00'),
            categoria='arma'
        )
        
        self.inventario_item = InventarioFicha.objects.create(
            ficha=self.ficha,
            item=self.espada,
            quantidade=1,
            equipado=True
        )
    
    def test_criacao_inventario(self):
        """Testa criação de item no inventário"""
        self.assertEqual(self.inventario_item.ficha, self.ficha)
        self.assertEqual(self.inventario_item.item, self.espada)
        self.assertTrue(self.inventario_item.equipado)
    
    def test_str_inventario(self):
        """Testa o método __str__"""
        esperado = f"1x Espada - Herói"
        self.assertEqual(str(self.inventario_item), esperado)
    
    def test_calcular_peso_inventario(self):
        """Testa cálculo de peso no inventário"""
        peso = self.inventario_item.calcular_peso_total()
        self.assertEqual(peso, Decimal('3.0'))
    
    def test_calcular_peso_quantidade_multipla(self):
        """Testa cálculo de peso com quantidade múltipla"""
        pocao = Item.objects.create(
            nome='Poção',
            peso=Decimal('0.5'),
            valor=Decimal('10.00'),
            categoria='pocao'
        )
        inv_pocao = InventarioFicha.objects.create(
            ficha=self.ficha,
            item=pocao,
            quantidade=5
        )
        peso = inv_pocao.calcular_peso_total()
        self.assertEqual(peso, Decimal('2.5'))
    
    def test_calcular_valor_inventario(self):
        """Testa cálculo de valor no inventário"""
        valor = self.inventario_item.calcular_valor_total()
        self.assertEqual(valor, Decimal('50.00'))
    
    def test_default_equipado(self):
        """Testa valor padrão de equipado"""
        item = Item.objects.create(nome='Item Teste')
        inv = InventarioFicha.objects.create(
            ficha=self.ficha,
            item=item
        )
        self.assertFalse(inv.equipado)
    
    def test_default_quantidade(self):
        """Testa valor padrão de quantidade"""
        item = Item.objects.create(nome='Item Teste')
        inv = InventarioFicha.objects.create(
            ficha=self.ficha,
            item=item
        )
        self.assertEqual(inv.quantidade, 1)
    
    def test_unique_together(self):
        """Testa que não pode ter item duplicado no inventário"""
        with self.assertRaises(Exception):
            InventarioFicha.objects.create(
                ficha=self.ficha,
                item=self.espada,
                quantidade=2
            )
    
    def test_multiplos_itens_inventario(self):
        """Testa inventário com múltiplos itens"""
        armadura = Item.objects.create(nome='Armadura', categoria='armadura')
        pocao = Item.objects.create(nome='Poção', categoria='pocao')
        
        InventarioFicha.objects.create(ficha=self.ficha, item=armadura)
        InventarioFicha.objects.create(ficha=self.ficha, item=pocao, quantidade=3)
        
        self.assertEqual(self.ficha.inventario.count(), 3)
