# CDU014. Visualizar Ficha de Personagem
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

## Diagrama de Sequência 

```mermaid
sequenceDiagram
    actor Usuário
    participant FichaCombateView
    participant Ficha

    Usuário->>+FichaCombateView: 1: Acessa a tela de personagem (GET)
    Note over FichaCombateView: O usuário entra na tela de personagem.
    FichaCombateView->>Usuário: 2: Renderiza a tela de personagem
    Note over Usuário: O usuário vê a lista de personagens.

    Usuário->>FichaCombateView: 3: Escolhe a ficha e clica em "Acessar ficha" (GET com ficha_id)
    Note over FichaCombateView: O usuário seleciona uma ficha específica.
    opt
        FichaCombateView->>+Ficha: 3.1: Busca a ficha pelo ID (get_object_or_404(Ficha, pk=ficha_id))
        Note over Ficha: A ficha é buscada no banco de dados.
        Ficha-->>-FichaCombateView: 3.2: Retorna a ficha encontrada
    end
    Note over FichaCombateView: A ficha é carregada para exibição.

    FichaCombateView->>FichaCombateView: 4: Prepara o contexto (context = {'ficha': ficha, 'ataques': ataques, 'query': query})
    Note over FichaCombateView: Contexto é montado para renderização.
    FichaCombateView->>-Usuário: 5: Renderiza a tela de ficha preenchida (ficha/ficha_combate.html)
    Note over Usuário: O usuário visualiza a ficha completa.
```

## Diagrama de Comunicação

```mermaid
sequenceDiagram
    actor Usuário
    participant FichaCombateView
    participant Ficha

    Usuário->>+FichaCombateView: 1: Acessa a tela de personagem (GET)
    Note over FichaCombateView: O usuário entra na tela de personagem.
    FichaCombateView->>Usuário: 2: Renderiza a tela de personagem
    Note over Usuário: O usuário vê a lista de personagens.

    Usuário->>FichaCombateView: 3: Escolhe a ficha e clica em "Acessar ficha" (GET com ficha_id)
    Note over FichaCombateView: O usuário seleciona uma ficha específica.
    opt
        FichaCombateView->>+Ficha: 3.1: Busca a ficha pelo ID (get_object_or_404(Ficha, pk=ficha_id))
        Note over Ficha: A ficha é buscada no banco de dados.
        Ficha-->>-FichaCombateView: 3.2: Retorna a ficha encontrada
    end
    Note over FichaCombateView: A ficha é carregada para exibição.

    FichaCombateView->>FichaCombateView: 4: Prepara o contexto (context = {'ficha': ficha, 'ataques': ataques, 'query': query})
    Note over FichaCombateView: Contexto é montado para renderização.
    FichaCombateView->>-Usuário: 5: Renderiza a tela de ficha preenchida (ficha/ficha_combate.html)
    Note over Usuário: O usuário visualiza a ficha completa.
```


## Diagrama de Classes de Projeto

```mermaid
classDiagram
    class FichaCombateView {
        +get()
        +post()
    }

    class FichaHabilidadesView{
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

    class Ataque {
        +id: Integer
        +nome: CharField
        +dano: CharField
        +tipo_dano: CharField
        +Ataque.objects.get(nome="Ataque desarmado")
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

        class Habilidade {
        +nome = CharField
        +descricao = TextField
        +origem = CharField
        +ativo = Boolean
        +nivel_habilidade: Interger
    }

    User "1" *--> "*"  FichaCombateView 
    FichaCombateView "*" * --> "1" Ficha 
    User "1" *--> "*"  FichaHabilidadesView
    FichaHabilidadesView"*" * --> "1" Ficha 
    Ficha "*" o--> "*" Classe 
    Ficha "1" o--> "*" Origem 
    Ficha "*" o--> "*" Raca 
    Origem "*"o-->"*" Habilidade
    Classe "*"o-->"*" Habilidade
    Raca "*"o-->"*" Habilidade
    Ficha "*"o-->"*" Habilidade
    Ficha "*" o--> "*" Ataque
    Ficha "1" *--> "*" AtributoFicha
    AtributoFicha "*" *--> "1" Atributo
    Ficha "1" *--> "*" PericiaTreinada
    PericiaTreinada "*" *--> "1" Pericia
    PericiaTreinada "*" *--> "1" AtributoFicha
  ```
