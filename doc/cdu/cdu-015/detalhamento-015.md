# CDU015. Gerenciar Habilidades de Personagem
- **Ator principal**: Usuário
- **Atores secundários**: ---
- **Resumo**: O usuário gerencia suas habilidades de personagem.
- **Pré-condição**: Estar logado
- **Pós-Condição**: A habilidade é adicionada ou removida da ficha do personagem.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Clica no botão de editar habilidade. | 2 - Mostra a tela de adicionar habilidade. |  
| 3 - Dentre as opções, escolhe a habilidade que deseja e clica em adicionar ou remover as já escolhidas, e clica em confirmar. | 4 - Adiciona ou remove a habilidade da ficha e retorna à tela de visualização da ficha.|  

## Diagrama de Interação (Sequência ou Comunicação)



## Diagrama de Classes de Projeto

```mermaid
classDiagram
    class AddHabilidadeView {
        +get()
        +post()
    }

    class RemoveHabilidadeView {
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

    class Habilidade {
        +nome = CharField
        +descricao = TextField
        +origem = CharField
        +ativo = Boolean
        +nivel_habilidade: Interger
    }

    User "1" *--> "*"  AddHabilidadeView 
    AddHabilidadeView "*" * --> "1" Ficha 
    User "1" *--> "*"  RemoveHabilidadeView 
    RemoveHabilidadeView "*" * --> "1" Ficha 
    Ficha "*" o--> "*" Classe 
    Ficha "1" o--> "*" Origem 
    Ficha "*" o--> "*" Raca 
    Origem "*"o-->"*" Habilidade
    Classe "*"o-->"*" Habilidade
    Raca "*"o-->"*" Habilidade
    Ficha "*"o-->"*" Habilidade

```
