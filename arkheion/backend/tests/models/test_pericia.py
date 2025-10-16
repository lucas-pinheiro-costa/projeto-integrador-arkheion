# As especificações dos casos de teste para o modelo Pericia estão no arquivo 'CT-CDU014.md' na pasta de documentação "/workspaces/Arkheion/doc/testes/CT-CDU014.md" e "/workspaces/Arkheion/doc/testes/detalhamento-testes/Detalhamento_CT-CDU014.md".

from django.test import TestCase
# Testar as condições de sucesso e de falha para o modelo Pericia
# método Assert -> AssertionException (se a comparação falhar)
# Forneça mensagens significativas para que seja mais fácil a depuração

# void assertEquals(booleanexpected, booleanactual) => assertEquals(a, b) => a == b
#  Verifica se dois objetos são iguais
# void assertNotEquals(booleanexpected, booleanactual) => assertEquals(a, b) => a != b
#  Verifica se dois objetos são diferentes
# void assertTrue(booleancondition) => assertTrue(a) => bool(a) == true
#  Verifica que uma condição é verdadeira
# void assertFalse(booleancondition) => assertFalse(a) => bool(a) == false
#  Verifica que uma condição é falsa
# void assertNotNull(Object object) => assertNotNull(a) => a != null
#  Verifica que um objeto não é nulo
# void assertNull(Object object) => assertNull(a) => a == null
#  Verifica que um objeto é nulo
# void assertIs(Object a, Object b) => assertIs(a, b) => a is b
#  Verifica que um objeto é o mesmo que outro
# void assertIsNot(Object a, Object b) => assertIs(a, b) => a is not b
#  Verifica que um objeto é diferente de outro
# void assertIsNone(Object x) => assertIsNone(x) => x is None
#  Verifica que um objeto é None
# void assertIsNotNone(Object x) => assertIsNotNone(x) => x is not None
#  Verifica que um objeto não é None
# void assertIn(Object a, Object b) => assertIn(a, b) => a in b
#  Verifica que um objeto está contido em outro
# void assertNotIn(Object a, Object b) => assertNotIn(a, b) => a not in b
#  Verifica que um objeto não está contido em outro
# void assertIsInstance(Object a, Object b) => assertIsInstance(a, b) => isinstance(a, b)
#  Verifica que um objeto é uma instância de outro
# void assertNotIsInstance(Object a, Object b) => assertNotIsInstance(a, b) => not isinstance(a, b)
#  Verifica que um objeto não é uma instância de outro
#  void fail()
#  Falha um teste com nenhuma mensagem.


# chamado automaticamente antes de cada método de testes. (alocação de recursos, inicialização de objetos)
class setUp():
    pass

# chamado automaticamente ao final de cada método de testes (liberação de recursos)
class tearDown():
    pass

# DICAS GERAIS: Como escrever um teste que é bem sucedido quando uma exceção é gerada: ◦ Capture a exceção dentro do método de teste. ◦ Se a exceção não for gerada chame o método fail()
    # Como escrever um teste que falha quando uma exceção é gerada? ◦ Não capture a exceção dentro do método. ◦ Método que lançam exceções “falham”.


class PericiaModelTest(TestCase):
    def test_pericia_model(self):
        self.assertTrue(True, "A condição esperada não foi atendida.")
