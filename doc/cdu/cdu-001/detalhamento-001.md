# CDU015. Visualizar Ficha de Personagem
- **Ator principal**: Usuário
- **Atores secundários**: ---
- **Resumo**: O usuário visualiza a sua ficha de personagem.
- **Pré-condição**: Estar logado
- **Pós-Condição**: A ficha é criada e salva na conta do jogador.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela de personagem. | 2 - Mostra a tela de  Personagem. |  
| 3 - Escolhe a ficha e clica na opção de "Acessar ficha". | 4 - Mostra a tela de ficha ja preenchida | 


## Diagrama de Interação (Sequência ou Comunicação)

![Diagrama de comunicação](cdu001-comunicação.png)

## Diagrama de Classes de Projeto

```mermaid
graph TD;
classDiagram
    class CriarFichaView {
        +get()
        +post()
    }

    class Usuario {
        +id: Integer
        +nome: CharField
    }

    class Ficha {
        +id: Integer
        +nome: CharField
        +nivel: Integer
        +vida_max: Integer
        +mana_max: Integer
    }

    class Classe {
        +id: Integer
        +nome: CharField
    }

    class Origem {
        +id: Integer
        +nome: CharField
    }

    class Raca {
        +id: Integer
        +nome: CharField
    }

    class Ataque {
        +id: Integer
        +nome: CharField
        +dano: CharField
        +tipo_dano: CharField
    }

    Usuario "1" --> "*"  CriarFichaView : request()
    CriarFichaView "1" --> "1" Ficha : cria
    Ficha "1" --> "1" Classe : pertence
    Ficha "1" --> "1" Origem : pertence
    Ficha "1" --> "1" Raca : pertence
    Ficha "*" --> "*" Ataque : possui
