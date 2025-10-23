# Testes Unitários - Backend Arkheion

## Estrutura

A estrutura de testes foi organizada em módulos separados por funcionalidade:

```
backend/tests/
├── __init__.py
├── test_models_basicos.py    # Testes para Atributo, Pericia, Classe, Origem, Raça, etc.
├── test_models_ficha.py       # Testes para Ficha e models relacionados
├── test_models_monstro.py     # Testes para Monstro e models relacionados
├── test_models_mesa.py        # Testes para Mesa, MesaParticipante e MesaCombate
└── test_models_item.py        # Testes para Item, ItemKit e InventarioFicha
```

## Módulos de Teste

### test_models_basicos.py

Testa os models fundamentais do sistema:

- **Atributo**: Força, Destreza, Constituição, Inteligência, Sabedoria, Carisma
- **Pericia**: Todas as perícias do sistema (Atletismo, Furtividade, etc.)
- **Classe**: Classes de personagem (Guerreiro, Mago, etc.)
- **Origem**: Origens dos personagens
- **Raca**: Raças disponíveis
- **Divindade**: Divindades do sistema
- **Habilidade**: Habilidades de classe, raça, origem, etc.
- **Ataque**: Ataques físicos e mágicos

### test_models_ficha.py

Testa o model Ficha (personagem do jogador) e relacionados:

- **Ficha**: Criação, cálculo de vida/mana, subir de nível
- **AtributoFicha**: Atributos específicos de uma ficha
- **PericiaTreinada**: Perícias treinadas, cálculo de valores, bônus de treino
- **NivelClasseFicha**: Níveis em classes (incluindo multiclasse)

**Testes importantes:**

- Cálculo de vida base + vida por nível
- Cálculo de mana para classes mágicas
- Sistema de treino de perícias por nível
- Perícias que requerem treino

### test_models_monstro.py

Testa o model Monstro (NPCs e criaturas):

- **Monstro**: Criação de monstros diversos
- **AtributoMonstro**: Atributos de monstros (incluindo valores negativos)
- **MonstroPericia**: Perícias de monstros

### test_models_mesa.py

Testa os models relacionados a mesas de jogo:

- **Mesa**: Criação de mesas de RPG
- **MesaParticipante**: Jogadores, mestres e observadores
- **MesaCombate**: Sistema de combate e turnos

**Testes importantes:**

- Tipos de participantes (Jogador, Mestre, Observador)
- Sistema de iniciativa
- Gestão de combates e turnos

### test_models_item.py

Testa o sistema de itens usando padrão Composite:

- **Item**: Itens simples e kits
- **ItemKit**: Kits contendo múltiplos itens
- **InventarioFicha**: Inventário de personagens

**Testes importantes:**

- Cálculo recursivo de peso e valor em kits
- Kits aninhados (kits dentro de kits)
- Sistema de equipar/desequipar
- Quantidade de itens

## Executar os Testes

### Executar todos os testes

```bash
python manage.py test backend.tests
```

### Executar todos os testes com verbosidade

```bash
python manage.py test backend.tests -v 2
```

### Executar testes de um módulo específico

```bash
python manage.py test backend.tests.test_models_basicos
python manage.py test backend.tests.test_models_ficha
python manage.py test backend.tests.test_models_monstro
python manage.py test backend.tests.test_models_mesa
python manage.py test backend.tests.test_models_item
```

### Executar uma classe de teste específica

```bash
python manage.py test backend.tests.test_models_ficha.FichaModelTest
python manage.py test backend.tests.test_models_item.ItemKitAninhado
```

### Executar um teste específico

```bash
python manage.py test backend.tests.test_models_ficha.FichaModelTest.test_calcular_vida_com_classe
```

## Cobertura de Testes

Total de testes: **116 testes**

### Distribuição por módulo:

- **test_models_basicos.py**: 29 testes
- **test_models_ficha.py**: 23 testes
- **test_models_monstro.py**: 13 testes
- **test_models_mesa.py**: 21 testes
- **test_models_item.py**: 30 testes

## Boas Práticas

1. **Isolamento**: Cada teste é independente e usa `setUp()` para configurar o ambiente
2. **Nomenclatura**: Nomes descritivos usando padrão `test_<ação>_<contexto>`
3. **Documentação**: Cada teste tem docstring explicando o que testa
4. **Organização**: Testes agrupados por model em classes TestCase
5. **Assertions**: Uso de assertions específicas do Django TestCase

## Próximos Passos

- [ ] Adicionar testes de integração
- [ ] Adicionar testes para views e serializers
- [ ] Implementar testes de performance
- [ ] Adicionar cobertura de código (coverage)
- [ ] Testes de validação e constraints do banco
