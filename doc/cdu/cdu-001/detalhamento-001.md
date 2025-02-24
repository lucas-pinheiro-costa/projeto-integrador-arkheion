# CDU001. Criar Ficha de Personagem
- **Ator principal**: Usuário
- **Atores secundários**: ---
- **Resumo**: O usuário faz a sua ficha de personagem.
- **Pré-condição**: Estar logado
- **Pós-Condição**: A ficha é criada e salva na conta do jogador.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela de personagem. | 2 - Mostra a tela de  Personagem. |  
| 3 - Clica na opção de "Criar personagem". | 4 - Mostra a tela de escolha de Nome, Divindade, Raça, Classe, Origem, e Atributos. | 
| 5 - Preenche Nome e Atributos e escolhe dentre as opções oferecidas Divindade, Raça, Classe e Origem. | 6 - Mostra a tela de ficha preenchida com as pericias, vida e mana já devidamente calculadas. |

## Fluxo Alternativo I - Usuário não logado.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 3.1 - Clica na opção de "Criar personagem". | 4.1 - Mostra a mensagem de erro, informando que é necessário estar logado para criar uma ficha.|
| 5.1 - Decide logar para continuar o processo de criação de ficha. | 6.1 - Redireciona para o caso de uso de logar usuário. | 

## Diagrama de Sequência

```mermaid
sequenceDiagram
    actor Usuário
    participant CriarFichaView

    Usuário->>+CriarFichaView: 1: CriarFichaView(request):httpResponse
    CriarFichaView->>-Usuário: "editar/criar_ficha.html"

    Usuário->>+CriarFichaView: 2: CriarFichaView(request):httpResponse
    create participant Ficha
    CriarFichaView->>Ficha: 2.1: <<create>> Ficha.objects.create(nome=nome, nivel=nivel, divindade=divindade)

    loop 
        create participant AtributoFicha
        CriarFichaView->>AtributoFicha: 2.3: <<create>> AtributoFicha.objects.create(ficha=ficha, atributo=atributo, valor=int(valor))
        AtributoFicha-->>CriarFichaView: 2.4: save()
    end

    loop
        create participant PericiaTreinada
        CriarFichaView->>PericiaTreinada: 2.5: <<create>> PericiaTreinada.objects.create(ficha=ficha, pericia=pericia, treinado=False)
        PericiaTreinada->>Pericia: 2.6: for pericia in Pericia.objects.all()
        Pericia ->> PericiaTreinada: save()
        PericiaTreinada->>AtributoFicha: 2.7: atributo_ch = AtributoFicha.objects.get(ficha=ficha, atributo__nome=atributo_nome)
        PericiaTreinada-->>CriarFichaView: 2.8: pericia_treinada.atributo_chave.set([atributo_ch])
        CriarFichaView->>Ficha: Ficha.PericiaTreinada.calcularValor()
        Ficha-->>CriarFichaView: 2.14: Retorna valores calculados 
    end

    CriarFichaView->>Ataque: 2.9: Ataque.objects.get_or_create(nome="Ataque desarmado", defaults={"dano": "1d4","pericia": pericia_luta,"tipo_dano": "imp"})
    Ataque-->>CriarFichaView: 2.10: ficha.ataques.set([ataque_desarmado])

    CriarFichaView->>Habilidade: 2.11: habilidades_classe = Habilidade.objects.filter(classe_pers=classe, origem='cl', nivel_habilidade=1)
    Habilidade-->>CriarFichaView: 2.12: for habilidade in habilidades_classe: ficha.habilidades.add(habilidade)

    CriarFichaView->>Habilidade: 2.11: habilidades_origem = Habilidade.objects.filter(origem_pers=origem, origem='or')
    Habilidade-->>CriarFichaView: 2.12: for habilidade in habilidades_origem: ficha.habilidades.add(habilidade)

    CriarFichaView->>Habilidade: 2.11: habilidades_raca = Habilidade.objects.filter(raca_pers=raca, origem='rc')
    Habilidade-->>CriarFichaView: 2.12: for habilidade in habilidades_raca: ficha.habilidades.add(habilidade)

    CriarFichaView->>Ficha: 2.13: ficha.vida_max = ficha.calcularVida()
    Ficha-->>CriarFichaView: 2.14: Retorna valores calculados
    CriarFichaView->>Ficha: 2.13: ficha.mana_max = ficha.calcularMana()
    Ficha-->>CriarFichaView: 2.14: Retorna valores calculados

    Ficha-->>CriarFichaView: ficha.save()
    CriarFichaView->>-Usuário: redirect("personagens")
```

## Diagrama de Comunicação

```mermaid
sequenceDiagram
    participant Usuário
    participant CriarFichaView

    Usuário->>CriarFichaView: 1: Acessa a tela de criação de ficha (GET)
    CriarFichaView->>Usuário: Renderiza o formulário de criação de ficha

    Usuário->>CriarFichaView: 2: Preenche e envia o formulário (POST)
    create participant Ficha
    CriarFichaView->>Ficha: 2.1: Cria uma nova instância de Ficha
    Ficha-->>CriarFichaView: 2.2: Retorna a ficha criada

    loop
        create participant AtributoFicha
        CriarFichaView->>AtributoFicha: 2.3: Cria instâncias de AtributoFicha para cada atributo
        AtributoFicha-->>CriarFichaView: 2.4: Retorna atributos associados à ficha
    end 

    loop
        create participant PericiaTreinada
        CriarFichaView->>PericiaTreinada: 2.5: Cria instâncias de PericiaTreinada para cada perícia
        PericiaTreinada->>Pericia: 2.6: Associa a perícia correspondente
        PericiaTreinada->>AtributoFicha: 2.7: Associa o atributo chave
        PericiaTreinada-->>CriarFichaView: 2.8: Retorna perícias treinadas associadas à ficha
    end

    CriarFichaView->>Ataque: 2.9: Cria o ataque "Ataque desarmado"
    Ataque-->>CriarFichaView: 2.10: Retorna o ataque criado

    CriarFichaView->>Habilidade: 2.11: Associa habilidades da classe, origem e raça
    Habilidade-->>CriarFichaView: 2.12: Retorna habilidades associadas à ficha

    CriarFichaView->>Ficha: 2.13: Calcula vida, mana e valor das perícias (calcularVida(), calcularMana(), calcularValor())
    Ficha-->>CriarFichaView: 2.14: Retorna valores calculados

    CriarFichaView->>Usuário: Redireciona para a tela de ficha criada
```

## Diagrama de Classes de Projeto

```mermaid
classDiagram
    class CriarFichaView {
        +get()
        +post()
    }

    namespace django.contrib.auth{
        class User {
            <<Django Model>>
        }
    }

    class Ficha {
        +id: Integer
        +nome: CharField
        +nivel: Integer
        +calcularVida()
        +calcularMana()
    }

    class Classe {
        +id: Integer
        +nome: CharField
        +vida_base: Integer
        +vida_por_nivel: Integer
        +mana_base =  Integer
        +mana_por_nivel: Integer
    }

    class Origem {
        +id: Integer
        +nome: CharField
    }

    class Raca {
        +id: Integer
        +nome: CharField
    }

    class Atributo{
        + id: Interger
        + nome: CharField
        + ordem: Interger
    }

    class AtributoFicha{
        + id: Interger
        + valor: Interger

    }

    class Pericia{
        + id: Interger
        + nome: CharField
        + requer_treino: Boolean
    }

    class PericiaTreinada{
        + id: Interger
        + treinado: Boolean
        + calcularValor()
        + verificarTreino()
    }

    class Ataque {
        +id: Integer
        +nome: CharField
        +dano: CharField
        +tipo_dano: CharField
        +Ataque.objects.getbo(nome="Ataque desarmado")
    }

    User "1" *--> "*"  CriarFichaView 
    CriarFichaView "1" * --> "1" Ficha 
    Ficha "*" o--> "*" Classe 
    Ficha "1" o--> "*" Origem 
    Ficha "*" o--> "*" Raca 
    Ficha "*" o--> "*" Ataque
    Ficha "1" *--> "*" AtributoFicha
    AtributoFicha "*" *--> "1" Atributo
    Ficha "1" *--> "*" PericiaTreinada
    PericiaTreinada "*" *--> "1" Pericia
    PericiaTreinada "*" *--> "1" AtributoFicha
```
