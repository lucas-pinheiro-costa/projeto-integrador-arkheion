# As especificações dos casos de teste para o modelo Pericia estão no arquivo 'CT-CDU014.md' na pasta de documentação "/workspaces/Arkheion/doc/testes/CT-CDU014.md" e "/workspaces/Arkheion/doc/testes/detalhamento-testes/Detalhamento_CT-CDU014.md".

# --- Validar os testes apontados aqui com o arquivo de especificações mencionado acima. ---

# Pesquisar (Ctrl+F) por "QUESTÕES" para localizar rapidamente as dúvidas em aberto relacionadas aos casos de teste.

import sys
from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError
from backend.models import Pericia


class PericiaModelTest(TestCase):
    # Suite de testes unitários para o modelo Pericia, o qual testa as condições de sucesso e falha da entidade.

    # Método 'setUp' chamado automaticamente antes de cada método de testes. (alocação de recursos, inicialização de objetos)
    def setUp(self):
        self.pericia_atletismo = Pericia.objects.create(
            nome='atl',  # Atletismo
            requer_treino=False
        )
        self.pericia_ladinagem = Pericia.objects.create(
            nome='lad',  # Ladinagem
            requer_treino=True
        )
        """
        QUESTÕES: Duas perícias, uma com treinamento e outra sem, são suficientes para cobrir os testes necessários?
        """

    # Método 'tearDown' chamado automaticamente ao final de cada método de testes (liberação de recursos)
    def tearDown(self):
        """
        (Nota: O TestCase do Django já faz o rollback do banco de dados
        automaticamente, mas este método foi mantido conforme solicitado em tarefa).
        """
        Pericia.objects.all().delete()


    # --- Testes de Sucesso ---
    def test_criacao_sucesso_pericia(self):
        """
        Testa a criação bem-sucedida de uma perícia e a verificação
        de seus atributos.
        """
        msg_erro = "O valor recuperado do banco de dados não corresponde ao esperado."

        # Recupera os objetos criados no setUp
        atletismo = Pericia.objects.get(nome='atl')
        """
        QUESTÕES: A abreviação 'atl' para 'Atletismo' e 'lad' para 'Ladinagem' estão corretamente designadas? 
        """
        ladinagem = Pericia.objects.get(nome='lad')

        # Assertions com mensagens significativas
        self.assertEqual(atletismo.nome, 'atl', msg_erro)
        self.assertFalse(atletismo.requer_treino,
                         "O valor de 'requer_treino' para Atletismo deveria ser False.")
        self.assertEqual(ladinagem.nome, 'lad', msg_erro)
        self.assertTrue(ladinagem.requer_treino,
                        "O valor de 'requer_treino' para Ladinagem deveria ser True.")

    def test_default_requer_treino(self):
        """
        Testa se o campo 'requer_treino' assume 'False' por padrão, conforme definido no models.py.
        """
        # Cria uma perícia sem especificar 'requer_treino'
        pericia_cura = Pericia.objects.create(nome='cur')  # Cura

        self.assertFalse(pericia_cura.requer_treino,
                         "O campo 'requer_treino' deveria ser 'False' por padrão.")

    def test_str_method(self):
        """
        Testa se o método __str__ retorna o nome de exibição (get_nome_display) corretamente, conforme definido no models.py.
        QUESTÕES: O método __str__ é necessário de ser testado por ser um dado de importância para os devs? Além disso, esse método deve retornar o nome de exibição (get_nome_display) ou a abreviação (nome)?
        """
        
        atletismo = self.pericia_atletismo
        ladinagem = self.pericia_ladinagem

        # O método get_nome_display() busca o valor legível das 'choices'
        self.assertEqual(str(atletismo), 'Atletismo',
                         "O método __str__ não retornou 'Atletismo' para 'atl'.")
        self.assertEqual(str(ladinagem), 'Ladinagem',
                         "O método __str__ não retornou 'Ladinagem' para 'lad'.")

    # --- Testes de Falha (capturando exceções) ---

    def test_falha_nome_nulo(self):
        """
        Testa se um IntegrityError é levantado ao tentar criar uma
        perícia com 'nome' nulo (NOT NULL constraint).
        """
        try:
            # Tenta criar uma perícia com nome=None
            Pericia.objects.create(nome=None, requer_treino=False)
            """
            QUESTÕES: Devemos levar em consideração que campos como 'Pericia' são criados normalmente via interface administrativa ou scripts de migração. Já nos casos de serem criados através da funcionalidade Homebrew, é provável que o sistema aceite valores nulos, dependendo da implementação.
            """
            
            # Se a linha acima não levantar a exceção, o teste deve falhar
            self.fail("A exceção IntegrityError não foi levantada, mas era esperada "
                      "ao criar uma Pericia com nome=None.")
        except IntegrityError:
            # Sucesso, a exceção esperada foi capturada.
            pass
        except Exception as e:
            # Falha se uma exceção diferente de IntegrityError for levantada
            self.fail(f"Uma exceção inesperada foi levantada: {type(e).__name__} ({e})")

    def test_falha_nome_fora_das_choices(self):
        """
        Testa se um ValidationError é levantado ao usar um 'nome' que não está na lista de 'choices' do modelo.
        """
        try:
            # Cria a instância, mas não salva
            pericia_invalida = Pericia(nome='xyz', requer_treino=False)
            
            # Força a execução dos validadores do modelo (incluindo 'choices')
            pericia_invalida.full_clean()
            
            # Se full_clean() não levantar a exceção, o teste deve falhar
            self.fail("A exceção ValidationError não foi levantada, mas era esperada "
                      "para um 'nome' que não está nas 'choices'.")
        except ValidationError as e:
            # Sucesso, a exceção foi capturada. É verificado se o erro foi especificamente no campo 'nome'
            self.assertIn('nome', e.message_dict,
                          "A chave 'nome' não está no dicionário de erros de validação.")
        except Exception as e:
            # Falha se outra exceção for levantada
            self.fail(f"Uma exceção inesperada foi levantada: {type(e).__name__} ({e})")

    def test_falha_nome_excede_max_length(self):
        """
        Testa se um ValidationError é levantado se 'nome' excede o max_length definido no modelo (max_length=3).
        """
        try:
            # Tenta criar uma instância com nome='abcde'
            pericia_longa = Pericia(nome='abcde', requer_treino=False)
            
            # Força a execução dos validadores (incluindo 'max_length')
            pericia_longa.full_clean()
            
            # Se full_clean() não levantar a exceção, o teste deve falhar
            self.fail("A exceção ValidationError não foi levantada, mas era esperada "
                      "para um 'nome' que excede max_length=3.")
        except ValidationError as e:
            # Sucesso, a exceção foi capturada.
            self.assertIn('nome', e.message_dict,
                          "A chave 'nome' não está no dicionário de erros de validação.")
        except Exception as e:
            # Falha se outra exceção for levantada
            self.fail(f"Uma exceção inesperada foi levantada: {type(e).__name__} ({e})")