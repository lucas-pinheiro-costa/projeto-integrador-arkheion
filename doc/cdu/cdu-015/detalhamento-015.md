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

## Diagrama de Sequência

```mermaid
sequenceDiagram
    actor Usuário
    participant AddHabilidadeView
    participant RemoveHabilidadeView
    participant Ficha
    participant Habilidade

    Usuário->>+AddHabilidadeView: 1: - Clica em "Adicionar Habilidade" (GET /ficha/<ficha_id>/add_habilidade/)
    Note over AddHabilidadeView: O usuário solicita a tela de adição de habilidades.
    AddHabilidadeView->>AddHabilidadeView: 2: - Prepara o contexto (context = {'ficha': ficha, 'habilidades': habilidades, 'query': query})
    AddHabilidadeView->>Usuário: Renderiza a tela de adição de habilidades (editar/add_habilidade.html)
    Note over Usuário: O usuário vê a lista de habilidades disponíveis.

    alt
        Usuário->>+AddHabilidadeView: 3: Escolhe uma habilidade e clica em "Adicionar" (POST /ficha/<ficha_id>/add_habilidade/)
    else
        Usuário->>AddHabilidadeView: 3: Busca a habilidade pelo nome (get_object_or_404(Habilidade, nome=habilidade_nome))
        AddHabilidadeView-->>-Usuário: 3: Retorna a habilidade encontrada e e clica em "Adicionar"
    end
    Note over AddHabilidadeView: O usuário envia o ID da habilidade a ser adicionada.

    AddHabilidadeView->>+Habilidade: 3.1: Busca a habilidade pelo ID (get_object_or_404(Habilidade, pk=habilidade_id))
    Habilidade-->>-AddHabilidadeView: 3.2: Retorna a habilidade encontrada
    AddHabilidadeView->>+Ficha: 3.3: Adiciona a habilidade à ficha (ficha.habilidades.add(habilidade))
    Ficha-->>-AddHabilidadeView: 3.4: Retorna a ficha com a habilidade associada
    AddHabilidadeView->>-Usuário: 3.5: O usuário vê a habilidade adicionada.

    alt
    Usuário->>+RemoveHabilidadeView: 4: Escolhe uma habilidade e clica em "Remover" (POST /ficha/<ficha_id>/remove_habilidade/)
    else
        Usuário->>RemoveHabilidadeView: 4: Busca a habilidade pelo nome (get_object_or_404(Habilidade, nome=habilidade_nome))
        RemoveHabilidadeView-->>Usuário: 4: Retorna a habilidade encontrada e e clica em "Adicionar"
    end
    Note over RemoveHabilidadeView: O usuário envia o ID da habilidade a ser removida.

    RemoveHabilidadeView->>+Habilidade: 4.1: Busca a habilidade pelo ID (get_object_or_404(Habilidade, pk=habilidade_id))
    Habilidade-->>-RemoveHabilidadeView: 4.2: Retorna a habilidade encontrada
    RemoveHabilidadeView->>+Ficha: 4.3: Remove a habilidade da ficha (ficha.habilidades.remove(habilidade))
    Ficha-->>-RemoveHabilidadeView: 3.4: Retorna a ficha sem a habilidade associada
    RemoveHabilidadeView->>-Usuário: 4.4: O usuário vê a habilidade removida.
```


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
