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
| 3.1 - Clica na opção de "Criar  personagem". | 4.1 - Mostra a mensagem de erro, informando que é necessário estar logado para criar uma ficha.|
| 5.1 - Decide logar para continuar o processo de criação de ficha. | 6.1 - Redireciona para o caso de uso de logar usuário. | 

## Diagrama de Interação (Sequência ou Comunicação)

```mermaid
sequenceDiagram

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
